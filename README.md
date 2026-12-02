# DMARC a p=reject llave en mano (N1) · negocio listo para vender

Página de venta en inglés y español con un **diagnóstico gratuito y pasivo** del dominio (solo DNS público), más todo lo necesario para vender y entregar: alcance del servicio (SOW), runbook por etapas, plantilla de informe mensual, textos para Upwork, Contra, Fiverr y Workana, borradores de prospección con sus reglas legales, CRM y productos para Creem. La prueba técnica es [PP02 · laboratorio DMARC](https://pp02-dmarc-lab.vercel.app/es/).

Página: https://n01-dmarc-llave-en-mano.vercel.app/es/ · Inglés: https://n01-dmarc-llave-en-mano.vercel.app/ · Resumen de una página: [ES](https://n01-dmarc-llave-en-mano.vercel.app/resumen-es.pdf) · [EN](https://n01-dmarc-llave-en-mano.vercel.app/resumen-en.pdf)

> Nada se envía, publica ni cobra sin la aprobación de Jeremy. Ver [PENDIENTES](PENDIENTES.md).

![Página](docs/capturas/pagina-claro.png)

## Verificado
| Prueba | Resultado |
|---|---|
| Diagnóstico (lógica) | 7 pruebas: sin registros, clave DKIM vacía, p=none, p=reject completo, SPF duplicado/+all/pct/rua, validación de dominio, solo consultas TXT por DoH |
| Diagnóstico real contra `jeiperdservices.com` | «jeiperdservices.com: protegido a medias» · DMARC en cuarentena: los falsos van a spam. El paso final es p=reject. |
| axe (WCAG 2.2 AA) en EN, ES, ES con resultado y el formulario de alta, claro y oscuro | **0 violaciones** · sin scroll horizontal en móvil |

## Documentos del negocio (`negocio/`)
[SOW EN/ES](negocio/SOW.md) · [Runbook](negocio/RUNBOOK.md) · [Informe mensual](negocio/INFORME-MENSUAL.md) · [Textos de plataformas](negocio/TEXTOS-PLATAFORMAS.md) · [Prospección (borradores)](negocio/PROSPECCION.md) · [CRM](negocio/CRM.csv) · [Productos de Creem](negocio/CREEM-PRODUCTOS.md)

Comandos y reglas: [AGENTS.md](AGENTS.md) · Decisiones: [DECISIONES.md](DECISIONES.md)

Código MIT · Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
