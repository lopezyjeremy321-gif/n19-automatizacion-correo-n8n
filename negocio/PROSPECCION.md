# Prospección (BORRADORES: nada se envía sin la aprobación de Jeremy)

## Vertical elegida
**Inmobiliarias y administradoras de propiedades bilingües (ES/EN)** en República Dominicana (Punta Cana, Santo Domingo, Puerto Plata) y Florida. Razones:
- Mucho correo repetitivo en dos idiomas (consultas de compradores extranjeros, citas, inquilinos, pagos): justo lo que la demo PP16 muestra con «Puerto Plata Realty (demo)».
- Suelen pagar Zapier o Make para formularios → CRM y avisos; la migración con servidor propio tiene ahorro medible.
- El español nativo es ventaja frente a implementadores que solo trabajan en inglés.
Segunda vertical (después de 60 días): ferreterías y distribuidoras (caso PP19).

## Señales públicas para elegir prospectos (solo mirar su web pública; nunca probar sus sistemas)
- Web en dos idiomas con formulario de contacto y un correo genérico (info@, ventas@).
- Anuncian «respondemos en 24 h» o tienen muchas propiedades activas.
- Ofertas de empleo de «asistente administrativo bilingüe».

## Reglas
- CAN-SPAM (EE. UU.): asunto honesto, identificación, dirección postal, baja con «no». RD: mensaje B2B, identificación clara y baja sencilla.
- Nunca decir que «vimos» algo de su correo o sus sistemas: solo lo que está en su web pública.
- Un solo recordatorio a los 7 días.

## Correo · inmobiliaria en RD (ES)
**Asunto:** {{empresa}}: borradores de respuesta en ES/EN, y nada sale sin su aprobación
> Hola {{nombre}}: vi que {{empresa}} atiende a compradores en español e inglés desde {{correo_generico}}. Monté una demo pública con una inmobiliaria ficticia: 150 correos clasificados, cada uno con un borrador en su idioma y con citas a las respuestas frecuentes de la empresa. Nada se envía sin que una persona lo apruebe: {{url_pp16_es}}
> Si además pagan Zapier o Make, se puede pasar a n8n en un servidor a su nombre. Calculadora con supuestos visibles (dice también cuándo no conviene): {{url_calc_es}}
> ¿15 minutos esta semana? Si no le interesa, responda «no» y no vuelvo a escribir. — Jeremy López · Jeiperd Solutions · {{direccion_postal}}

## Email · property manager in Florida (EN)
**Subject:** {{company}}: bilingual draft replies your team approves
> Hi {{name}} — {{company}} serves English- and Spanish-speaking clients through {{generic_email}}. I built a public demo with a fictional realty: every email classified, a draft reply in the sender's language citing the company's own FAQ, and nothing sent without a person's approval: {{url_pp16}}
> If you also pay for Zapier or Make, I move those automations to n8n on a server in your name, hardened and backed up. Savings calculator (it also says when it's not worth it): {{url_calc}}
> 15 minutes this week? Reply "no" and I won't write again. — Jeremy López · Jeiperd Solutions · {{postal_address}}

## Seguimiento (día 7)
> {{nombre}}, un último mensaje: si el volumen de correo no es un problema hoy, lo dejo aquí. La demo queda abierta por si la quiere ver: {{url_pp16_es}}

## CRM y métricas
`CRM.csv` (una fila por prospecto). Métricas semanales: contactados, respuestas, llamadas, propuestas, ganados, ingresos.
**KPI y regla de corte (heredada del N19 original y ajustada):** en 60 días, **2 implementaciones pagadas** (o 1 implementación + 1 retainer). Si no se logra con ≥ 40 contactos, revisar vertical u oferta antes de seguir.
