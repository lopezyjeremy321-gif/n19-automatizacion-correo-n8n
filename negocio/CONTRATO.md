# Contrato de servicios · Automatización de correo y n8n autoalojado (PLANTILLA)

> Plantilla de trabajo, no asesoría legal. Jeremy debe revisarla con un abogado antes del primer cliente. Los campos `{{...}}` se completan por cliente. Versión en inglés: se traduce por cliente si hace falta; manda la versión firmada.

**Entre:** Jeremy López, Jeiperd Solutions, Santo Domingo Este, República Dominicana (el «Proveedor»), y {{razon_social}}, {{direccion}} (el «Cliente»).
**Fecha:** {{fecha}} · **Propuesta aceptada:** {{id_propuesta}}

## 1. Objeto
El Proveedor implementa para el Cliente, según el paquete elegido en la propuesta:
- **Triaje de correo:** clasificación de los correos entrantes, extracción de datos clave y redacción de borradores de respuesta con la base de conocimiento del Cliente, en una **cola de aprobación**.
- **Migración a n8n autoalojado:** inventario de los flujos actuales en Zapier o Make y su reconstrucción en n8n, en un servidor (VPS) **contratado a nombre del Cliente**.
- **Endurecimiento del servidor:** los controles del Anexo B (`RUNBOOK-ENDURECIMIENTO-VPS.md`).
- **Mantenimiento mensual (retainer)**, si se contrata: el alcance del Anexo C (`RETAINER.md`).

## 2. Aprobación humana obligatoria para envíos (cláusula esencial)
2.1. **Ningún flujo implementado envía, publica ni comunica nada a terceros** (clientes, proveedores, autoridades, redes sociales o cualquier persona fuera de la organización del Cliente) **sin que una persona autorizada del Cliente lo apruebe** de forma expresa, mensaje por mensaje o lote por lote, en la cola de aprobación.
2.2. Si un borrador aprobado se **edita después** de aprobarlo, vuelve a necesitar aprobación. El sistema guarda quién aprobó, cuándo y el texto exacto aprobado.
2.3. Los avisos **internos** (por ejemplo, una alerta al equipo del Cliente en Slack o Telegram) pueden salir sin aprobación si el Cliente los enumera por escrito en la propuesta.
2.4. El Cliente designa a las personas aprobadoras: {{aprobadores}}. El Proveedor **no aprueba envíos en nombre del Cliente** en ningún caso.
2.5. Desactivar la aprobación requiere una petición escrita del Cliente que nombre el flujo concreto; el Proveedor puede negarse. Si el Cliente la desactiva por su cuenta, asume las consecuencias de esos envíos.
2.6. Las pruebas de aceptación (cláusula 5) incluyen intentar enviar sin aprobación: el intento debe quedar bloqueado.

## 3. Lo que el Cliente aporta
- Acceso de **permisos mínimos** al correo (Gmail: lectura y borradores; Microsoft 365: lectura y borradores; el permiso de envío solo lo usa la puerta de salida tras la aprobación).
- La cuenta del proveedor del servidor y del almacenamiento externo de copias, **a su nombre** y con su medio de pago.
- La base de conocimiento (respuestas frecuentes, precios, políticas) y una semana de correos de ejemplo para medir.
- Una persona de contacto con autoridad para aprobar.

## 4. Entregables y plazos
{{lista_de_entregables_de_la_propuesta}} · Plazo estimado: {{dias}} días hábiles desde que el Cliente entrega los accesos.

## 5. Aceptación
5.1. **Línea base:** antes de activar el triaje se miden, con correos reales de una semana, el número de correos y el tiempo que hoy cuesta atenderlos. Las cifras de la calculadora pública son estimaciones con supuestos y no forman parte de lo pactado.
5.2. **Triaje:** el Proveedor informa la exactitud medida en una muestra de correos del Cliente que el sistema no vio antes, con el desglose «correcto / pasó a una persona / error». El triaje se activa solo si el Cliente acepta esa cifra.
5.3. **Flujos de n8n:** cada flujo migrado pasa su prueba con datos de prueba; cada flujo que envía algo a terceros demuestra que sin aprobación no envía.
5.4. **Servidor:** el informe de `audit.sh` muestra OK en todos los controles y se completa una **prueba de restauración** de la copia cifrada.
5.5. **Corte paralelo:** Zapier/Make y n8n conviven 7 días; el Cliente cancela su plan anterior solo después de aceptar.

## 6. Precio y pagos
Implementación: US$ {{precio}} (50 % al firmar, 50 % a la aceptación). Mantenimiento: US$ {{mensualidad}} al mes, por adelantado, cancelable con 30 días de aviso. El servidor, el almacenamiento de copias, el plan de correo y cualquier API (por ejemplo, del modelo de IA) los paga el Cliente directamente a cada proveedor. Pagos vía Creem.

## 7. Corrección incluida y lo que no incluye
- **30 días** de corrección de fallos desde la aceptación, sin costo.
- **No hay «soporte de por vida»**: n8n, las API de Gmail/Microsoft y los modelos de IA cambian varias veces al año; mantenerse al día es el objeto del retainer.
- No incluye: flujos nuevos fuera de la propuesta, atención del correo del Cliente, ni contenido de las respuestas (lo decide y aprueba el Cliente).

## 8. Datos y confidencialidad
Se aplica la `NOTA-DE-DATOS.md` (Anexo A). En resumen: los datos quedan en las cuentas y el servidor del Cliente; el Proveedor no copia correos a sus equipos salvo una muestra anonimizada acordada para medir, que borra al terminar y lo confirma por escrito. Credenciales: en el gestor de credenciales de n8n del Cliente o en su gestor de contraseñas, nunca en repositorios, correos ni chats.

## 9. Propiedad y licencias
Los flujos y configuraciones hechos para el Cliente son del Cliente al pagar. n8n se usa bajo su **Sustainable Use License**: una instancia propia del Cliente para sus fines internos; el Proveedor no aloja ni revende acceso a n8n. Las herramientas genéricas del Proveedor (scripts, plantillas) siguen siendo suyas con licencia MIT.

## 10. Responsabilidad
10.1. El Proveedor responde por la implementación con diligencia profesional. **Su responsabilidad total se limita a lo pagado por el Cliente en los 3 meses anteriores al hecho.**
10.2. El Proveedor no responde por el contenido de mensajes aprobados por el Cliente, por caídas o cambios de servicios de terceros (Google, Microsoft, n8n, el proveedor del servidor), ni por incidentes causados por cambios hechos por el Cliente o terceros.
10.3. El endurecimiento reduce riesgos conocidos; **no hace invulnerable el servidor** ni sustituye una auditoría de seguridad formal. Este servicio no asegura el cumplimiento de ninguna ley o norma; el Cliente decide con su asesor.

## 11. Fin del contrato
Al terminar, el Proveedor entrega: accesos devueltos o revocados, documentación de cada flujo, ubicación de las copias y la clave privada de restauración **solo** al Cliente, y confirmación escrita del borrado de cualquier dato en su poder.

## 12. Ley y disputas
{{ley_aplicable}}. Primero, conversación de buena fe durante 15 días.

Firmas: ______________________ (Proveedor) · ______________________ (Cliente)

Anexos: A `NOTA-DE-DATOS.md` · B `RUNBOOK-ENDURECIMIENTO-VPS.md` · C `RETAINER.md` · D propuesta aceptada.
