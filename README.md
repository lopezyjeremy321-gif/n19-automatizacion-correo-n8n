# N19 · Automatización de correo + migración a n8n autoalojado, con endurecimiento y mantenimiento

Servicio de Jeremy López (Jeiperd Solutions): **triaje de correo con aprobación humana obligatoria**, migración de Zapier/Make a **n8n en el servidor del cliente**, **endurecimiento del VPS** y mantenimiento mensual. Reemplaza al N19 original (migraciones de sistemas heredados) según `LISTA-40-AUDITADA.md`.

Sitio: https://n19-automatizacion-correo-n8n.vercel.app/es/automatizacion-de-correo/ (EN: https://n19-automatizacion-correo-n8n.vercel.app/email-automation/)

![Página](docs/capturas/pagina-claro.png)
![Calculadora](docs/capturas/calculadora.png)

## Pruebas técnicas en las que se apoya (cifras reales, copiadas por `calc/pruebas.py` y comprobadas por un test)
| Prueba | Resultado |
|---|---|
| [PP16 triaje de correo](https://pp16-triaje-correo.vercel.app/es/demo/) | 115 de 115 intentos de envío sin aprobación bloqueados, 0 enviados · prueba ciega de 30 correos nuevos: clasificador sin conexión 7 correctos / 21 a una persona / 2 errores; Claude 30/30 |
| [PP19 Zapier → n8n](https://pp19-zapier-a-n8n.vercel.app/es/) | 12/12 flujos de punta a punta en n8n 3.4.1 real · rechazo bloquea el envío · 8/8 comprobaciones de los scripts del servidor (simulación) |

## Resultados de este repo (`verificacion/resultados.json`)
| Criterio | Resultado |
|---|---|
| Calculadora en el navegador = Python (por defecto EN/ES, caso de 60 correos, caso que dice «no») | sí |
| Pruebas unitarias (incluida JS = Python con node en 11 casos, con entradas raras) | 11/11 |
| axe WCAG 2.2 AA + buenas prácticas, EN/ES, claro y oscuro | 0 violaciones |
| Móvil 390 px sin scroll horizontal · errores JS | sí · 0 |

**Lectura honesta de la calculadora:** con los supuestos por defecto (120 correos al día, 10 US$/h, factura ficticia de 103,50 US$) sale un neto de ~856 US$/mes, pero casi todo es **tiempo de triaje estimado**, no medido en un cliente. Solo la migración, con una factura de 40 US$ y mantenimiento de 150 US$, **no conviene** y la calculadora lo dice. Cada supuesto está marcado como *demo*, *medido en demo* o *supuesto*.

## Estructura
```
calc/ahorro.py        fórmula y supuestos (fuente única) · web/ahorro.js repite la fórmula
calc/pruebas.py       copia las cifras de PP16/PP19 a datos/pruebas.json
negocio/              CONTRATO, RUNBOOK-ENDURECIMIENTO-VPS, NOTA-DE-DATOS, RETAINER, PROPUESTA-PLANTILLA,
                      TEXTOS-PLATAFORMAS y PROSPECCION (borradores), CRM.csv
scripts/build_site.py genera site/ · scripts/verify_site.py verifica (puerto 4700)
```

## Cómo correrlo
```
python -m calc.pruebas            # refresca la copia si cambian PP16/PP19
python scripts/build_site.py
python -m unittest discover -s tests -t .
python scripts/verify_site.py     # Playwright + axe-playwright-python
```

Autor: Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com · English: [README.en.md](README.en.md) · Licencia MIT
