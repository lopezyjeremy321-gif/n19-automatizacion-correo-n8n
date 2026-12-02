# Nota de tratamiento de datos (Anexo A)

> Plantilla; no es asesoría legal. Ajustar por cliente.

| Qué | Dónde | Cuánto tiempo | Quién accede |
|---|---|---|---|
| Correos del cliente | En su Gmail o Microsoft 365. El triaje los lee con permisos mínimos; no se copian a otro sitio. | Lo que decida el cliente | El cliente; el sistema en lectura |
| Borradores y registro de aprobaciones (quién, cuándo, texto aprobado) | Base de datos de n8n en el servidor del cliente | 14 días el historial de ejecuciones; el registro de aprobaciones, lo que pida el cliente (por defecto 12 meses) | El cliente; Jeremy mientras haya contrato |
| Base de conocimiento | Servidor del cliente | Mientras se use | El cliente; Jeremy mientras haya contrato |
| Copias de seguridad | Almacenamiento externo **del cliente**, cifradas con `age` | 30 días | Solo quien tenga la clave privada (el cliente) |
| Muestra para medir exactitud | Equipo de Jeremy, anonimizada (sin nombres, teléfonos ni direcciones) | Hasta la aceptación; se borra y se confirma por escrito | Jeremy |
| Credenciales | Gestor de credenciales de n8n (cifradas con la clave del cliente) | Mientras se usen | El sistema |

**Modelo de IA:** si el triaje usa un modelo externo (por ejemplo, la API de Anthropic), el texto del correo se envía a ese proveedor para clasificarlo y redactar el borrador, con la cuenta y la clave **del cliente** y según sus condiciones de uso de datos. Alternativa sin enviar correos fuera: clasificador local (menos exacto; en PP16 dejó 21 de 30 correos nuevos para una persona).

**Borrado al terminar:** Jeremy revoca sus accesos, borra cualquier muestra y lo confirma por escrito. El cliente conserva todo lo demás.

**Incidentes:** si Jeremy detecta un acceso indebido, avisa al cliente en menos de 24 horas con lo que se sabe.
