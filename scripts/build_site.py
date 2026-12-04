"""Genera site/: /email-automation/ (EN, también en /) y /es/automatizacion-de-correo/ (ES, también en /es/).
Cabecera «la compuerta»: la ruta de un correo con las cifras reales de PP16 y PP19 (datos/pruebas.json). Calculadora de
ahorro con supuestos editables y marcados (calc/ahorro.py = web/ahorro.js), precios [inferencia], endurecimiento,
cláusula de aprobación humana y documentos. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from calc.ahorro import DEFECTO, SUPUESTOS, UMBRAL_CONVIENE, UMBRAL_DUDOSO  # noqa: E402

SITE = ROOT / "site"
URL = "https://n19-automatizacion-correo-n8n.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n19-automatizacion-correo-n8n"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
P = json.loads((ROOT / "datos" / "pruebas.json").read_text(encoding="utf-8"))
A, B = P["pp16"], P["pp19"]
E = html.escape
PATHS = {"en": "/email-automation/", "es": "/es/automatizacion-de-correo/"}
DOCS = [("CONTRATO.md", "Contract template (mandatory human approval for sends)", "Plantilla de contrato (aprobación humana obligatoria para envíos)"),
        ("RUNBOOK-ENDURECIMIENTO-VPS.md", "VPS hardening runbook and checklist", "Runbook y lista de endurecimiento del VPS"),
        ("NOTA-DE-DATOS.md", "Data handling note", "Nota de tratamiento de datos"),
        ("RETAINER.md", "Monthly care plans", "Planes de mantenimiento mensual"),
        ("PROPUESTA-PLANTILLA.md", "Proposal template", "Plantilla de propuesta")]
# Paquetes y mensualidades: [inferencia] dentro del rango de la lista auditada (US$500–1.500 + US$150–400/mes). Jeremy debe aprobarlos.
PAQUETES = [(500, {"en": "Email triage", "es": "Triaje de correo"},
             {"en": ["1 Gmail or Microsoft 365 mailbox, least-privilege access", "Categories, data extraction and drafts in your tone, citing your FAQ", "Approval queue with notice on Slack, Telegram or email", "Accuracy measured on your own emails before switching on"],
              "es": ["1 buzón de Gmail o Microsoft 365, con permisos mínimos", "Categorías, extracción de datos y borradores con su tono y citas a sus respuestas frecuentes", "Cola de aprobación con aviso por Slack, Telegram o correo", "Exactitud medida con sus propios correos antes de activarlo"]}),
            (900, {"en": "n8n migration + hardening", "es": "Migración a n8n + endurecimiento"},
             {"en": ["Inventory of your Zaps or Make scenarios, up to 12 flows rebuilt and tested", "Hardened VPS in your name (full checklist below)", "Encrypted off-server backups with a restore test", "One week running in parallel, with rollback"],
              "es": ["Inventario de sus Zaps o escenarios de Make; hasta 12 flujos reconstruidos y probados", "VPS a su nombre, endurecido (lista completa abajo)", "Copias cifradas fuera del servidor con prueba de restauración", "Una semana en paralelo, con vuelta atrás"]}),
            (1500, {"en": "Both", "es": "Los dos"},
             {"en": ["Triage running on n8n on your own server", "Up to 2 mailboxes and 12 flows", "Every outbound flow behind the approval queue", "30 days of fixes included, as in every package"],
              "es": ["El triaje corriendo en n8n en su propio servidor", "Hasta 2 buzones y 12 flujos", "Todo flujo que envía a terceros pasa por la cola de aprobación", "30 días de corrección incluidos, como en todos los paquetes"]})]
MENSUAL = [(150, {"en": "Essential", "es": "Esencial"}), (250, {"en": "Standard", "es": "Estándar"}), (400, {"en": "Complete", "es": "Completo"})]
CAMPOS = [  # (clave, paso, grupo) y textos por idioma
    ("correos_dia", 1, "t"), ("dias_mes", 1, "t"), ("min_manual", 0.1, "t"), ("min_triaje", 0.01, "t"), ("costo_hora", 0.5, "t"),
    ("factura_saas", 0.5, "p"), ("vps", 0.5, "p"), ("retainer", 1, "s"), ("implementacion", 50, "s"), ("meses", 1, "s")]
ORIGEN = {"demo": ("demo", "demo", "b-demo"), "medido en demo": ("measured in demo", "medido en demo", "b-medido"), "supuesto": ("assumption", "supuesto", "b-sup")}

T = {
    "en": {"other": PATHS["es"], "ol": "Español", "title": "Email automation + self-hosted n8n on a hardened server",
           "desc": "Email triage with mandatory human approval, Zapier/Make to self-hosted n8n migration, VPS hardening and a monthly care plan. Savings calculator with visible assumptions.",
           "skip": "Skip to content", "tag": "Jeremy López · Jeiperd Solutions",
           "h1": "Email automation with self-hosted n8n and human approval",
           "hero": "Drafts, not auto-replies: nothing is sent without a yes from your team. I set up email triage on Gmail or Microsoft 365 with a human approval queue, move your Zaps or Make scenarios to self-hosted n8n, and harden the server. Then I keep it patched, backed up and tested every month.",
           "cta": "Calculate your savings", "cta2": "Book 15 minutes",
           "ruta_h": "The path of an email, with the measured numbers from my two public test projects",
           "ruta": [(str(A["correos_demo"]), "fictional emails classified", "PP16"), (str(A["borradores"]), "drafts waiting in the queue", "PP16"),
                    (f'{A["bloqueados"]}/{A["intentos_sin_aprobacion"]}', f'send attempts without approval blocked · {A["enviados_sin_aprobacion"]} sent', "PP16 · approval gate"),
                    (f'{B["flujos_n8n_ok"]}/{B["flujos_n8n_total"]}', f'flows passing end to end on real n8n {B["n8n_version"]}', "PP19"),
                    (f'{B["scripts_ok"]}/{B["scripts_total"]}', "server hardening and backup script checks (simulated)", "PP19")],
           "fases_h": "What the service includes", "fases": [
               ("1 · Email triage", "Each email is classified (sales, support, billing, spam, urgent, or “uncertain” for a person), key data extracted and a draft written citing your own FAQ."),
               ("2 · Approval queue", "Every draft waits for Approve / Edit / Reject. Editing after approval needs approval again. Approvals are logged: who, when, exact text."),
               ("3 · Zapier/Make → n8n", "Inventory with tasks per month, node-by-node equivalents, flows rebuilt and tested, a week in parallel and a rollback plan."),
               ("4 · Hardened server", "Firewall, key-only SSH, non-root user, automatic security updates, fail2ban, HTTPS, encrypted off-server backups with a restore test."),
               ("5 · Monthly care", "Patches, n8n updates tested in a lab first, a monthly restore test, error alerts and a short report. No “lifetime support”: n8n changes several times a year.")],
           "pruebas_h": "The proof, with the weak numbers too",
           "pp16_h": "PP16 · Email triage with human approval", "pp19_h": "PP19 · Zapier → self-hosted n8n",
           "pp16": [f'{A["bloqueados"]} of {A["intentos_sin_aprobacion"]} send attempts without approval blocked; {A["enviados_sin_aprobacion"]} sent; editing after approval also blocked.',
                    f'Estimated review time for {A["correos_demo"]} demo emails: {A["min_manual"]} → ~{A["min_triaje"]} minutes (published assumptions).',
                    f'Blind test, 30 new emails · offline classifier: {A["ciega_offline"]["correct"]} correct, {A["ciega_offline"]["to_human"]} to a person, {A["ciega_offline"]["wrong"]} wrong.',
                    f'Same blind test · Claude ({A["modelo_claude"]}): {A["ciega_claude"]["correct"]} correct, {A["ciega_claude"]["to_human"]} to a person, {A["ciega_claude"]["wrong"]} wrong.'],
           "pp19": [f'{B["flujos_n8n_ok"]}/{B["flujos_n8n_total"]} flows pass end to end on real n8n {B["n8n_version"]} with Postgres (webhook → approval → send).',
                    f'Logic of every step run with sample data: {B["logica_ok"]}/{B["logica_total"]}.',
                    "Rejecting blocks the send; an error fires an alert." if B["rechazo_bloquea_envio"] and B["alerta_de_error"] else "See the repo for rejection and alert results.",
                    f'Server scripts (syntax + dry run on Ubuntu, nothing changed): {B["scripts_ok"]}/{B["scripts_total"]}.'],
           "ver_demo": "Try the triage demo", "ver_caso": "See the n8n case", "repo": "Code",
           "honesto": "Read this before the calculator: the offline classifier does not reach 90% on new emails; with Claude the blind test was 30/30, but those 30 emails were written by me and are clearer than real mail. The demo companies and their volumes are fictional. On your mailbox I measure a baseline and the real accuracy before switching anything on.",
           "calc_h": "Savings calculator", "calc_p": "Two savings added up: hours of email triage, and the platform bill (Zapier/Make minus your own server). Minus what the service costs. Every number is editable; each one is labeled demo (fictional example), measured in demo, or assumption. Nothing is sent: the button opens an email with your numbers.",
           "grupos": {"t": "Email triage time", "p": "Platform bill", "s": "Service cost"},
           "campos": {"correos_dia": ("Emails per day", "Demo persona: a realty with 120 emails a day (fictional)."),
                      "dias_mes": ("Working days per month", "A typical month."),
                      "min_manual": ("Minutes per email by hand", "Assumption published in PP16: read and answer one email."),
                      "min_triaje": ("Minutes per email with triage", "PP16: 150 fictional emails → ~64 minutes of review (0.4 per draft, 0.1 per spam, 2.5 per “uncertain”)."),
                      "costo_hora": ("Cost of one hour of whoever answers email (US$)", "Replace with yours."),
                      "factura_saas": ("Zapier or Make bill per month (US$)", "Fictional bill of the PP19 demo hardware store. Use your real invoice; set 0 if you don't use them."),
                      "vps": ("Your server per month (US$)", "A 2 vCPU / 4 GB VPS usually costs 6–12."),
                      "retainer": ("Monthly care plan (US$)", "150, 250 or 400 [inference]; 0 if you don't want one."),
                      "implementacion": ("One-time setup (US$)", "500, 900 or 1,500 [inference]."),
                      "meses": ("Months to compare", "Comparison horizon.")},
           "out": {"horas": "Hours freed per month", "tiempo": "Value of that time / month", "plataforma": "Platform saving / month", "neto": "Net / month after the care plan", "recuperacion": "Setup pays back in"},
           "txt": {"horas": "{h} h", "meses": "{m} months", "periodo": "Net over {m} months (after setup)", "resumen": "Net",
                   "veredictos": {"conviene": ["Worth it", "The setup pays back in {m} months."],
                                  "dudoso": ["Borderline", "It takes {m} months to pay back. Check the assumptions with your real numbers first."],
                                  "lento": ["Not in the first year", "It takes {m} months to pay back. With these numbers I would not recommend it yet."],
                                  "no": ["Don't do it", "With these numbers the monthly cost is higher than the saving. Stay as you are."]}},
           "calc_btn": "Email me these numbers",
           "precios_h": "Prices", "precios_n": "Opening prices, to be validated with the first clients. Your server, backup storage and any AI API are in your name and paid directly to each provider.",
           "mensual_h": "Monthly care", "mensual_l": "What each plan includes",
           "hard_h": "Server hardening checklist", "hard": ["Firewall: only 22, 80 and 443; n8n never exposed directly", "SSH with keys only, no root login", "Non-root user with sudo", "Automatic security updates", "fail2ban on SSH", "HTTPS with HSTS (Caddy)", "n8n pinned to a version, encryption key kept off the server", "Encrypted off-server backups (age) with a monthly restore test", "Human approval queue for every flow that sends to third parties", "Error alerts and a read-only audit script"],
           "hard_l": "Full runbook",
           "clausula_h": "The contract clause that never changes",
           "clausula": "No implemented flow sends, publishes or communicates anything to third parties without the explicit approval of an authorized person on your team. If an approved draft is edited, it needs approval again. I never approve on your behalf. Acceptance tests include trying to send without approval: it must be blocked.",
           "no_h": "What I don't do", "no": ["Auto-replies that send without a person", "Host n8n for several clients on my server or resell access (n8n's Sustainable Use License)", "Keep credentials in repos, emails or chats", "Promise accuracy before measuring it on your own emails", "Promise that the server can't be breached or that you comply with any law", "“Lifetime support”"],
           "docs_h": "Templates and documents", "faq_h": "Questions",
           "faq": [("Does it reply on its own?", "No. It writes drafts; a person approves every send. That is in the code, in the tests and in the contract."),
                   ("Why not stay on Zapier or Make?", "If your bill is low, stay: the calculator says so. Self-hosted n8n pays off with higher bills, more volume, or when you want the data on your own server."),
                   ("Which AI model does the triage use?", "Your choice: Claude through the official API with your own key (30/30 on my blind test), or a local classifier that never sends email out but hands more emails to a person."),
                   ("Whose is the server?", "Yours: the VPS, the backup storage and the keys are in your name. I work as a contractor with an account you can revoke.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"other": PATHS["en"], "ol": "English", "title": "Automatización de correo + n8n autoalojado en un servidor endurecido",
           "desc": "Triaje de correo con aprobación humana obligatoria, migración de Zapier/Make a n8n autoalojado, endurecimiento del VPS y mantenimiento mensual. Calculadora de ahorro con supuestos a la vista.",
           "skip": "Saltar al contenido", "tag": "Jeremy López · Jeiperd Solutions",
           "h1": "Automatización de correo con n8n autoalojado y aprobación humana",
           "hero": "Borradores, no respuestas automáticas: nada sale sin un sí de su equipo. Instalo un triaje de correo en Gmail o Microsoft 365 con cola de aprobación humana, paso sus Zaps o escenarios de Make a n8n autoalojado y endurezco el servidor. Después lo mantengo con parches, copias y pruebas cada mes.",
           "cta": "Calcule su ahorro", "cta2": "Agenda 15 minutos",
           "ruta_h": "El camino de un correo, con las cifras medidas en mis dos proyectos de prueba públicos",
           "ruta": [(str(A["correos_demo"]), "correos ficticios clasificados", "PP16"), (str(A["borradores"]), "borradores esperando en la cola", "PP16"),
                    (f'{A["bloqueados"]}/{A["intentos_sin_aprobacion"]}', f'intentos de envío sin aprobación bloqueados · {A["enviados_sin_aprobacion"]} enviados', "PP16 · compuerta de aprobación"),
                    (f'{B["flujos_n8n_ok"]}/{B["flujos_n8n_total"]}', f'flujos que pasan de punta a punta en n8n {B["n8n_version"]} real', "PP19"),
                    (f'{B["scripts_ok"]}/{B["scripts_total"]}', "comprobaciones de los scripts de endurecimiento y copias (simulación)", "PP19")],
           "fases_h": "Qué incluye el servicio", "fases": [
               ("1 · Triaje de correo", "Cada correo se clasifica (ventas, soporte, facturación, spam, urgente, o «incierto» para una persona), se extraen los datos clave y se redacta un borrador con citas a sus respuestas frecuentes."),
               ("2 · Cola de aprobación", "Cada borrador espera Aprobar / Editar / Rechazar. Si se edita después de aprobar, vuelve a necesitar aprobación. Queda registro: quién, cuándo y el texto exacto."),
               ("3 · Zapier/Make → n8n", "Inventario con tareas al mes, equivalencias nodo por nodo, flujos reconstruidos y probados, una semana en paralelo y plan de vuelta atrás."),
               ("4 · Servidor endurecido", "Firewall, SSH solo con llave, usuario sin privilegios, actualizaciones automáticas de seguridad, fail2ban, HTTPS y copias cifradas fuera del servidor con prueba de restauración."),
               ("5 · Mantenimiento mensual", "Parches, actualizaciones de n8n probadas antes en laboratorio, prueba de restauración mensual, alertas de error e informe corto. Sin «soporte de por vida»: n8n cambia varias veces al año.")],
           "pruebas_h": "Las pruebas, también con los números flojos",
           "pp16_h": "PP16 · Triaje de correo con aprobación humana", "pp19_h": "PP19 · Zapier → n8n autoalojado",
           "pp16": [f'{A["bloqueados"]} de {A["intentos_sin_aprobacion"]} intentos de envío sin aprobación bloqueados; {A["enviados_sin_aprobacion"]} enviados; también se bloquea enviar tras editar un borrador aprobado.',
                    f'Tiempo estimado de revisión de {A["correos_demo"]} correos demo: {A["min_manual"]} → ~{A["min_triaje"]} minutos (supuestos publicados).',
                    f'Prueba ciega, 30 correos nuevos · clasificador sin conexión: {A["ciega_offline"]["correct"]} correctos, {A["ciega_offline"]["to_human"]} a una persona, {A["ciega_offline"]["wrong"]} errores.',
                    f'Misma prueba ciega · Claude ({A["modelo_claude"]}): {A["ciega_claude"]["correct"]} correctos, {A["ciega_claude"]["to_human"]} a una persona, {A["ciega_claude"]["wrong"]} errores.'],
           "pp19": [f'{B["flujos_n8n_ok"]}/{B["flujos_n8n_total"]} flujos pasan de punta a punta en n8n {B["n8n_version"]} real con Postgres (webhook → aprobación → envío).',
                    f'Lógica de cada paso ejecutada con datos de ejemplo: {B["logica_ok"]}/{B["logica_total"]}.',
                    "Rechazar bloquea el envío; un error dispara una alerta." if B["rechazo_bloquea_envio"] and B["alerta_de_error"] else "Vea el repositorio para el rechazo y las alertas.",
                    f'Scripts del servidor (sintaxis + simulación en Ubuntu, sin cambiar nada): {B["scripts_ok"]}/{B["scripts_total"]}.'],
           "ver_demo": "Probar la demo de triaje", "ver_caso": "Ver el caso n8n", "repo": "Código",
           "honesto": "Lea esto antes de la calculadora: el clasificador sin conexión no llega al 90 % con correos nuevos; con Claude la prueba ciega dio 30/30, pero esos 30 correos los escribí yo y son más claros que los reales. Las empresas demo y sus volúmenes son ficticios. En su bandeja mido primero una línea base y la exactitud real, antes de activar nada.",
           "calc_h": "Calculadora de ahorro", "calc_p": "Suma dos ahorros: horas de triaje de correo y la factura de la plataforma (Zapier/Make menos su propio servidor). Resta lo que cuesta el servicio. Todas las cifras se pueden cambiar; cada una está marcada como demo (ejemplo ficticio), medido en demo o supuesto. No se envía nada: el botón abre un correo con sus números.",
           "grupos": {"t": "Tiempo de triaje de correo", "p": "Factura de la plataforma", "s": "Costo del servicio"},
           "campos": {"correos_dia": ("Correos al día", "Persona demo: una inmobiliaria con 120 correos al día (ficticia)."),
                      "dias_mes": ("Días laborables al mes", "Un mes típico."),
                      "min_manual": ("Minutos por correo a mano", "Supuesto publicado en PP16: leer y contestar un correo."),
                      "min_triaje": ("Minutos por correo con triaje", "PP16: 150 correos ficticios → ~64 minutos de revisión (0,4 por borrador, 0,1 por spam, 2,5 por «incierto»)."),
                      "costo_hora": ("Costo de una hora de quien contesta el correo (US$)", "Cámbielo por el suyo."),
                      "factura_saas": ("Factura de Zapier o Make al mes (US$)", "Factura ficticia de la ferretería demo de PP19. Use su factura real; 0 si no los usa."),
                      "vps": ("Su servidor al mes (US$)", "Un VPS de 2 vCPU / 4 GB suele costar 6–12."),
                      "retainer": ("Mantenimiento mensual (US$)", "150, 250 o 400 [inferencia]; 0 si no lo quiere."),
                      "implementacion": ("Implementación, pago único (US$)", "500, 900 o 1.500 [inferencia]."),
                      "meses": ("Meses a comparar", "Horizonte de comparación.")},
           "out": {"horas": "Horas liberadas al mes", "tiempo": "Valor de ese tiempo / mes", "plataforma": "Ahorro de plataforma / mes", "neto": "Neto / mes tras el mantenimiento", "recuperacion": "La implementación se recupera en"},
           "txt": {"horas": "{h} h", "meses": "{m} meses", "periodo": "Neto en {m} meses (tras la implementación)", "resumen": "Neto",
                   "veredictos": {"conviene": ["Conviene", "La implementación se recupera en {m} meses."],
                                  "dudoso": ["Dudoso", "Tarda {m} meses en recuperarse. Revise antes los supuestos con sus números reales."],
                                  "lento": ["No en el primer año", "Tarda {m} meses en recuperarse. Con estos números no se lo recomendaría todavía."],
                                  "no": ["No lo haga", "Con estos números el costo mensual supera el ahorro. Quédese como está."]}},
           "calc_btn": "Enviarme estos números",
           "precios_h": "Precios", "precios_n": "Precios de apertura, a validar con los primeros clientes. El servidor, el almacenamiento de copias y la API de IA van a su nombre y se pagan directo a cada proveedor.",
           "mensual_h": "Mantenimiento mensual", "mensual_l": "Qué incluye cada plan",
           "hard_h": "Lista de endurecimiento del servidor", "hard": ["Firewall: solo 22, 80 y 443; n8n nunca expuesto directo", "SSH solo con llave, sin entrada de root", "Usuario sin privilegios con sudo", "Actualizaciones automáticas de seguridad", "fail2ban en SSH", "HTTPS con HSTS (Caddy)", "n8n con versión fija y clave de cifrado guardada fuera del servidor", "Copias cifradas fuera del servidor (age) con prueba de restauración mensual", "Cola de aprobación humana en todo flujo que envía a terceros", "Alertas de error y script de auditoría de solo lectura"],
           "hard_l": "Runbook completo",
           "clausula_h": "La cláusula del contrato que no cambia",
           "clausula": "Ningún flujo implementado envía, publica ni comunica nada a terceros sin la aprobación expresa de una persona autorizada de su equipo. Si un borrador aprobado se edita, vuelve a necesitar aprobación. Yo nunca apruebo en su nombre. Las pruebas de aceptación incluyen intentar enviar sin aprobación: tiene que quedar bloqueado.",
           "no_h": "Lo que no hago", "no": ["Respuestas automáticas que salen sin una persona", "Alojar n8n de varios clientes en mi servidor ni revender el acceso (licencia Sustainable Use de n8n)", "Guardar credenciales en repositorios, correos o chats", "Prometer exactitud antes de medirla con sus propios correos", "Prometer que el servidor es invulnerable ni que usted cumple alguna ley", "«Soporte de por vida»"],
           "docs_h": "Plantillas y documentos", "faq_h": "Preguntas",
           "faq": [("¿Contesta solo?", "No. Redacta borradores; una persona aprueba cada envío. Está en el código, en las pruebas y en el contrato."),
                   ("¿Por qué no seguir en Zapier o Make?", "Si su factura es baja, quédese: la calculadora se lo dice. n8n autoalojado conviene con facturas altas, más volumen o cuando quiere los datos en su propio servidor."),
                   ("¿Qué modelo de IA usa el triaje?", "Usted elige: Claude por la API oficial con su propia clave (30/30 en mi prueba ciega) o un clasificador local que no saca los correos de su servidor pero pasa más correos a una persona."),
                   ("¿De quién es el servidor?", "Suyo: el VPS, el almacenamiento de copias y las claves están a su nombre. Yo trabajo como contratista con una cuenta que usted puede revocar.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


# Página propia de la migración + endurecimiento (producto aparte en Creem). Solo hechos del repo: PAQUETES, CONTRATO.md,
# RUNBOOK-ENDURECIMIENTO-VPS.md, RETAINER.md, PROPUESTA-PLANTILLA.md y datos/pruebas.json (PP19).
CREEM = json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8"))
creem_url = lambda nombre: next(l["url"] for l in CREEM if l["nombre"] == nombre)  # noqa: E731
MIG = {
    "en": {"path": "/n8n-migration/", "h1": "Zapier and Make to self-hosted n8n migration, with server hardening",
           "mas": "n8n migration + hardening: what is included and how the cutover works",
           "intro": "I move your Zaps or Make scenarios to n8n on a server in your name, harden that server and run both side by side for a week before you switch off the old plan.",
           "precio": "US$900 fixed price: 50% (US$450) to start and 50% on acceptance. The server and backup storage are in your name and you pay each provider directly.",
           "cta": "Pay the US$450 deposit", "o": "or", "cal": "book 15 minutes first",
           "inc_h": "What's included", "inc": ["Inventory of your Zaps or Make scenarios; up to 12 flows rebuilt in n8n and tested", "A VPS in your name, hardened with the checklist below",
                                             "Encrypted off-server backups with a restore test on delivery day", "One week running in parallel with Zapier or Make, with rollback",
                                             "30 days of fixes included", "Every flow that sends to third parties goes through a human approval queue"],
           "corte_h": "How the cutover and acceptance work", "corte": [
               "Zapier or Make stays active for 7 days while n8n runs alongside. If a flow fails, it is switched off in n8n and the Zap is turned back on.",
               "Each migrated flow passes its test with test data, and each flow that sends something to third parties proves it does not send without approval.",
               "The read-only audit script shows OK on every control and a restore of the encrypted backup is completed.",
               "You cancel your old plan only after you accept."],
           "aporta_h": "What you provide", "aporta": [
               "The server provider account and the backup storage, in your name and with your payment method.",
               "A domain or subdomain pointing to the server; you or your DNS provider make that change.",
               "The private key for the encrypted backups stays with you; the server only gets the public key.",
               "A contact person with authority to approve."],
           "prueba_h": "Tested before selling it", "prueba": f'In the public PP19 project, {B["flujos_n8n_ok"]} of {B["flujos_n8n_total"]} flows pass end to end on n8n {B["n8n_version"]} with Postgres (webhook, approval, send), and {B["scripts_ok"]} of {B["scripts_total"]} hardening and backup script checks pass in simulation.',
           "caso": "See the PP19 case", "runbook": "Full hardening runbook",
           "mensual": "After delivery, monthly care is optional, from US$150 a month, and covers patches, monthly restore tests and n8n updates tested in a lab.",
           "no_h": "Not included", "no": ["Hosting n8n for several clients on my server or reselling access (n8n's Sustainable Use License)", "Promising that the server can't be breached or that you comply with any law", "“Lifetime support”", "New migrations after delivery: they are quoted separately"],
           "calc": "Migration alone with a low Zapier or Make bill may not pay off. The calculator on the main page says when it doesn't:", "calc_l": "Email automation and savings calculator"},
    "es": {"path": "/es/migracion-n8n/", "h1": "Migración de Zapier y Make a n8n autoalojado, con servidor endurecido",
           "mas": "Migración a n8n + endurecimiento: qué incluye y cómo es el corte",
           "intro": "Paso sus Zaps o escenarios de Make a n8n en un servidor a su nombre, endurezco ese servidor y los dejo funcionar en paralelo una semana antes de que usted apague el plan anterior.",
           "precio": "US$900 a precio cerrado: 50 % (US$450) al empezar y 50 % a la aceptación. El servidor y el almacenamiento de copias están a su nombre y los paga usted directamente a cada proveedor.",
           "cta": "Pagar el depósito de US$450", "o": "o", "cal": "agende 15 minutos antes",
           "inc_h": "Qué incluye", "inc": ["Inventario de sus Zaps o escenarios de Make; hasta 12 flujos reconstruidos en n8n y probados", "Un VPS a su nombre, endurecido con la lista de abajo",
                                          "Copias cifradas fuera del servidor con prueba de restauración el día de la entrega", "Una semana en paralelo con Zapier o Make, con vuelta atrás",
                                          "30 días de corrección incluidos", "Todo flujo que envía algo a terceros pasa por una cola de aprobación humana"],
           "corte_h": "Cómo son el corte y la aceptación", "corte": [
               "Zapier o Make sigue activo 7 días mientras n8n funciona al lado. Si un flujo falla, se desactiva en n8n y se vuelve a activar el Zap.",
               "Cada flujo migrado pasa su prueba con datos de prueba, y cada flujo que envía algo a terceros demuestra que sin aprobación no envía.",
               "El script de auditoría de solo lectura muestra OK en todos los controles y se completa una restauración de la copia cifrada.",
               "Usted cancela su plan anterior solo después de aceptar."],
           "aporta_h": "Lo que aporta usted", "aporta": [
               "La cuenta del proveedor del servidor y el almacenamiento de copias, a su nombre y con su medio de pago.",
               "Un dominio o subdominio que apunte al servidor; ese cambio lo hace usted o su proveedor de DNS.",
               "La clave privada de las copias cifradas la guarda usted; el servidor solo recibe la pública.",
               "Una persona de contacto con autoridad para aprobar."],
           "prueba_h": "Probado antes de venderlo", "prueba": f'En el proyecto público PP19, {B["flujos_n8n_ok"]} de {B["flujos_n8n_total"]} flujos pasan de punta a punta en n8n {B["n8n_version"]} con Postgres (webhook, aprobación, envío), y {B["scripts_ok"]} de {B["scripts_total"]} comprobaciones de los scripts de endurecimiento y copias pasan en simulación.',
           "caso": "Ver el caso PP19", "runbook": "Runbook completo de endurecimiento",
           "mensual": "Después de la entrega, el mantenimiento mensual es opcional, desde US$150 al mes, y cubre parches, prueba de restauración mensual y actualizaciones de n8n probadas en laboratorio.",
           "no_h": "Lo que no incluye", "no": ["Alojar n8n de varios clientes en mi servidor ni revender el acceso (licencia Sustainable Use de n8n)", "Prometer que el servidor no se puede vulnerar ni que usted cumple alguna ley", "«Soporte de por vida»", "Migraciones nuevas después de la entrega: se presupuestan aparte"],
           "calc": "Solo la migración, con una factura baja de Zapier o Make, puede no compensar. La calculadora de la página principal lo dice cuando no conviene:", "calc_l": "Automatización de correo y calculadora de ahorro"},
}


def migracion(lang: str) -> str:
    t, m, es = T[lang], MIG[lang], lang == "es"
    otro = "en" if es else "es"
    lista = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)  # noqa: E731
    ld = {"@context": "https://schema.org", "@type": "Service", "name": m["h1"], "description": m["intro"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": {"@type": "Offer", "price": 900, "priceCurrency": "USD"}}
    return head(lang, m["h1"], m["intro"], m["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}{MIG["en"]["path"]}"><link rel="alternate" hreflang="es" href="{URL}{MIG["es"]["path"]}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{PATHS[lang]}">{E(m["calc_l"])}</a><a href="{MIG[otro]["path"]}" hreflang="{otro}" lang="{otro}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(m["h1"])}</h1><p>{E(m["intro"])}</p><p class="precio-linea">{E(m["precio"])}</p>
<p class="acciones"><a class="cta" href="{creem_url("n8n migration + hardening · 50% deposit")}" rel="noopener">{E(m["cta"])}</a> <span>{m["o"]} <a href="{CAL}">{m["cal"]}</a></span></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-inc"><h2 id="h-inc">{m["inc_h"]}</h2><ul>{lista(m["inc"])}</ul></section>
<section aria-labelledby="h-hard"><h2 id="h-hard">{t["hard_h"]}</h2><ul class="check">{lista(t["hard"])}</ul><p><a href="/docs/RUNBOOK-ENDURECIMIENTO-VPS.md">{m["runbook"]}</a></p></section>
<section aria-labelledby="h-corte"><h2 id="h-corte">{m["corte_h"]}</h2><ol>{lista(m["corte"])}</ol></section>
<section aria-labelledby="h-aporta"><h2 id="h-aporta">{m["aporta_h"]}</h2><ul>{lista(m["aporta"])}</ul></section>
<section aria-labelledby="h-prueba"><h2 id="h-prueba">{m["prueba_h"]}</h2><p>{E(m["prueba"])}</p><p><a href="{B["url"]}/{"es/" if es else ""}">{m["caso"]}</a></p></section>
<section id="comprar" aria-labelledby="h-precio"><h2 id="h-precio">{t["precios_h"]}</h2><p>{E(m["precio"])}</p><p>{E(m["mensual"])} <a href="/docs/RETAINER.md">{t["mensual_l"]}</a></p>
<p>{E(m["calc"])} <a href="{PATHS[lang]}#calculadora">{E(m["calc_l"])}</a></p><h3>{m["no_h"]}</h3><ul class="no">{lista(m["no"])}</ul></section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def head(lang, title, desc, path):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#141c30"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def campo(lang, t, clave, paso):
    s = SUPUESTOS[clave]
    etiqueta, pista = t["campos"][clave]
    en_o, es_o, cls = ORIGEN[s["origen"]]
    o = es_o if lang == "es" else en_o
    return (f'<div class="campo"><label for="f-{clave}">{E(etiqueta)} <span class="badge {cls}">{E(o)}</span></label>'
            f'<input id="f-{clave}" name="{clave}" type="number" min="0" step="{paso}" value="{s["valor"]}" inputmode="decimal" aria-describedby="h-{clave}" data-etiqueta="{E(etiqueta)}">'
            f'<p class="hint" id="h-{clave}">{E(pista)}</p></div>')


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    sub = "es/" if es else ""
    ruta = "".join(f'<li{" class=\"gate\"" if i == 2 else ""}><span class="n">{E(n)}</span><span class="l">{E(l)}</span><span class="src">{E(s)}</span></li>' for i, (n, l, s) in enumerate(t["ruta"]))
    fases = "".join(f"<li><h3>{E(h)}</h3><p>{E(p)}</p></li>" for h, p in t["fases"])
    grupos = ""
    for g in ("t", "p", "s"):
        grupos += f'<fieldset><legend>{E(t["grupos"][g])}</legend>' + "".join(campo(lang, t, k, paso) for k, paso, gg in CAMPOS if gg == g) + "</fieldset>"
    o = t["out"]
    salida = (f'<dl><div><dt>{o["horas"]}</dt><dd id="o-horas">—</dd></div><div><dt>{o["tiempo"]}</dt><dd id="o-tiempo">—</dd></div>'
              f'<div><dt>{o["plataforma"]}</dt><dd id="o-plataforma">—</dd></div><div class="neto"><dt>{o["neto"]}</dt><dd id="o-neto">—</dd></div>'
              f'<div><dt>{o["recuperacion"]}</dt><dd id="o-recuperacion">—</dd></div><div><dt id="o-periodo-l">—</dt><dd id="o-periodo">—</dd></div></dl>'
              f'<div id="veredicto" class="veredicto" role="status"><strong id="v-tag">—</strong><p id="v-txt"></p></div>')
    datos = {"defecto": DEFECTO, "umbrales": {"conviene": UMBRAL_CONVIENE, "dudoso": UMBRAL_DUDOSO}, "textos": t["txt"]}
    planes = "".join(f'<div class="plan"><h3>{E(n[lang])}</h3><p class="precio"><b>US${fmt(p)}</b></p><ul>{"".join(f"<li>{E(x)}</li>" for x in inc[lang])}</ul></div>' for p, n, inc in PAQUETES)
    mensual = " · ".join(f"{E(n[lang])} <b>US${p}</b>/{'mes' if es else 'month'}" for p, n in MENSUAL)
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    pp16_l = f'{A["url"]}/{sub}demo/'
    pp19_l = f'{B["url"]}/{sub}'
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": [{"@type": "Offer", "price": p, "priceCurrency": "USD", "name": n[lang]} for p, n, _ in PAQUETES]}
    return head(lang, t["title"], t["desc"], PATHS[lang]) + f"""<link rel="alternate" hreflang="en" href="{URL}{PATHS["en"]}"><link rel="alternate" hreflang="es" href="{URL}{PATHS["es"]}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#calculadora">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>
