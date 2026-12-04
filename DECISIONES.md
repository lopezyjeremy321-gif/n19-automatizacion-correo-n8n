# DECISIONES · N19

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | **N19 cambia de producto**: de «migraciones de sistemas heredados» a «automatización de correo + migración a n8n autoalojado con endurecimiento y retainer». | Lo manda `LISTA-40-AUDITADA.md` (v2, opinión de Argon aceptada: «diferencia frente a implementadores baratos»; el original no tenía datos de demanda). Se combinan PP21 (aquí PP16) y PP22 (aquí PP19). |
| 2026-12-02 | Del N19 original se conserva: especializarse por vertical, contrato con criterios de aceptación y manejo de datos (borrado al final), plan de corte con vuelta atrás, textos para Upwork/Contra/Workana, prospección en borrador, CRM y la regla de corte a 60 días (ajustada a 2 implementaciones pagadas). | Siguen valiendo para el servicio nuevo. Se descarta lo de Excel/Access y el diagnóstico de datos de US$500. |
| 2026-12-02 | Vertical: inmobiliarias y administradoras de propiedades bilingües (RD y Florida); segunda, ferreterías/distribuidoras. | Encaja con las demos PP16 (inmobiliaria) y PP19 (ferretería) y con el español nativo. |
| 2026-12-02 | Precios: Triaje US$500, Migración + endurecimiento US$900, Los dos US$1.500; mensualidad US$150/250/400. **[inferencia]** | Dentro del rango de la lista auditada (US$500–1.500 + US$150–400/mes, que viene de la auditoría de Muse, sin fuente propia). El reparto en paquetes y lo que incluye cada plan es propuesta mía. **Jeremy debe aprobarlo.** |
| 2026-12-02 | La mensualidad de N19 (desde US$150) es mayor que el plan de PP19 (US$49/99). | Aquí incluye el triaje (revisión de exactitud, base de conocimiento) además del servidor. Con solo migración y factura baja **no conviene**, y la calculadora lo dice. **[inferencia]** |
| 2026-12-02 | Calculadora: suma tiempo de triaje + ahorro de plataforma − mensualidad; recuperación de la implementación; veredicto conviene (≤ 6 meses) / dudoso (≤ 12) / no en el primer año / no. | Separar las dos fuentes de ahorro evita esconder que la migración sola rara vez paga el mantenimiento. Umbrales: **[inferencia]**. |
| 2026-12-02 | Supuestos por defecto marcados: 120 correos/día (demo), 0,43 min/correo con triaje (medido en la demo PP16: 64/150), 2,5 min a mano y 10 US$/h (supuestos), factura 103,50 (demo PP19), VPS 8 US$. | No se inventan precios de Zapier/Make: se pide la factura real. El costo por hora es del cliente. |
| 2026-12-02 | No se citan en la página cifras de mercado (Typeshare, LearnForge, Upwork). | Vienen del prompt vía la auditoría de Muse y no las abrí; mejor vender con las pruebas propias. |
| 2026-12-02 | Las cifras de PP16/PP19 se copian a `datos/pruebas.json` y un test compara con los repos hermanos. | Vercel sirve `site/` ya generado; la copia evita depender de rutas locales y el test evita que se desfase. |
| 2026-12-02 | Calculadora y contacto por `mailto:`; sin backend. | CSP con `form-action 'none'`; nada se envía a ningún servidor. |
| 2026-12-02 | Locale `es-DO` para cifras en ES (punto decimal, coma de miles). | Es la convención dominicana. |
| 2026-12-02 | Fuentes: Funnel Display 700, Familjen Grotesk 400/700, Spline Sans Mono 500 (OFL-1.1, Fontsource 5.3.0 vía jsDelivr). | Combinación no usada en los otros repos. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- Los productos «50% deposit» se cobran dos veces: al firmar y al entregar (el mismo enlace sirve para ambos pagos).
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Email triage setup · 50% deposit | US$250 | https://www.creem.io/payment/prod_3pMacOFu6Uss7vjpxfHbp4 |
| n8n migration + hardening · 50% deposit | US$450 | https://www.creem.io/payment/prod_29ESH2kPaEqgwtC03yRJjt |
| Email triage + n8n migration · 50% deposit | US$750 | https://www.creem.io/payment/prod_3OcaCwbHO8GPVUobmFH8Su |
| Automation maintenance · Essential | US$150/mes | https://www.creem.io/payment/prod_77VvyAT888WZAEWfHRKd3u |
| Automation maintenance · Standard | US$250/mes | https://www.creem.io/payment/prod_4hAcGxDVDYhZ7DJOfRatVs |
| Automation maintenance · Complete | US$400/mes | https://www.creem.io/payment/prod_3EjfNhR08A8kGhk2xgNT5N |


## 2026-12-04 · Página de migración a n8n

- Nueva página `/n8n-migration/` y `/es/migracion-n8n/` para el paquete «migración + endurecimiento» (US$900, depósito del 50 % con su enlace de Creem). Usa solo lo que ya describen el runbook, el contrato y PP19; 50 preguntas frecuentes por idioma en `seo/faq.json`.
- Un solo botón principal por página: los enlaces de compra que inyecta `creem.py` y el botón de la calculadora pasan a estilo secundario (`cta sec`).
- Se quitan señales de «hecho con IA»: kicker con puntos, fondos crema, bordes laterales de color y la palabra «real» como relleno. El H1 dice el servicio con las palabras que se buscan.
