# Textos para plataformas (borradores: los publica Jeremy)

Límites aproximados de cada plataforma: compruébelos al pegar, porque cambian.

## Upwork · Project Catalog
**Título (≤75):** I will set up DMARC to p=reject in stages without losing real email
**Descripción (≤1.200):**
Anyone can send an invoice “from” your domain today if DMARC is missing or stuck at p=none. I take your domain to p=reject in stages, so spoofed mail is blocked and your real email keeps arriving.

What you get:
- An inventory of every service that sends as your domain (from DMARC reports, not guesses)
- SPF fixed (one record, ≤10 lookups) and DKIM on each legitimate sender
- Staged rollout: quarantine 25% → 100% → reject 25% → 100%, each step only after 14 days with ≥98% of legitimate mail aligned
- A rollback plan for every stage and a final before/after report

I never change your DNS without your written OK. Case study with real tooling: https://pp02-dmarc-lab.vercel.app
**Paquetes:** Basic US$400 (1 domain, ≤5 senders) · Standard US$800 (≤12 senders) · Premium US$1,200 (multi-domain). Monitoring add-on US$49/month.

## Contra · Servicio
**Título:** DMARC to p=reject — staged, with rollback
**Resumen (≤300):** I move your domain from p=none to p=reject in stages so nobody can spoof your invoices and your real email still lands. Sender inventory, SPF/DKIM fixes, written approval for every DNS change.

## Fiverr · Gig
**Título (≤80):** I will take your domain DMARC to p reject without breaking your email
**Descripción (≤1.200):** Most DMARC gigs stop at p=none, which only watches. I finish the job: inventory of senders, SPF and DKIM fixes, then quarantine and reject in stages with a rollback plan. English or Spanish.
**Etiquetas:** dmarc, spf, dkim, email security, email deliverability

## Workana · Servicio (ES)
**Título:** Configuro DMARC hasta p=reject por etapas, sin perder correo real
**Descripción:** Hoy cualquiera puede mandar una factura falsa con su dominio si DMARC no existe o está en p=none. Lo llevo a p=reject por etapas: inventario de remitentes, SPF y DKIM corregidos, cuarentena y rechazo con plan de vuelta atrás. Nunca cambio su DNS sin su aprobación por escrito. Caso de estudio: https://pp02-dmarc-lab.vercel.app/es/
