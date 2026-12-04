---
title: "Automatización de correo con n8n autoalojado | Jeiperd"
description: "Triaje de correo en Gmail o Microsoft 365 con cola de aprobación, paso de Zapier o Make a n8n autoalojado y servidor endurecido. Agende 15 minutos."
url: "https://n19-automatizacion-correo-n8n.vercel.app/es/automatizacion-de-correo/"
lang: "es"
updated: "2026-12-04"
---

## Qué incluye el servicio

-

### 1 · Triaje de correo

Cada correo se clasifica (ventas, soporte, facturación, spam, urgente, o «incierto» para una persona), se extraen los datos clave y se redacta un borrador con citas a sus respuestas frecuentes.

-

### 2 · Cola de aprobación

Cada borrador espera Aprobar / Editar / Rechazar. Si se edita después de aprobar, vuelve a necesitar aprobación. Queda registro: quién, cuándo y el texto exacto.

-

### 3 · Zapier/Make → n8n

Inventario con tareas al mes, equivalencias nodo por nodo, flujos reconstruidos y probados, una semana en paralelo y plan de vuelta atrás.

-

### 4 · Servidor endurecido

Firewall, SSH solo con llave, usuario sin privilegios, actualizaciones automáticas de seguridad, fail2ban, HTTPS y copias cifradas fuera del servidor con prueba de restauración.

-

### 5 · Mantenimiento mensual

Parches, actualizaciones de n8n probadas antes en laboratorio, prueba de restauración mensual, alertas de error e informe corto. Sin «soporte de por vida»: n8n cambia varias veces al año.

## Las pruebas, también con los números flojos

### PP16 · Triaje de correo con aprobación humana

- 115 de 115 intentos de envío sin aprobación bloqueados; 0 enviados; también se bloquea enviar tras editar un borrador aprobado.
- Tiempo estimado de revisión de 150 correos demo: 375 → ~64 minutos (supuestos publicados).
- Prueba ciega, 30 correos nuevos · clasificador sin conexión: 7 correctos, 21 a una persona, 2 errores.
- Misma prueba ciega · Claude (claude-opus-5-5): 30 correctos, 0 a una persona, 0 errores.

