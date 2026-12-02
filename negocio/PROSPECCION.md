# Secuencias de prospección (BORRADORES: nada se envía sin la aprobación de Jeremy)

Reglas: personalizar **solo** con el chequeo DNS público del prospecto (nunca escanear sus servidores); asunto honesto; identificación y dirección física; baja que funcione y se respete en 10 días hábiles (CAN-SPAM). Nada de mensajes masivos.

## EE. UU. (CAN-SPAM)
**Asunto:** {{empresa}}: anyone can send email as {{dominio}} today
> Hi {{nombre}},
> I checked the public DNS of {{dominio}} (nothing else): {{hallazgo_principal}}. That means a fake invoice "from" your firm would reach your clients' inbox.
> I fix this in stages, without breaking your real email. Two-minute summary and a free check of your own: {{enlace_diagnostico}}
> If this isn't for you, reply "no" and I won't write again.
> Jeremy López · Jeiperd Solutions · [dirección física postal] · Santo Domingo, Dominican Republic

**Seguimiento (día 5):** one line + the same link. **Último (día 12):** "Closing the loop; no further emails."

## Reino Unido
Solo a sociedades (Ltd, LLP), **nunca** a sole traders ni partnerships sin consentimiento (PECR/ICO). Documentar la evaluación de interés legítimo (finalidad, necesidad, equilibrio) en el CRM antes de escribir. Mismo texto con baja.

## Unión Europea (y España)
Interés legítimo documentado; cargo profesional y correo corporativo; baja clara en cada mensaje; nada de correos personales. En España: LSSI art. 21 — en caso de duda, primero LinkedIn o formulario de contacto.

**Asunto (ES):** {{empresa}}: hoy pueden mandar correos falsos en nombre de {{dominio}}
> Hola, {{nombre}}:
> He revisado el DNS público de {{dominio}} (nada más): {{hallazgo_principal}}. Una factura falsa «de su empresa» llegaría a la bandeja de sus clientes.
> Lo arreglo por etapas, sin que se pierda su correo real. Resumen y chequeo gratuito: {{enlace_diagnostico}}
> Si no le interesa, responda «no» y no vuelvo a escribirle.
> Jeremy López · Jeiperd Solutions · [dirección] · jeremy@jeiperdservices.com

## MSP (marca blanca)
> Hi {{nombre}}, I do staged DMARC rollouts to p=reject as a white-label subcontractor for MSPs: your logo on the reports, per-domain pricing with volume discount, and I never touch a client's DNS without your written OK. Happy to do the first domain at cost so you can see the process.

## Seguimiento en el CRM
Cada contacto va a `CRM.csv` con fecha, canal, base legal y estado. Regla de corte: si en 60 días de prospección activa no hay ninguna conversación pagada, se archiva el negocio y PP02 queda como demo.
