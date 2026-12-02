# Runbook · Endurecimiento del VPS para n8n autoalojado

Para un VPS Ubuntu 22.04/24.04 **a nombre del cliente**. Los scripts están en la prueba técnica PP19 (`pp19-zapier-a-n8n/infra/`), probados en simulación (8/8 en `verificacion/resultados.json` de PP19). Este runbook es el orden de trabajo y la lista de comprobación que se entrega al cliente.

> Reglas: se trabaja solo en servidores del cliente con contrato firmado. Siempre con la **consola web del proveedor abierta** (por si el SSH se corta). Nunca se ejecuta nada contra servidores de terceros.

## 0. Antes de empezar
- [ ] Contrato firmado y VPS contratado por el cliente (2 vCPU / 4 GB suele bastar para < 50.000 ejecuciones al mes; medir).
- [ ] Dominio o subdominio del cliente apuntando al VPS (lo cambia el cliente o su proveedor de DNS).
- [ ] Llave SSH ed25519 nueva para este cliente. La privada nunca sale del equipo de trabajo.
- [ ] Par de claves `age` para copias: **la privada la guarda el cliente** (gestor de contraseñas o papel en caja fuerte); el servidor solo recibe la pública.
- [ ] Almacenamiento externo de copias a nombre del cliente (por ejemplo, un bucket S3 compatible o Backblaze B2) con credencial limitada a ese bucket.

## 1. Usuario sin privilegios y SSH solo con llave
`sudo ./harden.sh --user deploy --pubkey "ssh-ed25519 AAAA..." --dry-run` (revisar) y luego sin `--dry-run`.
- [ ] Usuario `deploy` con sudo; root no entra por SSH (`PermitRootLogin no`).
- [ ] Sin contraseñas (`PasswordAuthentication no`, `KbdInteractiveAuthentication no`), `MaxAuthTries 3`.
- [ ] **Antes de cerrar la sesión**, abrir otra y comprobar que `deploy` entra con su llave.

## 2. Firewall
- [ ] `ufw`: entrada denegada por defecto; solo 22, 80 y 443. n8n (5678) **no** se publica: escucha solo en la red interna de Docker.
- [ ] Opcional: limitar el 22 a las IP del equipo del cliente si son fijas.

## 3. Actualizaciones automáticas de seguridad
- [ ] `unattended-upgrades` activo (solo parches de seguridad). Reinicios: ventana acordada con el cliente (por ejemplo, domingo 03:00 hora local).
- [ ] Las imágenes de Docker **no** se actualizan solas: n8n va con versión fija y se actualiza a propósito (paso 9).

## 4. fail2ban
- [ ] Jaula `sshd` activa (`maxretry 5`, `bantime 1h`). Comprobar con `fail2ban-client status sshd`.

## 5. HTTPS
- [ ] Caddy delante de n8n con HTTPS automático y cabeceras (HSTS, `nosniff`, `Referrer-Policy`); sin cabecera `Server`.
- [ ] Comprobar desde fuera: `curl -I https://n8n.{{dominio_cliente}}` responde con HSTS; `http://` redirige a `https://`.

## 6. n8n con ajustes seguros (`docker-compose.yml` de PP19)
- [ ] Versión fija (`n8nio/n8n:X.Y.Z`), nunca `latest`.
- [ ] `N8N_ENCRYPTION_KEY` generada para este cliente y guardada **también fuera del servidor** (sin ella, las credenciales de una copia no se pueden descifrar).
- [ ] `N8N_SECURE_COOKIE=true`, `N8N_BLOCK_ENV_ACCESS_IN_NODE=true`, diagnósticos desactivados, historial de ejecuciones con caducidad (14 días).
- [ ] Postgres solo en la red interna, contraseña larga en `.env` (permisos 600, fuera de cualquier repositorio).
- [ ] Cuenta de propietario de n8n a nombre del cliente con contraseña larga y **2FA**; Jeremy con una cuenta propia que el cliente puede revocar.
- [ ] Credenciales de servicios (Gmail, Microsoft 365, CRM) **solo** en el gestor de credenciales de n8n, con permisos mínimos.

## 7. Copias cifradas fuera del servidor y prueba de restauración
- [ ] `backup.sh` en cron diario: volcado de Postgres + datos de n8n → cifrado con `age` (clave pública) → `rclone` al almacenamiento externo; retención 30 días.
- [ ] **Prueba de restauración** el día de la entrega y luego cada mes (`restore-test.sh --key ...`): descarga la última copia, la descifra con la clave privada, la restaura en un Postgres desechable y cuenta los flujos. Se anota fecha y resultado en el informe mensual.
- [ ] Una copia que nunca se ha restaurado no cuenta como copia.

## 8. Cola de aprobación humana para envíos a terceros
- [ ] Cada flujo que envía algo fuera de la organización (correo a clientes, mensajes a proveedores, publicaciones) pasa por un nodo **Wait** con aprobación: la persona aprueba o rechaza desde el aviso (Slack, Telegram o correo interno).
- [ ] Prueba: lanzar el flujo sin aprobar → **no sale nada**; rechazar → no sale nada; aprobar → sale una vez. (PP19 lo demostró en n8n real; PP16 en el triaje: 115 de 115 intentos sin aprobación bloqueados.)
- [ ] Lista escrita de los avisos internos que pueden salir sin aprobación (cláusula 2.3 del contrato).

## 9. Alertas y actualizaciones de n8n
- [ ] Flujo de alerta de errores (Error Trigger → aviso interno) probado provocando un fallo.
- [ ] Actualizar n8n: leer las notas de versión, probar los flujos en un laboratorio (`compose.lab.yml`), copia antes, actualizar, repetir pruebas. Nunca en viernes.

## 10. Auditoría y entrega
- [ ] `audit.sh` (solo lectura) muestra OK en: SSH sin root, SSH sin contraseñas, firewall activo, solo 22/80/443, fail2ban, actualizaciones automáticas, n8n no expuesto directo, copia de las últimas 26 h.
- [ ] Informe de entrega: salida de `audit.sh`, fecha de la prueba de restauración, lista de flujos y quién aprueba cada uno, dónde está cada secreto (sin el secreto).

## Vuelta atrás
Durante el corte paralelo (7 días), Zapier/Make sigue activo. Si algo falla: desactivar el flujo en n8n y reactivar el Zap; el cliente no cancela su plan anterior hasta aceptar. Runbook completo del corte: `pp19-zapier-a-n8n/docs/RUNBOOK-MIGRACION.md`.

## Límites
El endurecimiento reduce riesgos conocidos; no hace invulnerable el servidor. No sustituye una auditoría de seguridad formal ni asegura el cumplimiento de ninguna norma.