[Probar la demo de triaje](https://pp16-triaje-correo.vercel.app/es/demo/) · [Código](https://github.com/lopezyjeremy321-gif/pp16-triaje-correo)

### PP19 · Zapier → n8n autoalojado

- 12/12 flujos pasan de punta a punta en n8n 3.4.1 real con Postgres (webhook → aprobación → envío).
- Lógica de cada paso ejecutada con datos de ejemplo: 13/13.
- Rechazar bloquea el envío; un error dispara una alerta.
- Scripts del servidor (sintaxis + simulación en Ubuntu, sin cambiar nada): 8/8.

[Ver el caso n8n](https://pp19-zapier-a-n8n.vercel.app/es/) · [Código](https://github.com/lopezyjeremy321-gif/pp19-zapier-a-n8n)

Lea esto antes de la calculadora: el clasificador sin conexión no llega al 90 % con correos nuevos; con Claude la prueba ciega dio 30/30, pero esos 30 correos los escribí yo y son más claros que los reales. Las empresas demo y sus volúmenes son ficticios. En su bandeja mido primero una línea base y la exactitud real, antes de activar nada.

## Calculadora de ahorro

Suma dos ahorros: horas de triaje de correo y la factura de la plataforma (Zapier/Make menos su propio servidor). Resta lo que cuesta el servicio. Todas las cifras se pueden cambiar; cada una está marcada como demo (ejemplo ficticio), medido en demo o supuesto. No se envía nada: el botón abre un correo con sus números.

Horas liberadas al mes—

Valor de ese tiempo / mes—

Ahorro de plataforma / mes—

Neto / mes tras el mantenimiento—

La implementación se recupera en—

——

**—**

## Precios

### Triaje de correo

**US$500**

- 1 buzón de Gmail o Microsoft 365, con permisos mínimos
- Categorías, extracción de datos y borradores con su tono y citas a sus respuestas frecuentes
- Cola de aprobación con aviso por Slack, Telegram o correo
- Exactitud medida con sus propios correos antes de activarlo

### Migración a n8n + endurecimiento

**US$900**

- Inventario de sus Zaps o escenarios de Make; hasta 12 flujos reconstruidos y probados
- VPS a su nombre, endurecido (lista completa abajo)
- Copias cifradas fuera del servidor con prueba de restauración
- Una semana en paralelo, con vuelta atrás

### Los dos

**US$1.500**

- El triaje corriendo en n8n en su propio servidor
- Hasta 2 buzones y 12 flujos
- Todo flujo que envía a terceros pasa por la cola de aprobación
- 30 días de corrección incluidos, como en todos los paquetes

### Mantenimiento mensual

Esencial **US$150**/mes · Estándar **US$250**/mes · Completo **US$400**/mes · [Qué incluye cada plan](https://n19-automatizacion-correo-n8n.vercel.app/docs/RETAINER.md)

Precios de apertura, a validar con los primeros clientes. El servidor, el almacenamiento de copias y la API de IA van a su nombre y se pagan directo a cada proveedor.

[Migración a n8n + endurecimiento: qué incluye y cómo es el corte](https://n19-automatizacion-correo-n8n.vercel.app/es/migracion-n8n/)

## Lista de endurecimiento del servidor

- Firewall: solo 22, 80 y 443; n8n nunca expuesto directo
- SSH solo con llave, sin entrada de root
- Usuario sin privilegios con sudo
- Actualizaciones automáticas de seguridad
- fail2ban en SSH
- HTTPS con HSTS (Caddy)
- n8n con versión fija y clave de cifrado guardada fuera del servidor
- Copias cifradas fuera del servidor (age) con prueba de restauración mensual
- Cola de aprobación humana en todo flujo que envía a terceros
- Alertas de error y script de auditoría de solo lectura

[Runbook completo](https://n19-automatizacion-correo-n8n.vercel.app/docs/RUNBOOK-ENDURECIMIENTO-VPS.md)

## La cláusula del contrato que no cambia

Ningún flujo implementado envía, publica ni comunica nada a terceros sin la aprobación expresa de una persona autorizada de su equipo. Si un borrador aprobado se edita, vuelve a necesitar aprobación. Yo nunca apruebo en su nombre. Las pruebas de aceptación incluyen intentar enviar sin aprobación: tiene que quedar bloqueado.

### Lo que no hago

- Respuestas automáticas que salen sin una persona
- Alojar n8n de varios clientes en mi servidor ni revender el acceso (licencia Sustainable Use de n8n)
- Guardar credenciales en repositorios, correos o chats
- Prometer exactitud antes de medirla con sus propios correos
- Prometer que el servidor es invulnerable ni que usted cumple alguna ley
- «Soporte de por vida»

## Plantillas y documentos

- [Plantilla de contrato (aprobación humana obligatoria para envíos)](https://n19-automatizacion-correo-n8n.vercel.app/docs/CONTRATO.md)
- [Runbook y lista de endurecimiento del VPS](https://n19-automatizacion-correo-n8n.vercel.app/docs/RUNBOOK-ENDURECIMIENTO-VPS.md)
- [Nota de tratamiento de datos](https://n19-automatizacion-correo-n8n.vercel.app/docs/NOTA-DE-DATOS.md)
- [Planes de mantenimiento mensual](https://n19-automatizacion-correo-n8n.vercel.app/docs/RETAINER.md)
- [Plantilla de propuesta](https://n19-automatizacion-correo-n8n.vercel.app/docs/PROPUESTA-PLANTILLA.md)

## Preguntas

### ¿Contesta solo?

No. Redacta borradores; una persona aprueba cada envío. Está en el código, en las pruebas y en el contrato.

### ¿Por qué no seguir en Zapier o Make?

Si su factura es baja, quédese: la calculadora se lo dice. n8n autoalojado conviene con facturas altas, más volumen o cuando quiere los datos en su propio servidor.

### ¿Qué modelo de IA usa el triaje?

Usted elige: Claude por la API oficial con su propia clave (30/30 en mi prueba ciega) o un clasificador local que no saca los correos de su servidor pero pasa más correos a una persona.

### ¿De quién es el servidor?

Suyo: el VPS, el almacenamiento de copias y las claves están a su nombre. Yo trabajo como contratista con una cuenta que usted puede revocar.

### ¿Cuánto cuesta el triaje de correo con aprobación humana para un buzón de Gmail o Microsoft 365?

US$500 por un buzón, con categorías, extracción de datos, borradores en su tono que citan sus preguntas frecuentes, cola de aprobación con aviso por Slack, Telegram o correo, y exactitud medida con sus propios correos antes de activarlo. Se paga con un anticipo de US$250 al empezar y el resto a la entrega.

### ¿Cuánto cuesta pasar mis automatizaciones de Zapier o Make a n8n autoalojado?

US$900 cubren el inventario de sus Zaps o escenarios de Make, hasta 12 flujos reconstruidos y probados, un VPS endurecido a su nombre, copias cifradas fuera del servidor con prueba de restauración y una semana en paralelo con plan de vuelta atrás. Triaje y migración juntos cuestan US$1.500.

### ¿Cuánto cuesta el mantenimiento mensual de n8n y la automatización de correo?

Esencial cuesta US$150/mes, Estándar US$250/mes y Completo US$400/mes. El servidor, el almacenamiento de copias y la API de IA van a su nombre y se pagan directo a cada proveedor; son precios de apertura.

### ¿Qué exactitud tendrá la clasificación de correos con IA en mi propia bandeja?

No prometo una cifra antes de medirla: en su bandeja mido primero una línea base y la exactitud real, antes de activar nada. En mi prueba ciega con 30 correos demo, Claude acertó 30, y el clasificador sin conexión acertó 7 y pasó 21 a una persona.

### ¿Qué pasa si alguien edita un borrador de correo después de aprobarlo?

Necesita aprobarse otra vez. Ningún flujo envía nada a terceros sin la aprobación explícita de una persona autorizada de su equipo, y las pruebas de aceptación incluyen intentar enviar sin aprobación, que debe quedar bloqueado.

### ¿Las correcciones están incluidas cuando la automatización de correo ya funciona?

Sí, todos los paquetes incluyen 30 días de corrección. Después, el mantenimiento mensual cubre parches, actualizaciones de n8n probadas antes en un laboratorio, una prueba de restauración al mes, alertas de error y un informe breve; no hay soporte de por vida.

### ¿Cuánto tarda en estar funcionando el triaje de correo desde que firmo?

El plazo exacto va en la propuesta escrita y se cuenta en días hábiles desde que usted entrega los accesos. Antes de activar nada se mide una línea base y la exactitud con sus correos, así que ese paso forma parte del plazo.

### ¿Qué permisos necesita el triaje sobre mi cuenta de Gmail?

Permisos mínimos: lectura y borradores. El permiso de envío solo lo usa la puerta de salida, y solo después de que una persona de su equipo aprueba el mensaje.

### ¿Funciona la automatización de correo con Outlook de Microsoft 365 en vez de Gmail?

Sí, el triaje se instala en un buzón de Gmail o de Microsoft 365, con los mismos permisos mínimos de lectura y borradores en ambos casos.

### ¿Qué tengo que entregar para que empiece la instalación?

Acceso de permisos mínimos al correo, la cuenta del servidor y del almacenamiento de copias a su nombre, su base de conocimiento (respuestas frecuentes, precios, políticas), una semana de correos de ejemplo y una persona con autoridad para aprobar.

### ¿En qué categorías clasifica la IA mis correos entrantes?

Ventas, soporte, facturación, spam y urgente. Lo que no encaja con claridad se marca como «incierto» y pasa a una persona en lugar de recibir un borrador.

### ¿Cómo me entero de que hay borradores de respuesta esperando mi aprobación?

La cola de aprobación avisa por Slack, Telegram o correo, según prefiera. Desde ahí cada borrador se aprueba, se edita o se rechaza.

### ¿Queda registrado quién aprobó cada respuesta que salió?

Sí. El sistema guarda quién aprobó, cuándo y el texto exacto aprobado. Por defecto ese registro se conserva 12 meses en la base de datos de n8n de su servidor, o el tiempo que usted pida.

### ¿Qué pasa cuando rechazo un borrador en la cola de aprobación?

No sale nada. Rechazar bloquea el envío, y eso se comprueba en las pruebas de aceptación junto con el intento de enviar sin aprobar.

### ¿Los avisos internos a mi equipo en Slack también necesitan aprobación?

No necesariamente. Las alertas internas, por ejemplo a Slack o Telegram, pueden salir sin aprobación si usted las enumera por escrito en la propuesta; lo que va a terceros siempre pasa por la cola.

### ¿Puedo pedir que un flujo concreto envíe sin pasar por la aprobación humana?

Solo con una petición escrita que nombre ese flujo, y puedo negarme. Si usted la desactiva por su cuenta, asume las consecuencias de esos envíos según el contrato.

### Si elijo Claude para el triaje, ¿el texto de mis correos sale de mi servidor?

Sí: el texto del correo se envía a Anthropic para clasificarlo y redactar el borrador, con su propia cuenta y clave y según sus condiciones de datos. Si no lo quiere, el clasificador local no saca los correos, pero pasa más a una persona.

### ¿Qué tamaño de VPS necesito para correr n8n autoalojado y cuánto cuesta?

Un VPS de 2 vCPU y 4 GB suele bastar para menos de 50.000 ejecuciones al mes y suele costar entre 6 y 12 US$ al mes; se mide con su volumen real antes de decidir.

### Tengo más de 12 Zaps en Zapier, ¿entran en el paquete de migración a n8n?

El paquete publicado cubre hasta 12 flujos reconstruidos y probados. Un alcance mayor tendría que acordarse en la propuesta escrita antes de empezar.

### ¿Puedo cancelar mi plan de Zapier o Make el mismo día de la migración?

Mejor no. Zapier o Make y n8n conviven 7 días en paralelo, y usted cancela su plan anterior solo después de aceptar que los flujos nuevos funcionan.

### ¿Qué pasa si un flujo migrado a n8n falla durante la semana en paralelo?

Se usa el plan de vuelta atrás: el flujo original sigue activo en Zapier o Make mientras se corrige el de n8n, porque nada se apaga antes de la aceptación.

### ¿Cómo se comprueba que cada flujo reconstruido en n8n hace lo mismo que el original?

Cada flujo migrado pasa su prueba con datos de prueba, a partir de un inventario con equivalencias nodo por nodo. Si el flujo envía algo a terceros, además tiene que demostrar que sin aprobación no envía.

### ¿Por qué no alojas n8n de varios clientes en tu propio servidor?

Por la licencia Sustainable Use de n8n: se usa como instancia propia de cada cliente para sus fines internos, así que no alojo ni revendo acceso a n8n.

### ¿Por qué n8n no queda abierto directamente a internet en mi servidor?

Porque n8n escucha solo en la red interna de Docker y delante va Caddy con HTTPS y HSTS. El firewall solo deja abiertos los puertos 22, 80 y 443.

### ¿Qué pasa si pierdo la clave de cifrado de n8n?

Sin la clave de cifrado de n8n, las credenciales guardadas en una copia no se pueden descifrar. Por eso se genera una por cliente y se guarda también fuera del servidor.

### ¿Quién guarda la clave para restaurar las copias de seguridad cifradas?

Usted. Las copias se cifran con age y el servidor solo tiene la clave pública; la privada la guarda el cliente, por ejemplo en su gestor de contraseñas o en papel en una caja fuerte.

### ¿Cada cuánto se hace la copia de seguridad de n8n y cuánto tiempo se guarda?

Cada día se vuelca Postgres con los datos de n8n, se cifra y se sube a un almacenamiento externo a su nombre, con una retención de 30 días.

### ¿Cómo sé que la copia de seguridad de mi servidor de verdad se puede restaurar?

Porque se prueba: el día de la entrega y luego cada mes se descarga la última copia, se descifra, se restaura en un Postgres desechable y se cuentan los flujos. Una copia que nunca se restauró no cuenta como copia.

### ¿n8n se actualiza solo a la versión más nueva?

No. n8n va con versión fija y se actualiza a propósito: se leen las notas de versión, se prueban los flujos en un laboratorio, se hace copia antes y se repiten las pruebas, nunca en viernes.

### ¿Qué diferencia hay entre el mantenimiento Esencial y el Estándar?

Estándar actualiza n8n cuando hace falta en vez de cada trimestre, trae informe completo, revisa la exactitud del triaje con una muestra nueva, incluye 3 horas de cambios en vez de 1 y responde incidencias en 1 día hábil en vez de 2.

### ¿Qué añade el plan Completo de mantenimiento frente al Estándar?

Sube las horas de cambios de 3 a 6 al mes y cubre 2 buzones con triaje en vez de 1. El resto, como la prueba de restauración mensual y la respuesta en 1 día hábil, es igual.

### ¿Qué trae el informe mensual del mantenimiento de la automatización?

Correos procesados, porcentaje de borradores aprobados sin cambios, tiempo estimado y errores. En el plan Esencial es un informe corto y en Estándar y Completo es completo.

### ¿Cómo se revisa cada mes que mi servidor sigue bien configurado?

Con un script de auditoría de solo lectura que comprueba SSH sin root ni contraseñas, firewall con solo 22, 80 y 443, fail2ban, actualizaciones automáticas, n8n no expuesto y una copia de las últimas 26 horas.

### ¿Cómo cancelo el plan mensual de mantenimiento de n8n?

Con 30 días de aviso. Los meses ya empezados no se reembolsan, y los servidores, cuentas y claves siguen siendo suyos.

### ¿Me devuelven el anticipo si cancelo antes de que empiece el trabajo?

Sí, se devuelve lo pagado menos las comisiones del procesador de pago. Una vez empezado, se cobra el trabajo hecho hasta ese día.

### ¿Cómo se paga el servicio y emiten factura?

El pago se hace con Creem, que actúa como comerciante registrado y se ocupa de impuestos y facturas. Lo marcado como 50% deposit se paga en dos partes: al empezar y a la entrega.

### ¿Qué se mide en la línea base antes de activar el triaje de correo?

Con correos reales de una semana se mide cuántos correos llegan y cuánto tiempo cuesta hoy atenderlos. Sirve para comparar después con datos suyos y no con supuestos.

### ¿Qué pasa si la exactitud medida con mis correos no me convence?

El triaje no se activa. Le informo la exactitud en una muestra que el sistema no vio antes, con el desglose correcto, pasó a una persona y error, y solo se enciende si usted acepta esa cifra.

### ¿Las cifras de la calculadora de ahorro forman parte de lo que contrato?

No. Son estimaciones con supuestos que usted puede cambiar, marcadas como demo, medido en demo o supuesto. Lo pactado se mide con sus correos en la línea base.

### ¿Qué dice la calculadora si solo quiero migrar y mi factura de Zapier ronda los 40 dólares?

Que no conviene: solo la migración, con una factura de 40 US$ y mantenimiento de 150 US$, sale en contra, y la calculadora lo muestra así.

### ¿Cuánto tiempo de revisión ahorra el triaje frente a contestar cada correo a mano?

En la demo con 150 correos ficticios, la revisión estimada bajó de 375 a unos 64 minutos con supuestos publicados. Es una estimación, no una medición en un cliente; en su bandeja se mide aparte.

### ¿Los borradores que redacta la IA usan mis precios y mis políticas?

Sí, se redactan con su tono y citan su base de conocimiento: respuestas frecuentes, precios y políticas. El contenido final lo decide y aprueba usted.

### ¿Guardas una copia de mis correos en tu computadora?

No, los correos se quedan en su Gmail o Microsoft 365. La única excepción es una muestra anonimizada, sin nombres, teléfonos ni direcciones, para medir la exactitud, que se borra tras la aceptación y lo confirmo por escrito.

### ¿Dónde quedan guardadas las contraseñas y credenciales de mis servicios?

En el gestor de credenciales de n8n, cifradas con su clave, o en su gestor de contraseñas. Nunca en repositorios, correos ni chats.

### ¿Qué pasa con mis accesos y datos cuando termina el contrato?

Revoco mis accesos, entrego la documentación de cada flujo y dónde están las copias, la clave privada de restauración queda solo en sus manos, y confirmo por escrito el borrado de cualquier dato en mi poder.

### ¿Qué haces si detectas un acceso indebido a mi servidor de n8n?

Le aviso en menos de 24 horas con lo que se sepa en ese momento.

### ¿El endurecimiento del VPS hace que mi servidor no se pueda hackear?

No. El endurecimiento reduce riesgos conocidos, pero no hace invulnerable un servidor ni sustituye una auditoría de seguridad formal.

### ¿Este servicio me ayuda con las normas de protección de datos de mi empresa?

Le entrego una nota de tratamiento de datos que dice qué se guarda, dónde, cuánto tiempo y quién accede, pero el servicio no asegura el cumplimiento de ninguna norma. Esto no es asesoría legal; decida con su asesor.

### ¿De quién son los flujos de n8n que construyes para mi empresa?

Suyos al pagar. Mis herramientas genéricas, como scripts y plantillas, siguen siendo mías y se publican con licencia MIT.

### ¿Puedo ver una demo del triaje de correo antes de contratar?

Sí: la demo pública PP16 muestra el triaje con aprobación humana y la PP19 el paso de Zapier a n8n. Usan empresas y correos ficticios, no clientes reales.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [Email triage setup · 50% deposit · US$250](https://www.creem.io/payment/prod_3pMacOFu6Uss7vjpxfHbp4)
- [n8n migration + hardening · 50% deposit · US$450](https://www.creem.io/payment/prod_29ESH2kPaEqgwtC03yRJjt)
- [Email triage + n8n migration · 50% deposit · US$750](https://www.creem.io/payment/prod_3OcaCwbHO8GPVUobmFH8Su)
- [Automation maintenance · Essential · US$150/mes](https://www.creem.io/payment/prod_77VvyAT888WZAEWfHRKd3u)
- [Automation maintenance · Standard · US$250/mes](https://www.creem.io/payment/prod_4hAcGxDVDYhZ7DJOfRatVs)
- [Automation maintenance · Complete · US$400/mes](https://www.creem.io/payment/prod_3EjfNhR08A8kGhk2xgNT5N)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
