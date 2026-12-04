"""Pruebas de N19: contraste de tokens, calculadora JS = Python (con node), reglas de la calculadora, cifras de PP16/PP19
iguales a los repos hermanos, contrato con aprobación humana obligatoria, runbook con todos los controles, palabras
prohibidas y correos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from calc.ahorro import DEFECTO, SUPUESTOS, UMBRAL_CONVIENE, UMBRAL_DUDOSO, calcular
from calc import pruebas

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#17202a", "#f4f6f9"), "texto tarjeta": ("#17202a", "#ffffff"), "apagado": ("#4a5360", "#ffffff"), "apagado papel": ("#4a5360", "#f4f6f9"),
         "enlace": ("#a12f1b", "#f4f6f9"), "enlace tarjeta": ("#a12f1b", "#ffffff"), "ok": ("#1f6b45", "#ffffff"), "aviso": ("#7a4f00", "#ffffff"),
         "insignia": ("#17202a", "#e8ebf0"), "botón principal": ("#f4f6f9", "#17202a"),
         "héroe": ("#eef1f7", "#141c30"), "héroe apagado": ("#b9c3d6", "#141c30"), "estación apagado": ("#b9c3d6", "#1b2540"), "estación texto": ("#eef1f7", "#1b2540"),
         "estación cifra": ("#8fe3b4", "#1b2540"), "compuerta": ("#ffb3a1", "#1b2540"), "kicker": ("#ffb3a1", "#141c30"), "botón héroe": ("#141c30", "#ffb3a1"),
         "oscuro texto": ("#ebeef4", "#0f1420"), "oscuro tarjeta": ("#ebeef4", "#161d2c"), "oscuro apagado": ("#b6bfcf", "#161d2c"), "oscuro apagado fondo": ("#b6bfcf", "#0f1420"),
         "oscuro enlace": ("#ff9f87", "#0f1420"), "oscuro enlace tarjeta": ("#ff9f87", "#161d2c"), "oscuro ok": ("#8fe3b4", "#161d2c"), "oscuro aviso": ("#ffd27a", "#161d2c"),
         "oscuro insignia": ("#ebeef4", "#1f2839"), "oscuro botón": ("#0f1420", "#ebeef4"), "oscuro héroe": ("#eef1f7", "#0b1120"), "oscuro héroe apagado": ("#b9c3d6", "#0b1120"),
         "oscuro kicker": ("#ffb3a1", "#0b1120")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)

    def test_pares_existen_en_css(self):
        css = (ROOT / "web" / "site.css").read_text(encoding="utf-8").lower()
        for k, (a, b) in PARES.items():
            self.assertIn(a, css, k)
            self.assertIn(b, css, k)


class Calculadora(unittest.TestCase):
    CASOS = [{}, {"correos_dia": 0}, {"correos_dia": 0, "retainer": 0}, {"factura_saas": 0, "correos_dia": 10, "costo_hora": 5},
             {"correos_dia": 40, "costo_hora": 4, "factura_saas": 30}, {"min_triaje": 99}, {"correos_dia": "", "meses": "abc"},
             {"correos_dia": -5, "vps": 1e9}, {"correos_dia": "33.5", "dias_mes": 20, "implementacion": 900, "retainer": 250, "meses": 24},
             {"correos_dia": 20, "costo_hora": 4, "factura_saas": 60, "retainer": 0, "implementacion": 1500}, {"correos_dia": 0.125, "min_manual": 0.5, "min_triaje": 0.25}]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        u = {"conviene": UMBRAL_CONVIENE, "dudoso": UMBRAL_DUDOSO}
        js = (f"const N=require({json.dumps(str(ROOT / 'web' / 'ahorro.js'))});"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(c=>N.calcular({json.dumps(DEFECTO)},c,{json.dumps(u)}))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [calcular(c) for c in self.CASOS])

    def test_reglas(self):
        r = calcular()
        self.assertEqual(r["horas_mes"], 91.08)                     # 120 × 22 × (2,5 − 0,43) / 60
        self.assertEqual(r["ahorro_plataforma_mes"], 95.5)          # 103,5 − 8
        self.assertEqual(r["neto_mes"], 856.3)
        self.assertEqual(r["veredicto"], "conviene")
        self.assertEqual(calcular({"correos_dia": 0})["veredicto"], "no")   # solo la migración con mantenimiento de 150: no conviene
        self.assertEqual(calcular({"min_triaje": 99})["horas_mes"], 0)       # el triaje nunca suma tiempo negativo
        lento = calcular({"correos_dia": 20, "costo_hora": 4, "factura_saas": 60, "retainer": 0, "implementacion": 1500})
        self.assertGreater(lento["recuperacion_meses"], UMBRAL_DUDOSO)
        self.assertEqual(lento["veredicto"], "lento")

    def test_supuestos_marcados(self):
        for k, s in SUPUESTOS.items():
            self.assertIn(s["origen"], ("demo", "medido en demo", "supuesto"), k)
            self.assertTrue(s["fuente"], k)
        self.assertEqual(SUPUESTOS["min_triaje"]["valor"], round(64 / 150, 2))


class Pruebas(unittest.TestCase):
    def test_copia_igual_que_hermanos(self):
        if not (pruebas.PP16 / "resultados.json").exists() or not (pruebas.PP19 / "resultados.json").exists():
            self.skipTest("pp16/pp19 no están al lado")
        copia = json.loads(pruebas.COPIA.read_text(encoding="utf-8"))
        self.assertEqual(copia, pruebas.desde_hermanos())

    def test_cero_envios_sin_aprobacion_en_las_pruebas(self):
        c = json.loads(pruebas.COPIA.read_text(encoding="utf-8"))
        self.assertEqual(c["pp16"]["enviados_sin_aprobacion"], 0)
        self.assertEqual(c["pp16"]["bloqueados"], c["pp16"]["intentos_sin_aprobacion"])
        self.assertTrue(c["pp19"]["rechazo_bloquea_envio"])


class Documentos(unittest.TestCase):
    def test_contrato_aprobacion_obligatoria(self):
        t = (ROOT / "negocio" / "CONTRATO.md").read_text(encoding="utf-8")
        for frase in ("Aprobación humana obligatoria", "sin que una persona autorizada del Cliente lo apruebe", "vuelve a necesitar aprobación",
                      "no aprueba envíos en nombre del Cliente", "intentar enviar sin aprobación", "No hay «soporte de por vida»", "Sustainable Use License"):
            self.assertIn(frase, t)

    def test_runbook_completo(self):
        t = (ROOT / "negocio" / "RUNBOOK-ENDURECIMIENTO-VPS.md").read_text(encoding="utf-8").lower()
        for control in ("ufw", "ssh solo con llave", "usuario sin privilegios", "unattended-upgrades", "fail2ban", "https", "age", "prueba de restauración",
                        "cola de aprobación", "audit.sh", "n8n_encryption_key", "vuelta atrás"):
            self.assertIn(control, t)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "calc", "datos"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".json"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
