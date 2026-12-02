# N19 · Email automation + self-hosted n8n migration, with server hardening and monthly care

Jeremy López's service (Jeiperd Solutions): **email triage with mandatory human approval**, Zapier/Make migration to **n8n on the client's own server**, **VPS hardening** and a monthly care plan.

Site: https://n19-automatizacion-correo-n8n.vercel.app/email-automation/ (ES: /es/automatizacion-de-correo/)

## Proof it builds on (real numbers, copied by `calc/pruebas.py` and checked by a test)
| Project | Result |
|---|---|
| [PP16 email triage](https://pp16-triaje-correo.vercel.app/demo/) | 115 of 115 unapproved send attempts blocked, 0 sent · blind test on 30 new emails: offline classifier 7 correct / 21 to a person / 2 wrong; Claude 30/30 |
| [PP19 Zapier → n8n](https://pp19-zapier-a-n8n.vercel.app/) | 12/12 flows end to end on real n8n 3.4.1 · rejection blocks the send · 8/8 server script checks (simulated) |

## This repo (`verificacion/resultados.json`)
Calculator in the browser equals Python (defaults in EN/ES, a 60-emails case, a case that says "don't") · 11/11 unit tests (incl. JS = Python via node) · axe 0 violations EN/ES light/dark · no horizontal scroll at 390 px · 0 JS errors.

**Honest reading:** with the default assumptions most of the saving is *estimated* triage time, not measured at a client. Migration alone with a low bill and a care plan does not pay off, and the calculator says so. Every assumption is labeled *demo*, *measured in demo* or *assumption*.

## Run
```
python scripts/build_site.py
python -m unittest discover -s tests -t .
python scripts/verify_site.py
```

Author: Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com · MIT License
