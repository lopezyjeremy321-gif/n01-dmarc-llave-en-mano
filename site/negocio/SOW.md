# Statement of Work · Alcance del servicio — DMARC to p=reject / DMARC a p=reject

> Template. Review with a lawyer before signing. / Plantilla. Revísela con un abogado antes de firmar.

**Provider / Proveedor:** Jeremy López (Jeiperd Solutions), Santo Domingo, Dominican Republic · jeremy@jeiperdservices.com
**Client / Cliente:** [legal name / razón social] · **Domain(s) / Dominio(s):** [ ]

## 1. Scope / Alcance
| EN | ES |
|---|---|
| Inventory every service that sends email as the domain (from DMARC aggregate reports and the client's list). | Inventario de todo servicio que envía correo con el dominio (a partir de los informes DMARC agregados y la lista del cliente). |
| Fix SPF (≤10 lookups) and enable DKIM on each legitimate sender. | Corregir SPF (≤10 consultas) y activar DKIM en cada remitente legítimo. |
| Move DMARC in stages: none → quarantine 25% → 100% → reject 25% → 100%, advancing only when ≥98% of legitimate mail is aligned for 14 days. | Subir DMARC por etapas: none → cuarentena 25 % → 100 % → rechazo 25 % → 100 %, avanzando solo con ≥98 % del correo legítimo alineado durante 14 días. |
| A rollback plan for every stage (lowering `pct` or the policy). | Plan de vuelta atrás en cada etapa (bajar `pct` o la política). |
| Final report and handover. | Informe final y entrega. |

**Tiers / Paquetes:** Starter US$400 (1 domain, ≤5 senders) · Growth US$800 (≤12 senders) · Multi-domain US$1,200. Monitoring optional / monitoreo opcional: US$49 / 99 / 150 per month. Introductory pricing while there are no reviews: US$150–350 setup + US$49/month. / Precio de lanzamiento mientras no haya reseñas: US$150–350 + US$49/mes.

## 2. Client responsibilities / Responsabilidades del cliente
- DNS access, or a person who publishes the records within 2 business days. / Acceso al DNS o una persona que publique los registros en 2 días hábiles.
- The list of tools that send email (CRM, invoicing, newsletters, website forms). / La lista de herramientas que envían correo.
- **Written approval of every DNS change** before it is published. / **Aprobación escrita de cada cambio de DNS** antes de publicarlo.

## 3. Timeline / Plazo
2–6 weeks depending on the number of senders and how fast DNS changes are approved. / 2–6 semanas según el número de remitentes y la rapidez de las aprobaciones.

## 4. Not included / No incluye
Absolute deliverability guarantees (inbox placement depends on each receiver); fixing third-party platforms that cannot sign DKIM; active scanning of systems. / Garantía absoluta de entrega en bandeja; arreglar plataformas de terceros que no pueden firmar DKIM; escaneos activos.

## 5. Liability / Responsabilidad
Limited to the fees paid under this SOW. / Limitada a lo pagado por este SOW.

## 6. Confidentiality / Confidencialidad
DMARC reports and sender lists are confidential, stored outside public repositories and deleted 30 days after the engagement ends. / Los informes DMARC y la lista de remitentes son confidenciales, se guardan fuera de repositorios públicos y se borran 30 días después de terminar.

## 7. Payment / Pago
50% to start, 50% when p=reject is reached or at week 6, whichever comes first. Card through Creem (merchant of record). / 50 % al empezar y 50 % al llegar a p=reject o en la semana 6, lo que ocurra antes. Tarjeta por Creem.

Signatures / Firmas: ____________________ ____________________ Date / Fecha: ________
