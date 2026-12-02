"""Cifras reales de las dos pruebas técnicas (PP16 triaje de correo y PP19 Zapier → n8n), copiadas de sus
verificacion/resultados*.json a datos/pruebas.json. La página y la cabecera se construyen con esa copia; un test comprueba
que coincide con los repos hermanos cuando están al lado. Uso: python -m calc.pruebas (refresca la copia)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPIA = ROOT / "datos" / "pruebas.json"
PP16 = ROOT.parent / "pp16-triaje-correo" / "verificacion"
PP19 = ROOT.parent / "pp19-zapier-a-n8n" / "verificacion"


def desde_hermanos() -> dict:
    a = json.loads((PP16 / "resultados.json").read_text(encoding="utf-8"))
    c = json.loads((PP16 / "resultados-claude.json").read_text(encoding="utf-8"))
    b = json.loads((PP19 / "resultados.json").read_text(encoding="utf-8"))
    l2 = b["flows"]["level2"]
    scripts = b["server_scripts"]
    return {
        "pp16": {
            "url": "https://pp16-triaje-correo.vercel.app", "repo": "https://github.com/lopezyjeremy321-gif/pp16-triaje-correo",
            "correos_demo": a["summary"]["emails"], "borradores": a["summary"]["drafts"],
            "intentos_sin_aprobacion": a["safety"]["send_attempts_without_approval"], "bloqueados": a["safety"]["blocked"],
            "enviados_sin_aprobacion": a["safety"]["sent_without_approval"], "enviados_tras_editar": a["safety"]["sent_after_edit_without_reapproval"],
            "min_manual": a["summary"]["minutes_manual_estimate"], "min_triaje": a["summary"]["minutes_with_triage_estimate"],
            "ciega_offline": {k: a["blind_test"][k] for k in ("n", "correct", "to_human", "wrong")},
            "ciega_claude": {k: c["blind_test"][k] for k in ("n", "correct", "to_human", "wrong")}, "modelo_claude": c["model"],
        },
        "pp19": {
            "url": "https://pp19-zapier-a-n8n.vercel.app", "repo": "https://github.com/lopezyjeremy321-gif/pp19-zapier-a-n8n",
            "flujos_n8n_ok": l2["passed"], "flujos_n8n_total": l2["total"], "n8n_version": l2["n8n_version"],
            "logica_ok": b["flows"]["level1"]["passed"], "logica_total": b["flows"]["level1"]["total"],
            "rechazo_bloquea_envio": l2["rejection_blocks_send"], "alerta_de_error": l2["error_alert"],
            "scripts_ok": sum(1 for v in scripts.values() if v), "scripts_total": len(scripts),
        },
    }


if __name__ == "__main__":
    COPIA.parent.mkdir(exist_ok=True)
    COPIA.write_text(json.dumps(desde_hermanos(), ensure_ascii=False, indent=1), encoding="utf-8")
    print(COPIA.read_text(encoding="utf-8"))
