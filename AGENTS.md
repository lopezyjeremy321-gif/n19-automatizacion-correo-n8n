# AGENTS.md · N19 Automatización de correo + n8n autoalojado

Servicio sobre dos pruebas técnicas: PP16 (`../pp16-triaje-correo`) y PP19 (`../pp19-zapier-a-n8n`). **No modificar esos repos desde aquí.**

| Qué | Dónde / comando |
|---|---|
| Fórmula y supuestos de la calculadora (fuente única) | `calc/ahorro.py`; `web/ahorro.js` repite la fórmula y un test compara ambas con node |
| Cifras de PP16/PP19 | `python -m calc.pruebas` → `datos/pruebas.json` (un test exige que coincida con los hermanos) |
| Página /email-automation/ y /es/automatizacion-de-correo/ | `python scripts/build_site.py` → `site/` (Vercel `n19-automatizacion-correo-n8n`, Root Directory `site`) |
| Verificación (puerto 4700) | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Negocio | `negocio/` (contrato, runbook, nota de datos, retainer, propuesta; textos y prospección son BORRADORES) |

## Reglas
- **Nada se envía sin aprobación humana**: en el código de cualquier flujo, en las pruebas y en el contrato (cláusula 2). No ofrecer «respuesta automática».
- Solo servidores del cliente con contrato firmado; nunca escanear ni probar sistemas de terceros ni de prospectos.
- Credenciales solo en el gestor de credenciales de n8n del cliente; nunca en el repo.
- Precios = [inferencia] hasta que Jeremy los apruebe. Sin «soporte de por vida».
- Prohibido sin Jeremy: enviar, publicar en plataformas, firmar, crear cuentas.
