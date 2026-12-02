# Textos para plataformas (BORRADORES: Jeremy los publica; nada se publica sin su OK)

Enlaces a usar: servicio https://n19-automatizacion-correo-n8n.vercel.app/ (ES: /es/automatizacion-de-correo/) · demo de triaje https://pp16-triaje-correo.vercel.app/demo/ · caso n8n https://pp19-zapier-a-n8n.vercel.app/

## Upwork · proyecto en el catálogo (EN)
**Title:** Email triage with human approval + Zapier/Make to self-hosted n8n on a hardened server
**Description:**
> Your team spends hours a day sorting email, and you pay Zapier or Make every month for automations you could own.
> I set up email triage on Gmail or Microsoft 365: every email is classified and gets a draft reply in your tone, citing your own FAQ. **Nothing is sent until a person on your team approves it** — my code blocks it (115 of 115 unapproved send attempts blocked in my public demo).
> Then I move your Zaps or Make scenarios to n8n on a server in your name, run both side by side for a week, and harden the server: firewall, key-only SSH, non-root user, automatic security updates, fail2ban, HTTPS, encrypted off-server backups with a tested restore.
> I publish my real numbers, including the weak ones: my offline classifier sent 21 of 30 new emails to a human; with Claude it got 30/30 on the same blind test. On your mail, I measure again before switching anything on.
> Savings calculator (it tells you when it's not worth it): {{url}}
**Tiers [inference, pending approval]:** Triage US$500 · n8n migration + hardening US$900 · Both US$1,500 · Monthly care from US$150.

## Upwork · propuesta (EN, para un trabajo publicado)
> Hi {{name}} — you mentioned {{their_problem}}. I built a public demo of exactly that with a human approval queue: {{pp16_demo}}. For your case I'd {{plan_in_2_lines}}. Fixed price: US${{price}}, including 30 days of fixes. My profile rate is US$35/h; this project at a fixed price is US${{price}}. Happy to show the demo in a 15-minute call.

## Contra (EN)
**Service:** Email triage + self-hosted n8n, approval-first · From US$500 · "Drafts, not auto-replies. Your server, your keys, your approval."

## Workana (ES)
**Título:** Automatización de correo con aprobación humana + migración de Zapier/Make a n8n en tu propio servidor
> ¿Tu equipo pasa horas ordenando correos y pagas Zapier o Make cada mes? Instalo un triaje en Gmail o Microsoft 365 que clasifica cada correo y deja un borrador con tu tono y tus respuestas frecuentes. **Nada se envía sin que una persona de tu equipo lo apruebe.** Después paso tus automatizaciones a n8n en un servidor a tu nombre, endurecido (firewall, SSH solo con llave, actualizaciones automáticas, fail2ban, HTTPS, copias cifradas con prueba de restauración). Calculadora de ahorro con supuestos visibles: {{url_es}}. Desde US$500 [inferencia].

## LinkedIn (publicación, ES)
> Publiqué los números de mi triaje de correo, incluidos los malos: mi clasificador sin conexión mandó 21 de 30 correos nuevos a una persona. Con Claude, 30/30 en la misma prueba ciega. Lo que no cambia con ningún modelo: 0 correos enviados sin aprobación. Ahora lo ofrezco junto con la migración de Zapier/Make a n8n en el servidor del cliente, endurecido y con copias cifradas. Calculadora (también dice cuándo no conviene): {{url_es}}

## Respuestas cortas a dudas frecuentes
- **¿Contesta solo?** No. Redacta borradores; una persona aprueba cada envío.
- **¿Por qué n8n y no seguir en Zapier?** Si tu factura es baja, quédate en Zapier: la calculadora te lo dice. Con facturas altas o datos sensibles, n8n en tu servidor sale más barato y los datos no salen de tu cuenta.
- **¿Soporte de por vida?** No: n8n y las API cambian varias veces al año. Hay 30 días de corrección incluidos y un mantenimiento mensual opcional.
