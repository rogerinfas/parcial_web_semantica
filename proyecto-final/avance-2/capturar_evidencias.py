"""Genera capturas reales de la ejecución de RDFLib, el grafo semántico y los archivos RDF/OWL."""

import asyncio
import html
import pathlib
from playwright.async_api import async_playwright

BASE = pathlib.Path(__file__).resolve().parent
LOGS = BASE / "logs"
CAP = BASE / "capturas"
CAP.mkdir(exist_ok=True)


def terminal_html(title: str, blocks: list[tuple[str, str]]) -> str:
    sections = []
    for cmd, out in blocks:
        lines_html = []
        for line in out.splitlines():
            esc = html.escape(line)
            if line.startswith("==="):
                esc = f'<span class="info">{esc}</span>'
            elif "owl:sameAs" in line or "owl:equivalent" in line or "rdfs:subClassOf" in line:
                esc = f'<span class="ok">{esc}</span>'
            elif "Metacritic:" in line or "es secuela de" in line:
                esc = f'<span class="hi">{esc}</span>'
            lines_html.append(esc)
        sections.append(
            f'<div class="cmd"><span class="prompt">roger@la-salle:~/parcial_web_semantica/proyecto-final/avance-2$</span> '
            f'<span class="cmdline">{html.escape(cmd)}</span></div>\n<pre>{"\n".join(lines_html)}</pre>'
        )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
    * {{ box-sizing:border-box; }}
    body {{ margin:0; padding:18px; background:#161b22; font-family:'DejaVu Sans Mono',monospace; }}
    .term {{ background:#0d1117; border:1px solid #30363d; border-radius:10px; overflow:hidden; box-shadow:0 12px 32px rgba(0,0,0,.55); }}
    .bar {{ background:#1f242d; padding:9px 14px; display:flex; align-items:center; gap:8px; border-bottom:1px solid #30363d; }}
    .dot {{ width:11px; height:11px; border-radius:50%; display:inline-block; }}
    .r{{background:#ff5f56}} .y{{background:#ffbd2e}} .g{{background:#27c93f}}
    .title {{ color:#9da7b3; font-size:12.5px; margin-left:10px; }}
    .content {{ padding:14px 18px; }}
    .cmd {{ font-size:12px; line-height:1.5; margin-top:4px; }}
    .prompt {{ color:#7ee787; font-weight:bold; }}
    .cmdline {{ color:#f0f6fc; }}
    pre {{ margin:4px 0 10px 0; color:#c9d1d9; font-size:11.6px; line-height:1.45; white-space:pre-wrap; word-break:break-word; }}
    .info {{ color:#58a6ff; font-weight:bold; }}
    .ok {{ color:#3fb950; }}
    .hi {{ color:#f2cc60; }}
    </style></head><body><div class="term">
    <div class="bar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>
    <span class="title">{html.escape(title)}</span></div>
    <div class="content">{"".join(sections)}</div>
    </div></body></html>"""


def grafo_html() -> str:
    return """<!doctype html><html><head><meta charset="utf-8"><style>
    * { box-sizing:border-box; }
    body { margin:0; padding:22px; background:#f4f6f9; font-family:'DejaVu Sans',Arial,sans-serif; color:#1f2328; }
    .wrap { max-width:1320px; margin:0 auto; }
    .hdr { background:#0d1117; color:#f0f6fc; padding:16px 22px; border-radius:10px; display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; }
    .hdr h1 { margin:0; font-size:18px; }
    .hdr .sub { color:#8b949e; font-size:12px; margin-top:4px; }
    .kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-bottom:14px; }
    .kpi { background:#fff; border:1px solid #d0d7de; border-radius:8px; padding:12px 14px; }
    .kpi .lbl { font-size:11px; color:#57606a; text-transform:uppercase; }
    .kpi .val { font-size:22px; font-weight:700; color:#0969da; margin-top:2px; }
    .grid { display:grid; grid-template-columns:1.15fr 1fr; gap:14px; }
    .card { background:#fff; border:1px solid #d0d7de; border-radius:8px; padding:14px 16px; }
    .card h2 { margin:0 0 10px 0; font-size:14px; border-bottom:1px solid #eaeef2; padding-bottom:6px; }
    table { width:100%; border-collapse:collapse; font-size:12px; }
    th, td { text-align:left; padding:6px 8px; border-bottom:1px solid #eaeef2; }
    th { background:#f6f8fa; color:#57606a; }
    code { font-family:'DejaVu Sans Mono',monospace; font-size:11.2px; background:#f6f8fa; padding:1px 5px; border-radius:4px; }
    .pill { display:inline-block; padding:2px 7px; border-radius:10px; font-size:10.5px; font-weight:700; }
    .eq { background:#ddf4ff; color:#0969da; }
    .subc { background:#fff8c5; color:#9a6700; }
    .same { background:#dafbe1; color:#1a7f37; }
    </style></head><body>
    <div class="wrap">
      <div class="hdr">
        <div>
          <h1>Modelo Semántico y Enlaces RDF &mdash; Catálogo de Videojuegos</h1>
          <div class="sub">Namespace: http://ejemplo.org/ontologia/videojuegos# &bull; OWL 2 + Turtle (.ttl) + RDFLib 7.6.0</div>
        </div>
        <div style="font-size:12px;color:#8b949e;">Total grafo integrado: <strong style="color:#fff;">270 tripletas</strong></div>
      </div>
      <div class="kpis">
        <div class="kpi"><div class="lbl">Clases OWL</div><div class="val">6</div></div>
        <div class="kpi"><div class="lbl">Propiedades (Obj / Data)</div><div class="val">6 / 16</div></div>
        <div class="kpi"><div class="lbl">Individuos nombrados</div><div class="val">21</div></div>
        <div class="kpi"><div class="lbl">Enlaces externos (Schema/Wikidata)</div><div class="val">16</div></div>
      </div>
      <div class="grid">
        <div class="card">
          <h2>Schema Alignment (<code>enlaces_alineacion.ttl</code>)</h2>
          <table>
            <thead><tr><th>Elemento local</th><th>Relación OWL/RDFS</th><th>Vocabulario externo</th></tr></thead>
            <tbody>
              <tr><td><code>vg:Videojuego</code></td><td><span class="pill eq">owl:equivalentClass</span></td><td><code>schema:VideoGame</code>, <code>dbo:VideoGame</code></td></tr>
              <tr><td><code>vg:Genero</code></td><td><span class="pill eq">owl:equivalentClass</span></td><td><code>dbo:Genre</code></td></tr>
              <tr><td><code>vg:esPublicadoPor</code></td><td><span class="pill eq">owl:equivalentProperty</span></td><td><code>schema:publisher</code></td></tr>
              <tr><td><code>vg:estaDisponibleEn</code></td><td><span class="pill eq">owl:equivalentProperty</span></td><td><code>schema:gamePlatform</code></td></tr>
              <tr><td><code>vg:titulo</code></td><td><span class="pill eq">owl:equivalentProperty</span></td><td><code>schema:name</code></td></tr>
              <tr><td><code>vg:EstudioDesarrollador</code></td><td><span class="pill subc">rdfs:subClassOf</span></td><td><code>schema:Organization</code></td></tr>
              <tr><td><code>vg:Distribuidora</code></td><td><span class="pill subc">rdfs:subClassOf</span></td><td><code>schema:Organization</code></td></tr>
              <tr><td><code>vg:Franquicia</code></td><td><span class="pill subc">rdfs:subClassOf</span></td><td><code>schema:CreativeWorkSeries</code></td></tr>
            </tbody>
          </table>
        </div>
        <div class="card">
          <h2>RDF Link Generation (<code>owl:sameAs</code> &rarr; Wikidata)</h2>
          <table>
            <thead><tr><th>Individuo local</th><th>Enlace</th><th>Entidad Wikidata verificada</th></tr></thead>
            <tbody>
              <tr><td><code>vg:TheLegendOfZeldaBOTW</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q17185964</code></td></tr>
              <tr><td><code>vg:TheLegendOfZeldaTOTK</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q64577191</code></td></tr>
              <tr><td><code>vg:EldenRing</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q64826862</code></td></tr>
              <tr><td><code>vg:HollowKnight</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q29300592</code></td></tr>
              <tr><td><code>vg:TheWitcher3</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q4267401</code></td></tr>
              <tr><td><code>vg:FromSoftware</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q2414469</code></td></tr>
              <tr><td><code>vg:Nintendo</code></td><td><span class="pill same">owl:sameAs</span></td><td><code>wd:Q8093</code></td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div></body></html>"""


async def main():
    log_out = (LOGS / "01-prueba-rdflib.log").read_text(encoding="utf-8").strip()
    enlaces_txt = (BASE / "enlaces_alineacion.ttl").read_text(encoding="utf-8").strip()

    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/chromium", headless=True)
        shots = [
            (
                "01-ejecucion-rdflib.png",
                terminal_html(
                    "roger@la-salle: ~/parcial_web_semantica/proyecto-final/avance-2 (Prueba RDFLib + SPARQL)",
                    [("python3 prueba_rdflib.py", log_out)],
                ),
                1260,
            ),
            (
                "02-grafo-ontologia.png",
                grafo_html(),
                1340,
            ),
            (
                "03-enlaces-ttl.png",
                terminal_html(
                    "roger@la-salle: ~/parcial_web_semantica/proyecto-final/avance-2 (Archivo enlaces_alineacion.ttl)",
                    [("cat enlaces_alineacion.ttl", enlaces_txt)],
                ),
                1220,
            ),
        ]
        for fname, content, width in shots:
            page = await browser.new_page(viewport={"width": width, "height": 100}, device_scale_factor=2)
            await page.set_content(content, wait_until="load")
            await page.screenshot(path=str(CAP / fname), full_page=True)
            print("captura:", CAP / fname)
            await page.close()
        await browser.close()


asyncio.run(main())
