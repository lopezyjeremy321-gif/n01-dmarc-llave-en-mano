# AGENTS.md · N1 DMARC a p=reject llave en mano

Negocio listo para vender sobre la prueba técnica PP02 (`pp02-dmarc-lab`).

| Qué | Dónde / comando |
|---|---|
| Página de venta EN/ES con el diagnóstico gratuito | `python scripts/build_site.py` → `site/` (Vercel `n01-dmarc-llave-en-mano`, Root Directory `site`) |
| Diagnóstico pasivo (solo DNS público por DoH) | `web/diagnostico.js` · pruebas `node --test tests/diagnostico.test.mjs` |
| Verificación (axe + diagnóstico real contra jeiperdservices.com) | `python scripts/verify_site.py` |
| Documentos del negocio | `negocio/` (SOW, runbook, informe mensual, textos de plataformas, prospección, CRM, productos de Creem) |

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar correos o mensajes, publicar en plataformas, cambiar DNS de nadie, crear cuentas, configurar pagos.
- El diagnóstico solo consulta registros TXT públicos; nunca escanear servidores de prospectos.
- Los RUA y datos de clientes no van a git; se borran a los 30 días.
- Nunca prometer entregabilidad absoluta.
