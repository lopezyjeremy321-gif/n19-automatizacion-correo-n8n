---
title: "Migración de Zapier y Make a n8n | Jeiperd"
description: "Hasta 12 Zaps o escenarios de Make en n8n autoalojado, servidor endurecido a su nombre y una semana en paralelo. US$900. Agende 15 minutos."
url: "https://n19-automatizacion-correo-n8n.vercel.app/es/migracion-n8n/"
lang: "es"
updated: "2026-12-04"
---

## Qué incluye

- Inventario de sus Zaps o escenarios de Make; hasta 12 flujos reconstruidos en n8n y probados
- Un VPS a su nombre, endurecido con la lista de abajo
- Copias cifradas fuera del servidor con prueba de restauración el día de la entrega
- Una semana en paralelo con Zapier o Make, con vuelta atrás
- 30 días de corrección incluidos
- Todo flujo que envía algo a terceros pasa por una cola de aprobación humana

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

[Runbook completo de endurecimiento](https://n19-automatizacion-correo-n8n.vercel.app/docs/RUNBOOK-ENDURECIMIENTO-VPS.md)

## Cómo son el corte y la aceptación

- Zapier o Make sigue activo 7 días mientras n8n funciona al lado. Si un flujo falla, se desactiva en n8n y se vuelve a activar el Zap.
- Cada flujo migrado pasa su prueba con datos de prueba, y cada flujo que envía algo a terceros demuestra que sin aprobación no envía.
- El script de auditoría de solo lectura muestra OK en todos los controles y se completa una restauración de la copia cifrada.
- Usted cancela su plan anterior solo después de aceptar.

## Lo que aporta usted

- La cuenta del proveedor del servidor y el almacenamiento de copias, a su nombre y con su medio de pago.
- Un dominio o subdominio que apunte al servidor; ese cambio lo hace usted o su proveedor de DNS.
- La clave privada de las copias cifradas la guarda usted; el servidor solo recibe la pública.
- Una persona de contacto con autoridad para aprobar.

## Probado antes de venderlo

En el proyecto público PP19, 12 de 12 flujos pasan de punta a punta en n8n 3.4.1 con Postgres (webhook, aprobación, envío), y 8 de 8 comprobaciones de los scripts de endurecimiento y copias pasan en simulación.

[Ver el caso PP19](https://pp19-zapier-a-n8n.vercel.app/es/)

## Precios

US$900 a precio cerrado: 50 % (US$450) al empezar y 50 % a la aceptación. El servidor y el almacenamiento de copias están a su nombre y los paga usted directamente a cada proveedor.

Después de la entrega, el mantenimiento mensual es opcional, desde US$150 al mes, y cubre parches, prueba de restauración mensual y actualizaciones de n8n probadas en laboratorio. [Qué incluye cada plan](https://n19-automatizacion-correo-n8n.vercel.app/docs/RETAINER.md)

Solo la migración, con una factura baja de Zapier o Make, puede no compensar. La calculadora de la página principal lo dice cuando no conviene: [Automatización de correo y calculadora de ahorro](https://n19-automatizacion-correo-n8n.vercel.app/es/automatizacion-de-correo/#calculadora)

### Lo que no incluye

- Alojar n8n de varios clientes en mi servidor ni revender el acceso (licencia Sustainable Use de n8n)
- Prometer que el servidor no se puede vulnerar ni que usted cumple alguna ley
- «Soporte de por vida»
- Migraciones nuevas después de la entrega: se presupuestan aparte

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Preguntas frecuentes

### ¿Qué incluye el paquete de migración a n8n + endurecimiento?

Un inventario de sus Zaps o escenarios de Make, hasta 12 flujos reconstruidos en n8n y probados, un VPS a su nombre endurecido, copias cifradas fuera del servidor con prueba de restauración y una semana en paralelo con vuelta atrás.

### ¿Por qué el pago de la migración a n8n es de US$450 si el paquete cuesta US$900?

El enlace de US$450 es el depósito del 50 % para empezar. El otro 50 % se paga a la aceptación, cuando pasan los flujos, la auditoría del servidor y la prueba de restauración.

### ¿Los US$900 incluyen el servidor y el almacenamiento de copias?

No. El VPS y el almacenamiento de copias están a su nombre y los paga usted directamente a cada proveedor. El precio cubre el trabajo de migración y endurecimiento.

### ¿Para qué versión de Ubuntu está pensado el runbook de endurecimiento?

Para un VPS con Ubuntu 22.04 o 24.04, contratado a nombre del cliente.

### ¿Cómo se asegura de que no me quede fuera del servidor al endurecer SSH?

La consola web del proveedor queda abierta durante el trabajo, y antes de cerrar la sesión se abre otra para comprobar que el nuevo usuario entra con su llave.

### ¿Qué cambia en SSH cuando se endurece el servidor?

Root ya no puede entrar por SSH, las contraseñas se desactivan para que solo funcionen las llaves, los intentos se limitan a 3 y se crea un usuario sin privilegios con sudo.

### ¿Qué puertos quedan abiertos en un servidor n8n endurecido?

Solo 22, 80 y 443. El puerto propio de n8n no se publica; escucha solo en la red interna de Docker detrás del proxy HTTPS.

### ¿Se puede limitar SSH a las IP de mi oficina?

Sí, como opción, si las IP de su equipo son fijas.

### ¿Qué hace fail2ban en un servidor n8n?

Bloquea las IP que fallan el acceso SSH una y otra vez. El runbook deja la jaula sshd en 5 intentos y un bloqueo de una hora.

### ¿Las actualizaciones de seguridad se instalan solas en el servidor?

Sí, los parches de seguridad se instalan solos con unattended-upgrades, y los reinicios se hacen en una ventana acordada con usted.

### ¿Por qué n8n va con una versión fija y no con latest?

Para que una actualización nunca llegue por sorpresa y rompa un flujo. n8n se actualiza a propósito: leer las notas de versión, probar en un laboratorio, hacer copia, actualizar y volver a probar.

### ¿Por qué n8n nunca se actualiza en viernes?

Porque si algo se rompe, nadie quiere descubrirlo el fin de semana. El runbook lo descarta.

### ¿Cómo se configura HTTPS delante de n8n autoalojado?

Caddy va delante de n8n con HTTPS automático y cabeceras de seguridad como HSTS, nosniff y Referrer-Policy, y el HTTP sin cifrar redirige a HTTPS.

### ¿Qué ajustes de n8n se cambian por seguridad?

Cookies seguras activadas, acceso a las variables de entorno desde los nodos bloqueado, diagnósticos desactivados y el historial de ejecuciones con caducidad de 14 días.

### ¿Por qué n8n usa Postgres en lugar de la base de datos por defecto?

La configuración de PP19 ejecuta n8n con Postgres solo en la red interna, con una contraseña larga guardada en un archivo .env protegido y fuera de cualquier repositorio.

### ¿De quién es la cuenta de propietario de n8n después de la migración?

Suya. La cuenta de propietario está a su nombre con una contraseña larga y 2FA. Yo tengo mi propia cuenta, que usted puede revocar.

### ¿Dónde se guardan en n8n mis credenciales de Gmail, Microsoft 365 o el CRM?

Solo en el gestor de credenciales de n8n, con los permisos mínimos que necesita cada servicio. Nunca en repositorios, correos ni chats.

### ¿Cómo se cifran las copias de n8n?

Una tarea diaria vuelca Postgres y los datos de n8n, los cifra con age usando una clave pública y los sube con rclone a un almacenamiento externo. Las copias se guardan 30 días.

### ¿Dónde se deberían guardar las copias fuera del servidor?

En un almacenamiento a su nombre, por ejemplo un bucket compatible con S3 o Backblaze B2, con una credencial limitada a ese bucket.

### ¿Cómo funciona la prueba de restauración del día de la entrega?

Se descarga la última copia, se descifra con su clave privada, se restaura en un Postgres desechable y se cuentan los flujos. La fecha y el resultado van en el informe de entrega.

### ¿Por qué la clave privada de age la guardo yo y no el servidor?

Si el servidor se ve comprometido, quien encuentre las copias no puede leerlas. Solo usted puede descifrarlas, así que guarde la clave en un gestor de contraseñas o en papel en una caja fuerte.

### ¿Qué revisa en el servidor el script de auditoría de solo lectura?

SSH sin root, SSH sin contraseñas, firewall activo, solo los puertos 22, 80 y 443, fail2ban, actualizaciones automáticas, n8n no expuesto directo y una copia de las últimas 26 horas.

### ¿Qué trae el informe de entrega de la migración a n8n?

La salida del script de auditoría, la fecha de la prueba de restauración, la lista de flujos y quién aprueba cada uno, y dónde está cada secreto, sin el secreto.

### ¿Cómo funciona la cola de aprobación humana en los flujos de n8n?

Todo flujo que envía algo fuera de su organización pasa por un nodo Wait; una persona aprueba o rechaza desde un aviso en Slack, Telegram o correo interno.

### ¿Cómo prueba que un flujo no envía sin aprobación?

Tres comprobaciones: lanzar el flujo sin aprobar y no sale nada, rechazar y no sale nada, aprobar y sale una vez.

### ¿Los avisos internos pueden saltarse la cola de aprobación?

Sí, si los enumera por escrito en la propuesta, por ejemplo una alerta a su propio equipo en Slack o Telegram. Lo que va a terceros siempre necesita aprobación.

### ¿Cómo sabré si un flujo de n8n falla después de la migración?

Se configura un flujo de alerta de errores (Error Trigger hacia un aviso interno) y se prueba provocando un fallo a propósito.

### ¿Qué tengo que darle antes de empezar la migración a n8n?

Un contrato firmado, un VPS y almacenamiento de copias a su nombre, un dominio o subdominio que apunte al servidor y una persona de contacto con autoridad para aprobar.

### ¿Quién cambia el DNS para que mi subdominio apunte al servidor n8n?

Usted o su proveedor de DNS. Yo no cambio su DNS.

### ¿Qué llave SSH se usa para mi servidor?

Una llave ed25519 nueva creada solo para su proyecto. La privada nunca sale del equipo de trabajo.

### ¿Mis Zaps siguen funcionando durante la migración?

Sí. Zapier o Make sigue activo durante los 7 días en paralelo, y solo lo cancela después de aceptar la nueva configuración.

### ¿Se incluyen correcciones después de entregar la migración?

Sí, se incluyen 30 días de corrección, como en todos los paquetes.

### ¿Qué pasa después de los 30 días de corrección?

Puede llevar el servidor usted mismo con el runbook, o contratar un mantenimiento mensual opcional desde US$150 al mes con parches, prueba de restauración mensual y actualizaciones de n8n probadas.

### ¿Puedo contratar la migración a n8n sin el triaje de correo?

Sí. La migración + endurecimiento se vende sola por US$900; el triaje solo cuesta US$500 y los dos juntos US$1.500.

### ¿Compensa la migración a n8n si mi factura de Zapier es pequeña?

A menudo no, por sí sola. La calculadora de la página principal separa el ahorro de plataforma del tiempo de triaje y dice cuándo la migración sola no paga un mantenimiento.

### ¿Qué es la licencia Sustainable Use de n8n y en qué me afecta?

Es la licencia de n8n para autoalojarlo. Por ella no alojo n8n de varios clientes en mi servidor ni revendo el acceso; cada cliente ejecuta n8n en su propio servidor.

### ¿Se ha probado el endurecimiento?

En el proyecto público PP19, 8 de 8 comprobaciones de los scripts de endurecimiento y copias pasan en simulación, y 12 de 12 flujos pasan de punta a punta en n8n 3.4.1 con Postgres.

### ¿Un VPS endurecido sustituye una auditoría de seguridad?

No. El endurecimiento reduce riesgos conocidos; no es una auditoría de seguridad formal ni asegura el cumplimiento de ninguna norma.

### ¿Puede migrar escenarios de Make además de Zaps de Zapier?

Sí. El inventario cubre sus Zaps o escenarios de Make, y cada uno se reconstruye en n8n y se prueba.

### ¿Un flujo migrado a n8n es una copia del Zap o una reconstrucción?

Una reconstrucción: cada flujo se crea de nuevo con nodos de n8n y tiene que pasar su prueba con datos de prueba antes de la aceptación.

### ¿Por qué usar Docker para n8n autoalojado?

Mantiene separados n8n, Postgres y el proxy, permite fijar la versión con facilidad y deja la base de datos en una red interna sin puerto público.

### ¿Qué pasa con la clave de cifrado de n8n durante la migración?

Se genera una clave para usted y se guarda también fuera del servidor, porque sin ella no se pueden descifrar las credenciales de una copia.

### ¿Mis desarrolladores pueden seguir trabajando en los flujos de n8n después de la entrega?

Sí. El servidor y n8n son suyos; su equipo puede usar sus propias cuentas. Mantenga la cola de aprobación en todo flujo que envía a terceros.

### ¿Cuánto tiempo se guarda el historial de ejecuciones de n8n en mi servidor?

14 días, para que la base de datos no crezca sin límite y no se acumulen datos antiguos con información personal.

### ¿Se puede endurecer un servidor donde ya tengo n8n?

El runbook está escrito para un VPS a su nombre preparado para este proyecto. Si ya tiene uno, dígalo antes de contratar para ver si encaja.

### ¿Cómo pago el depósito de la migración a n8n?

Con el enlace de Creem de la página. Creem es el comercio registrado y se ocupa de impuestos y facturas.

### ¿Necesita mi contraseña de Zapier o Make para el inventario?

El acceso se comparte de forma segura según el contrato, nunca por correo ni chat, y las credenciales nunca se guardan en repositorios ni mensajes.

### ¿Para quién es el servicio de migración a n8n?

Para empresas pequeñas que pagan Zapier o Make por formularios, avisos y actualizaciones del CRM y quieren esas automatizaciones en su propio servidor, con aprobación humana antes de enviar nada.

### ¿Cuánto tarda la migración a n8n?

Depende de cuántos flujos tenga, hasta 12. Después de la construcción hay una semana en paralelo antes de la aceptación, así que cuente esa semana además del tiempo de construcción.

### ¿Cuál es el plan de vuelta atrás si n8n no funciona?

Durante la semana en paralelo, cualquier flujo que falle se desactiva en n8n y su Zap se vuelve a activar. Su plan anterior sigue activo hasta que usted acepta.
