/* =============================================================================
 * sar-h264.js — correção da proporção de pixel (SAR) no SPS do H.264.
 * COPIADA DO GERADOR DE LOWERS (mesma lógica, testada em RX 9060 XT, 15/10/2026):
 * o codificador de hardware da AMD (AMF) escreve 1:1 no formato "estendido"
 * (aspect_ratio_idc = 255 + sar 1/1); Premiere e VLC na máquina AMD exibiam o vídeo
 * esticado 16:9 na horizontal. Reescrever para aspect_ratio_idc = 1 resolve.
 * Encoders que não declaram SAR (NVIDIA, CPU) passam intactos.
 * ========================================================================== */
window.OX = window.OX || {};
OX.SarH264 = (function () {
const H264_HIGH_PROFILES = new Set([100, 110, 122, 244, 44, 83, 86, 118, 128, 138, 139, 134, 135]);

// nal = NAL de SPS completo (com o byte de cabeçalho, sem start code / prefixo de tamanho).
// Retorna o NAL corrigido, ou null se não havia nada pra corrigir.
function normalizeSpsSar(nal) {
    // RBSP: remove os bytes de prevenção de emulação (00 00 03 → 00 00)
    const rbsp = [];
    for (let i = 1, zeros = 0; i < nal.length; i++) {
        if (zeros >= 2 && nal[i] === 3) { zeros = 0; continue; }
        zeros = nal[i] === 0 ? zeros + 1 : 0;
        rbsp.push(nal[i]);
    }
    const bits = [];
    rbsp.forEach(b => { for (let k = 7; k >= 0; k--) bits.push((b >> k) & 1); });

    let p = 0;
    const u  = n => { let v = 0; for (let k = 0; k < n; k++) { if (p >= bits.length) throw new Error('SPS curto'); v = v * 2 + bits[p++]; } return v; };
    const ue = () => { let z = 0; while (u(1) === 0) z++; return z ? (2 ** z - 1) + u(z) : 0; };
    const se = () => { const k = ue(); return k & 1 ? (k + 1) / 2 : -k / 2; };

    try {
        const profile = u(8); u(8); u(8); ue();
        if (H264_HIGH_PROFILES.has(profile)) {
            const chroma = ue();
            if (chroma === 3) u(1);
            ue(); ue(); u(1);
            if (u(1)) {                                   // seq_scaling_matrix_present_flag
                for (let i = 0; i < (chroma !== 3 ? 8 : 12); i++) {
                    if (!u(1)) continue;
                    let last = 8, next = 8;
                    for (let j = 0; j < (i < 6 ? 16 : 64); j++) {
                        if (next !== 0) next = (last + se() + 256) % 256;
                        last = next === 0 ? last : next;
                    }
                }
            }
        }
        ue();                                             // log2_max_frame_num_minus4
        const pocType = ue();
        if (pocType === 0) ue();
        else if (pocType === 1) { u(1); se(); se(); const n = ue(); for (let i = 0; i < n; i++) se(); }
        ue(); u(1); ue(); ue();                           // ref frames, gaps, largura, altura
        if (!u(1)) u(1);                                  // frame_mbs_only / mb_adaptive
        u(1);                                             // direct_8x8_inference
        if (u(1)) { ue(); ue(); ue(); ue(); }             // frame cropping
        if (!u(1)) return null;                           // sem VUI
        if (!u(1)) return null;                           // sem aspect_ratio_info
        const idcPos = p;
        if (u(8) !== 255) return null;                    // já usa código da tabela
        const sarW = u(16), sarH = u(16);
        if (sarW !== sarH || sarW === 0) return null;     // SAR não-quadrado: não é o nosso caso

        // Troca [idc=255, sar_w, sar_h] (40 bits) por [idc=1] (8 bits). 32 bits a menos
        // mantêm o alinhamento de byte do final (rbsp_trailing_bits) intacto.
        const out = bits.slice(0, idcPos).concat([0, 0, 0, 0, 0, 0, 0, 1], bits.slice(p));
        const bytes = [];
        for (let i = 0; i < out.length; i += 8) bytes.push(parseInt(out.slice(i, i + 8).join('').padEnd(8, '0'), 2));

        // Recoloca a prevenção de emulação
        const res = [nal[0]];
        for (let i = 0, zeros = 0; i < bytes.length; i++) {
            if (zeros >= 2 && bytes[i] <= 3) { res.push(3); zeros = 0; }
            res.push(bytes[i]);
            zeros = bytes[i] === 0 ? zeros + 1 : 0;
        }
        return new Uint8Array(res);
    } catch (e) {
        console.warn('SPS não pôde ser analisado — mantido como veio do encoder.', e);
        return null;
    }
}

// avcC (decoderConfig.description) → avcC com os SPS corrigidos, ou null se nada mudou.
function fixAvcCDescription(desc) {
    const d = desc instanceof ArrayBuffer ? new Uint8Array(desc) : new Uint8Array(desc.buffer, desc.byteOffset, desc.byteLength);
    const numSps = d[5] & 0x1f;
    const out = Array.from(d.subarray(0, 6));
    let o = 6, changed = false;
    for (let i = 0; i < numSps; i++) {
        const len = (d[o] << 8) | d[o + 1];
        let sps = d.subarray(o + 2, o + 2 + len);
        const fixed = normalizeSpsSar(sps);
        if (fixed) { sps = fixed; changed = true; }
        out.push(sps.length >> 8, sps.length & 0xff, ...sps);
        o += 2 + len;
    }
    out.push(...d.subarray(o)); // PPS + extensão High profile, sem mudanças
    return changed ? new Uint8Array(out) : null;
}

// Dados de um chunk em formato AVC (NALs com prefixo de 4 bytes) → corrigido, ou null.
function fixInBandSps(data) {
    const parts = [];
    let o = 0, changed = false;
    while (o + 4 <= data.length) {
        const len = ((data[o] << 24) | (data[o + 1] << 16) | (data[o + 2] << 8) | data[o + 3]) >>> 0;
        let nal = data.subarray(o + 4, o + 4 + len);
        if ((nal[0] & 0x1f) === 7) {
            const fixed = normalizeSpsSar(nal);
            if (fixed) { nal = fixed; changed = true; }
        }
        parts.push(nal);
        o += 4 + len;
    }
    if (!changed) return null;
    const total = parts.reduce((s, n) => s + 4 + n.length, 0);
    const res = new Uint8Array(total);
    let w = 0;
    parts.forEach(n => {
        res[w] = n.length >>> 24; res[w + 1] = (n.length >> 16) & 0xff; res[w + 2] = (n.length >> 8) & 0xff; res[w + 3] = n.length & 0xff;
        res.set(n, w + 4); w += 4 + n.length;
    });
    return res;
}


  return { normalizeSpsSar, fixAvcCDescription, fixInBandSps };
})();
