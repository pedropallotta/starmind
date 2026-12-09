"""Base for the Starmind analysis scripts.

Opens Starmind.html in headless Edge, waits for the simulation to be ready, evaluates a JavaScript
script from the js/ folder and returns the result (the scripts return JSON as text).

Model variants (another reflectance, another pointing, etc.) are made by text replacement in
Starmind.html: the original excerpt must appear exactly once, otherwise the script stops. The variant
is written to a temporary file next to Starmind.html and deleted at the end; the versioned file is not
modified.

Requirements: Windows, Microsoft Edge, Python 3 with the websockets package (pip install websockets).
"""
import asyncio, json, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

import websockets

sys.stdout.reconfigure(encoding="utf-8")

AQUI = Path(__file__).resolve().parent
STARMIND = AQUI.parent
HTML = STARMIND / "Starmind.html"
JS = AQUI / "js"
RESULTADOS = AQUI / "results"
TEMPORARIO = STARMIND / "_analysis_tmp.html"      # next to Starmind.html, so that css/, js/ and textures/ are found
PORTA = 9333
EDGE = next((p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                         r"C:\Program Files\Microsoft\Edge\Application\msedge.exe") if Path(p).exists()), None)


def ler_html():
    return HTML.read_text(encoding="utf-8")


def trocar(texto, antigo, novo):
    """Replaces an excerpt that must occur exactly once."""
    n = texto.count(antigo)
    if n != 1:
        raise SystemExit(f"Âncora encontrada {n} vezes (esperado: 1). O Starmind.html mudou?\n  {antigo[:120]}")
    return texto.replace(antigo, novo)


class _CDP:
    def __init__(self, ws):
        self.ws, self.i, self.eventos = ws, 0, []

    async def chamar(self, metodo, **params):
        self.i += 1
        meu = self.i
        await self.ws.send(json.dumps({"id": meu, "method": metodo, "params": params}))
        while True:
            m = json.loads(await self.ws.recv())
            if m.get("id") == meu:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m["result"]
            self.eventos.append(m)

    async def avaliar(self, expr, limite):
        r = await asyncio.wait_for(self.chamar("Runtime.evaluate", expression=expr, awaitPromise=True, returnByValue=True), limite)
        if "exceptionDetails" in r:
            d = r["exceptionDetails"]
            raise RuntimeError(d.get("exception", {}).get("description") or str(d))
        return r["result"].get("value")

    def erros(self):
        out = []
        for m in self.eventos:
            if m.get("method") == "Runtime.exceptionThrown":
                out.append(m["params"]["exceptionDetails"].get("exception", {}).get("description", "")[:2000])
            if m.get("method") == "Runtime.consoleAPICalled" and m["params"]["type"] == "error":
                out.append(" ".join(str(a.get("value", a.get("description", ""))) for a in m["params"]["args"])[:2000])
        self.eventos.clear()
        return out


async def _avaliar(html, consulta, js, limite):
    if not EDGE:
        raise SystemExit("Microsoft Edge não encontrado.")
    perfil = Path(tempfile.gettempdir()) / "starmind-analysis-profile"
    proc = subprocess.Popen([EDGE, "--headless=new", f"--remote-debugging-port={PORTA}", "--use-angle=d3d11", "--enable-gpu",
                             "--ignore-gpu-blocklist", "--window-size=1600,900", f"--user-data-dir={perfil}", "about:blank"])
    try:
        abas = None
        for _ in range(100):
            try:
                abas = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORTA}/json"))
                break
            except Exception:
                time.sleep(0.2)
        if not abas:
            raise SystemExit("O Edge não abriu a porta de depuração.")
        async with websockets.connect(next(a["webSocketDebuggerUrl"] for a in abas if a["type"] == "page"), max_size=2 ** 30) as ws:
            c = _CDP(ws)
            await c.chamar("Runtime.enable")
            await c.chamar("Page.enable")
            await c.chamar("Emulation.setDeviceMetricsOverride", width=1600, height=900, deviceScaleFactor=1, mobile=False)
            await c.chamar("Page.navigate", url=html.as_uri() + consulta)
            t0 = time.time()
            while True:
                await asyncio.sleep(0.5)
                try:
                    if await c.avaliar("!!(window.OXAPI && window.OXAPI.ready)", 300):
                        break
                except Exception:
                    pass
                erros = c.erros()
                if erros or time.time() - t0 > 400:
                    raise SystemExit("A simulação não ficou pronta.\n" + "\n".join(erros))
            r = await c.avaliar(js, limite)
            erros = c.erros()
            if erros:
                print("  (erros no console)", *erros, sep="\n  ")
            return r
    finally:
        # close Edge and its child processes; never wait for the browser to exit on its own
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)


def rodar(roteiro, html=None, prefixo="", consulta="", limite=900):
    """Evaluates js/<roteiro> and returns the result already parsed from JSON.

    html: text of a variant of Starmind.html (None = the versioned file).
    prefixo: JavaScript placed before the script (for example, "window.__SOL_VERDADEIRO = true;").
    consulta: URL parameters (for example, "?ar=limpo").
    """
    js = prefixo + (JS / roteiro).read_text(encoding="utf-8")
    alvo = HTML
    if html is not None:
        TEMPORARIO.write_text(html, encoding="utf-8", newline="\n")
        alvo = TEMPORARIO
    try:
        r = asyncio.run(_avaliar(alvo, consulta, js, limite))
    finally:
        if html is not None:
            TEMPORARIO.unlink(missing_ok=True)
    return json.loads(r) if isinstance(r, str) else r


def gravar(nome, dados, compacto=False):
    RESULTADOS.mkdir(exist_ok=True)
    txt = json.dumps(dados, ensure_ascii=False, separators=(",", ":")) if compacto else json.dumps(dados, ensure_ascii=False, indent=1)
    (RESULTADOS / nome).write_text(txt + "\n", encoding="utf-8", newline="\n")
    print("gravado:", RESULTADOS / nome)


def cenas(contagem):
    """List from api.counts -> {cena: {acima, iluminados, acima30, visiveis, maisBrilhante}} (ground scenes only)."""
    return {c[0]: dict(acima=c[1], iluminados=c[2], acima30=c[3], visiveis=c[4], maisBrilhante=c[5]) for c in contagem if c[1] is not None}
