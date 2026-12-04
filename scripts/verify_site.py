"""Verificación de N19: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil 390 px sin scroll horizontal;
la calculadora usada de verdad (se cambian supuestos y se comparan las cifras con Python, incluido un caso que dice «no»);
la cabecera con las 5 estaciones y la compuerta; documentos servidos. Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from calc.ahorro import calcular  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/email-automation/", "/es/automatizacion-de-correo/", "/", "/es/", "/n8n-migration/", "/es/migracion-n8n/")
PUERTO = 5126
DOCS = ("CONTRATO.md", "RUNBOOK-ENDURECIMIENTO-VPS.md", "NOTA-DE-DATOS.md", "RETAINER.md", "PROPUESTA-PLANTILLA.md")


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def dinero(texto: str) -> float:
    neg = texto.strip().startswith("−")
    n = float(re.sub(r"[^\d]", "", texto) or 0)
    return -n if neg else n


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS[:2] + PAGINAS[4:]:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()

        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        leer = lambda: {k: pg.inner_text(f"#o-{k}") for k in ("horas", "tiempo", "plataforma", "neto", "recuperacion", "periodo")} | {"veredicto": pg.get_attribute("#veredicto", "data-veredicto"), "titulo": pg.inner_text("#v-tag")}
        inicial = leer()
        # Caso 1: inmobiliaria con 60 correos al día, hora a 8, factura de Make de 49, plan Estándar, paquete completo.
        caso1 = {"correos_dia": 60, "costo_hora": 8, "factura_saas": 49, "retainer": 250, "implementacion": 1500}
        for k, v in caso1.items():
            pg.fill(f"#f-{k}", str(v))
        final1 = leer()
        pg.locator("#calculadora").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "calculadora.png"))
        # Caso 2: solo migración (0 correos), factura baja: debe decir «no».
        caso2 = {"correos_dia": 0, "factura_saas": 40, "retainer": 150, "implementacion": 900}
        for k, v in caso2.items():
            pg.fill(f"#f-{k}", str(v))
        final2 = leer()
        estaciones = pg.locator(".ruta li").count()
        compuerta = pg.inner_text(".ruta li.gate .n")
        archivos = {f: (lambda r: r.status == 200 and len(r.body()) > 300)(pg.request.get(f"{base}/docs/{f}")) for f in DOCS}
        enlaces = {"pp16": pg.locator('a[href^="https://pp16-triaje-correo.vercel.app"]').count(), "pp19": pg.locator('a[href^="https://pp19-zapier-a-n8n.vercel.app"]').count()}
        pg.goto(base + PAGINAS[0])
        en_inicial = leer()
        ctx.close()

        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        pg.locator("#calculadora").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "movil-calculadora.png"))
        b.close()
    s.shutdown()

    esp0, esp1, esp2 = calcular(), calcular(caso1), calcular(caso2)
    out.update({"calculadora": {"inicial": inicial, "caso1": final1, "caso2": final2, "en_inicial": en_inicial}, "estaciones": estaciones, "compuerta": compuerta,
                "archivos": archivos, "enlaces": enlaces, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)

    def igual(pagina, esp):
        return (abs(dinero(pagina["neto"]) - round(esp["neto_mes"])) <= 1 and abs(dinero(pagina["plataforma"]) - round(esp["ahorro_plataforma_mes"])) <= 1
                and abs(dinero(pagina["periodo"]) - round(esp["total_periodo"])) <= 1 and pagina["veredicto"] == esp["veredicto"])

    res = {"fecha": "2026-12-02",
           "calculadora": {"por_defecto": {"pagina": inicial, "python": esp0},
                           "caso_inmobiliaria_60_correos": {"entrada": caso1, "pagina": final1, "python": esp1},
                           "caso_solo_migracion_factura_baja": {"entrada": caso2, "pagina": final2, "python": esp2}},
           "cabecera": {"estaciones": estaciones, "compuerta": compuerta}, "documentos": archivos, "enlaces_a_pruebas": enlaces,
           "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "calculadora_por_defecto_igual_que_python": igual(inicial, esp0) and igual(en_inicial, esp0),
        "calculadora_usada_caso1_igual_que_python": igual(final1, esp1),
        "calculadora_dice_no_cuando_no_conviene": final2["veredicto"] == "no" and esp2["veredicto"] == "no",
        "cabecera_5_estaciones_con_compuerta": estaciones == 5 and "/" in compuerta,
        "enlaza_pp16_y_pp19": enlaces["pp16"] >= 1 and enlaces["pp19"] >= 1,
        "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["criterios"], ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in out["axe"].items() if v}, ensure_ascii=False))
    print(json.dumps(res["calculadora"], ensure_ascii=False))


if __name__ == "__main__":
    main()