<h2 class="ruta-h">{E(t["ruta_h"])}</h2><ol class="ruta">{ruta}</ol></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-fases"><h2 id="h-fases">{t["fases_h"]}</h2><ol class="fases">{fases}</ol></section>
<section aria-labelledby="h-pruebas"><h2 id="h-pruebas">{t["pruebas_h"]}</h2><div class="pruebas">
<article class="prueba"><h3>{t["pp16_h"]}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in t["pp16"])}</ul><p><a href="{pp16_l}">{t["ver_demo"]}</a> · <a href="{A["repo"]}">{t["repo"]}</a></p></article>
<article class="prueba"><h3>{t["pp19_h"]}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in t["pp19"])}</ul><p><a href="{pp19_l}">{t["ver_caso"]}</a> · <a href="{B["repo"]}">{t["repo"]}</a></p></article>
</div><p class="honesto">{E(t["honesto"])}</p></section>
<section id="calculadora" aria-labelledby="h-calc"><h2 id="h-calc">{t["calc_h"]}</h2><p class="lead">{E(t["calc_p"])}</p>
<div class="calc"><form id="calc" class="form-calc">{grupos}<button class="cta sec" type="submit">{t["calc_btn"]}</button></form><div class="salida" aria-live="polite">{salida}</div></div>
<script type="application/json" id="datos-calc">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-precios"><h2 id="h-precios">{t["precios_h"]}</h2><div class="planes">{planes}</div>
<h3>{t["mensual_h"]}</h3><p>{mensual} · <a href="/docs/RETAINER.md">{t["mensual_l"]}</a></p><p class="lead">{E(t["precios_n"])}</p><p><a href="{MIG[lang]["path"]}">{E(MIG[lang]["mas"])}</a></p></section>
<section aria-labelledby="h-hard"><h2 id="h-hard">{t["hard_h"]}</h2><ul class="check">{"".join(f"<li>{E(x)}</li>" for x in t["hard"])}</ul><p><a href="/docs/RUNBOOK-ENDURECIMIENTO-VPS.md">{t["hard_l"]}</a></p></section>
<section aria-labelledby="h-cl"><h2 id="h-cl">{t["clausula_h"]}</h2><p class="clausula">{E(t["clausula"])}</p><h3>{t["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/ahorro.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/automatizacion-de-correo", "email-automation", "docs"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "ahorro.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for lang, rutas in (("en", ("", "email-automation")), ("es", ("es", "es/automatizacion-de-correo"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    for lang in ("en", "es"):
        destino = SITE / MIG[lang]["path"].strip("/") / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(migracion(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in (*PATHS.values(), MIG["en"]["path"], MIG["es"]["path"])) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
