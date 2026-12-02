"""Calculadora de ahorro de N19 (fuente única; web/ahorro.js repite la misma fórmula y un test compara ambas con node).

Suma dos ahorros independientes y resta lo que cuesta el servicio:
  1. Tiempo de triaje: correos al día × días al mes × (minutos a mano − minutos revisando borradores) → horas × costo por hora.
  2. Plataforma: factura mensual de Zapier/Make − servidor propio (VPS) para n8n autoalojado.
  3. Servicio: mensualidad (retainer) cada mes + implementación una vez.

Cada supuesto lleva su origen: «demo» (dato ficticio del caso de ejemplo), «medido en demo» (sale de una prueba técnica con
datos ficticios) o «supuesto» (cifra a confirmar con el cliente). Ninguno es un dato de un cliente real.
"""
from __future__ import annotations

import math

# Minutos por correo con triaje: los 64 minutos estimados para 150 correos en la demo PP16 (64/150 = 0,43).
PP16_MIN_TRIAJE = 64
PP16_CORREOS = 150

SUPUESTOS = {
    "correos_dia": {"valor": 120, "origen": "demo", "fuente": "Persona del prompt PP21: inmobiliaria con 120 correos al día (ficticia)."},
    "dias_mes": {"valor": 22, "origen": "supuesto", "fuente": "Días laborables de un mes típico."},
    "min_manual": {"valor": 2.5, "origen": "supuesto", "fuente": "Supuesto publicado en PP16: leer y contestar un correo a mano."},
    "min_triaje": {"valor": round(PP16_MIN_TRIAJE / PP16_CORREOS, 2), "origen": "medido en demo",
                   "fuente": "PP16: 150 correos ficticios → ~64 minutos de revisión (0,4 min por borrador, 0,1 por spam, 2,5 por «incierto»)."},
    "costo_hora": {"valor": 10, "origen": "supuesto", "fuente": "Lo que le cuesta al negocio una hora de quien contesta el correo; cámbielo por el suyo."},
    "factura_saas": {"valor": 103.5, "origen": "demo", "fuente": "Factura ficticia de Zapier de la Ferretería Los Alcarrizos (demo PP19)."},
    "vps": {"valor": 8, "origen": "supuesto", "fuente": "VPS de 2 vCPU / 4 GB (PP19 usa 8 US$/mes; suele costar 6–12)."},
    "retainer": {"valor": 150, "origen": "supuesto", "fuente": "Mensualidad más baja de N19 (150–400 US$/mes) [inferencia]."},
    "implementacion": {"valor": 1500, "origen": "supuesto", "fuente": "Paquete completo de N19 (triaje + migración + endurecimiento) [inferencia]."},
    "meses": {"valor": 12, "origen": "supuesto", "fuente": "Horizonte de comparación."},
}
DEFECTO = {k: v["valor"] for k, v in SUPUESTOS.items()}
UMBRAL_CONVIENE = 6   # meses de recuperación para decir «conviene»
UMBRAL_DUDOSO = 12    # más de esto: «dudoso»


def r2(x: float) -> float:
    """Redondeo a 2 decimales «hacia arriba en el medio», igual que Math.round de JS (Python round() redondea al par)."""
    return math.floor(x * 100 + 0.5) / 100


def _num(v, defecto: float, maximo: float) -> float:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return defecto
    if math.isnan(x):
        return defecto
    return min(max(x, 0.0), maximo)


def calcular(entrada: dict | None = None) -> dict:
    e = {**DEFECTO, **(entrada or {})}
    correos = _num(e["correos_dia"], 0, 5000)
    dias = _num(e["dias_mes"], 22, 31)
    manual = _num(e["min_manual"], 2.5, 60)
    triaje = min(_num(e["min_triaje"], 0.43, 60), manual)
    hora = _num(e["costo_hora"], 0, 500)
    factura = _num(e["factura_saas"], 0, 100000)
    vps = _num(e["vps"], 0, 10000)
    retainer = _num(e["retainer"], 0, 10000)
    impl = _num(e["implementacion"], 0, 100000)
    meses = max(1, math.floor(_num(e["meses"], 12, 60)))

    horas = correos * dias * (manual - triaje) / 60
    tiempo = horas * hora
    plataforma = factura - vps
    bruto = tiempo + plataforma
    neto = bruto - retainer
    recuperacion = impl / neto if neto > 0 else None
    periodo = neto * meses - impl
    if neto <= 0:
        veredicto = "no"
    elif recuperacion <= UMBRAL_CONVIENE:
        veredicto = "conviene"
    elif recuperacion <= UMBRAL_DUDOSO:
        veredicto = "dudoso"
    else:
        veredicto = "lento"
    return {"horas_mes": r2(horas), "ahorro_tiempo_mes": r2(tiempo), "ahorro_plataforma_mes": r2(plataforma),
            "ahorro_bruto_mes": r2(bruto), "neto_mes": r2(neto), "recuperacion_meses": r2(recuperacion) if recuperacion is not None else None,
            "total_periodo": r2(periodo), "meses": meses, "veredicto": veredicto}


if __name__ == "__main__":
    import json
    print(json.dumps(calcular(), ensure_ascii=False, indent=1))
