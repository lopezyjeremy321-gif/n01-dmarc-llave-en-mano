# Runbook interno de entrega · DMARC a p=reject

Herramienta: `pp02-dmarc-lab` (lector de RUA, inventario y plan). Cada etapa tiene su checklist y su mensaje al cliente.

## Etapa 0 · Arranque (día 1)
- [ ] SOW firmado y primer pago recibido.
- [ ] Formulario de onboarding completo (dominio, DNS, correo, remitentes, contacto técnico).
- [ ] Diagnóstico pasivo guardado (SPF, DMARC, DKIM actuales) como foto de partida.
- [ ] Publicar, con aprobación escrita, `v=DMARC1; p=none; rua=mailto:<buzón de informes>; fo=1`.

> Mensaje: «Hemos activado el modo de observación. Durante 7–14 días veremos quién envía correo con su dominio; no cambia nada para sus usuarios.»

## Etapa 1 · Inventario (días 2–14)
- [ ] Cargar los RUA en `pp02-dmarc-lab` y generar el inventario por proveedor.
- [ ] Marcar cada fuente: legítima alineada / legítima por corregir / suplantación.
- [ ] Confirmar con el cliente las fuentes dudosas (nunca adivinar).

## Etapa 2 · Correcciones (días 7–21)
- [ ] SPF: un solo registro, ≤10 consultas.
- [ ] DKIM activado en cada remitente legítimo (Google, Microsoft, Mailchimp, facturación…).
- [ ] Repetir hasta ≥98 % del correo legítimo alineado durante 14 días.

> Mensaje: «Corregimos N remitentes. Pendiente: [lista], que necesita acceso a [herramienta].»

## Etapa 3 · Cuarentena (25 % → 100 %)
- [ ] Aprobación escrita. `p=quarantine; pct=25` → 7 días sin incidencias → `pct=100`.
- [ ] Vuelta atrás: bajar `pct` o volver a `p=none` en menos de 15 minutos si llega una queja.

## Etapa 4 · Rechazo (25 % → 100 %)
- [ ] Aprobación escrita. `p=reject; pct=25` → 7 días → `p=reject` (100 %).

## Etapa 5 · Entrega
- [ ] Informe final (plantilla de informe mensual) con antes y después.
- [ ] Ofrecer monitoreo mensual y, como segundo paso, el paquete de evidencias para el seguro cibernético (N4 / PP04).

## Reglas
- Nunca cambiar DNS sin aprobación escrita. Nunca escanear activamente dominios de prospectos.
- Los RUA del cliente no van a git; se borran 30 días después.
