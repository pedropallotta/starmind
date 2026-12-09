/* =============================================================================
 * sar-h264.js — pixel aspect ratio (SAR) fix in the H.264 SPS.
 * COPIED FROM THE LOWER-THIRDS GENERATOR (same logic, tested on RX 9060 XT, 15/10/2026):
 * the AMD hardware encoder (AMF) writes 1:1 in the "extended" format
 * (aspect_ratio_idc = 255 + sar 1/1); Premiere and VLC on the AMD machine showed the video
 * stretched 16:9 horizontally. Rewriting it as aspect_ratio_idc = 1 fixes it.
 * Encoders that do not declare a SAR (NVIDIA, CPU) pass through untouched.
 * ========================================================================== */
window.OX = window.OX || {};
OX.SarH264 = (function () {
const H264_HIGH_PROFILES = new Set([100, 110, 122, 244, 44, 83, 86, 118, 128, 138, 139, 134, 135]);

// nal = complete SPS NAL (with the header byte, without start code / length prefix).
// Returns the fixed NAL, or null if there was nothing to fix.
function normalizeSpsSar(nal) {
    // RBSP: removes the emulation prevention bytes (00 00 03 → 00 00)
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
        ue(); u(1); ue(); ue();                           // ref frames, gaps, width, height
        if (!u(1)) u(1);                                  // frame_mbs_only / mb_adaptive
        u(1);                                             // direct_8x8_inference
        if (u(1)) { ue(); ue(); ue(); ue(); }             // frame cropping
        if (!u(1)) return null;                           // no VUI
        if (!u(1)) return null;                           // no aspect_ratio_info
        const idcPos = p;
        if (u(8) !== 255) return null;                    // already uses a table code
        const sarW = u(16), sarH = u(16);
        if (sarW !== sarH || sarW === 0) return null;     // non-square SAR: not our case

        // Replaces [idc=255, sar_w, sar_h] (40 bits) with [idc=1] (8 bits). 32 fewer bits
        // keep the byte alignment of the end (rbsp_trailing_bits) intact.
        const out = bits.slice(0, idcPos).concat([0, 0, 0, 0, 0, 0, 0, 1], bits.slice(p));
        const bytes = [];
        for (let i = 0; i < out.length; i += 8) bytes.push(parseInt(out.slice(i, i + 8).join('').padEnd(8, '0'), 2));

        // Puts the emulation prevention back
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

// avcC (decoderConfig.description) → avcC with the SPS fixed, or null if nothing changed.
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
    out.push(...d.subarray(o)); // PPS + High profile extension, unchanged
    return changed ? new Uint8Array(out) : null;
}

// Data of a chunk in AVC format (NALs with 4-byte prefix) → fixed, or null.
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
