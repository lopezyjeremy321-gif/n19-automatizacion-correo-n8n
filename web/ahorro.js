// Calculadora de ahorro de N19: tiempo de triaje + plataforma (Zapier/Make → n8n autoalojado) − servicio.
// Misma fórmula que calc/ahorro.py (un test la compara con node). No envía nada: el botón abre un correo con los números.
"use strict";
const N19 = {
  r2(x) { return Math.floor(x * 100 + 0.5) / 100; },
  num(v, defecto, maximo) {
    if (v === null || v === undefined || (typeof v === "string" && v.trim() === "")) return defecto;
    const x = Number(v);
    if (Number.isNaN(x)) return defecto;
    return Math.min(Math.max(x, 0), maximo);
  },
  calcular(defecto, entrada, umbrales) {
    const e = Object.assign({}, defecto, entrada || {});
    const n = N19.num, r2 = N19.r2;
    const correos = n(e.correos_dia, 0, 5000);
    const dias = n(e.dias_mes, 22, 31);
    const manual = n(e.min_manual, 2.5, 60);
    const triaje = Math.min(n(e.min_triaje, 0.43, 60), manual);
    const hora = n(e.costo_hora, 0, 500);
    const factura = n(e.factura_saas, 0, 100000);
    const vps = n(e.vps, 0, 10000);
    const retainer = n(e.retainer, 0, 10000);
    const impl = n(e.implementacion, 0, 100000);
    const meses = Math.max(1, Math.floor(n(e.meses, 12, 60)));

    const horas = correos * dias * (manual - triaje) / 60;
    const tiempo = horas * hora;
    const plataforma = factura - vps;
    const bruto = tiempo + plataforma;
    const neto = bruto - retainer;
    const recuperacion = neto > 0 ? impl / neto : null;
    const periodo = neto * meses - impl;
    let veredicto;
    if (neto <= 0) veredicto = "no";
    else if (recuperacion <= umbrales.conviene) veredicto = "conviene";
    else if (recuperacion <= umbrales.dudoso) veredicto = "dudoso";
    else veredicto = "lento";
    return {
      horas_mes: r2(horas), ahorro_tiempo_mes: r2(tiempo), ahorro_plataforma_mes: r2(plataforma), ahorro_bruto_mes: r2(bruto),
      neto_mes: r2(neto), recuperacion_meses: recuperacion === null ? null : r2(recuperacion), total_periodo: r2(periodo), meses, veredicto,
    };
  },
};
if (typeof module !== "undefined") module.exports = N19;

if (typeof document !== "undefined") {
  const f = document.getElementById("calc");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-calc").textContent);
    const es = document.documentElement.lang === "es";
    const loc = es ? "es-DO" : "en-US";
    const dinero = (x) => (x < 0 ? "−" : "") + "US$" + Math.abs(x).toLocaleString(loc, { maximumFractionDigits: 0 });
    const num1 = (x) => x.toLocaleString(loc, { maximumFractionDigits: 1 });
    const leer = () => {
      const d = new FormData(f);
      const entrada = {};
      Object.keys(c.defecto).forEach((k) => { if (d.has(k)) entrada[k] = d.get(k); });
      return N19.calcular(c.defecto, entrada, c.umbrales);
    };
    const pintar = () => {
      const r = leer();
      const t = c.textos;
      document.getElementById("o-horas").textContent = t.horas.replace("{h}", num1(r.horas_mes));
      document.getElementById("o-tiempo").textContent = dinero(r.ahorro_tiempo_mes);
      document.getElementById("o-plataforma").textContent = dinero(r.ahorro_plataforma_mes);
      document.getElementById("o-neto").textContent = dinero(r.neto_mes);
      document.getElementById("o-recuperacion").textContent = r.recuperacion_meses === null ? "—" : t.meses.replace("{m}", num1(r.recuperacion_meses));
      document.getElementById("o-periodo").textContent = dinero(r.total_periodo);
      document.getElementById("o-periodo-l").textContent = t.periodo.replace("{m}", r.meses);
      const v = document.getElementById("veredicto");
      v.className = "veredicto v-" + r.veredicto;
      v.dataset.veredicto = r.veredicto;
      document.getElementById("v-tag").textContent = t.veredictos[r.veredicto][0];
      document.getElementById("v-txt").textContent = t.veredictos[r.veredicto][1].replace("{m}", r.recuperacion_meses === null ? "—" : num1(r.recuperacion_meses));
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("input[name]")].map((el) => `${el.dataset.etiqueta}: ${el.value || "—"}`);
      lineas.push(`${c.textos.resumen}: ${dinero(r.neto_mes)} / ${es ? "mes" : "month"} · ${c.textos.veredictos[r.veredicto][0]}`);
      const asunto = encodeURIComponent(es ? "Cálculo de ahorro: correo + n8n" : "Savings estimate: email + n8n");
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
