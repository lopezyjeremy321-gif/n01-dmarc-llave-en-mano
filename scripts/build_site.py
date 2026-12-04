"""Genera site/: página de venta EN (/) y ES (/es/) con el diagnóstico gratuito, alta (/alta/, /es/alta/), documentos del
negocio (/negocio/) y el resumen de una página en PDF (/resumen-en.pdf, /resumen-es.pdf). Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://n01-dmarc-llave-en-mano.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n01-dmarc-llave-en-mano"
CASO = "https://pp02-dmarc-lab.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
CREEM: dict[str, str] = {}   # enlaces de pago: los crea Jeremy en Creem (negocio/CREEM-PRODUCTOS.md)
E = html.escape

T = {
    "en": {"path": "/", "other": "/es/", "ol": "Español", "title": "DMARC to p=reject, done for you, without losing real email",
           "desc": "Staged DMARC rollout to p=reject for small firms and MSPs: sender inventory, SPF and DKIM fixes, quarantine and reject with a rollback plan. Free passive check of your domain.",
           "skip": "Skip to content", "tag": "Jeiperd Solutions",
           "h1": "DMARC setup to p=reject, done for you", "hero": "Today anyone can send an invoice “from” your domain. If DMARC is missing or stuck at p=none, a fake email from your firm lands in your clients' inbox. I take your domain to p=reject in stages, so spoofed mail is blocked and your real email keeps arriving.",
           "cta": "Check your domain for free", "cta2": "Book 15 minutes",
           "why_h": "Why it costs money", "why": ["Business email compromise and funds-transfer fraud were 58% of the incidents in Coalition's 2026 claims report.", "Google, Yahoo and Microsoft require SPF, DKIM and DMARC from bulk senders and reject more non-compliant mail every year.",
                                                  "Only 22.9% of the top 1.8 million domains enforce DMARC at quarantine or reject (EasyDMARC, vendor data). Small firms are the gap."],
           "diag_h": "Free check: can your domain be spoofed?", "diag_p": "Reads only public DNS records (SPF, DMARC, DKIM) through Cloudflare's DNS-over-HTTPS. Nothing is scanned, sent or stored.",
           "campo": "Your domain", "boton": "Check",
           "how_h": "How it works: in stages, with a way back", "etapas": [("p=none", "Watch for 1–2 weeks: who sends as you?"), ("SPF + DKIM", "Fix every legitimate sender"), ("quarantine 25%", "A quarter of fakes go to spam"), ("quarantine 100%", "All fakes go to spam"), ("reject 25%", "Fakes start bouncing"), ("p=reject", "Spoofing blocked")],
           "regla": "Each step only after 14 days with ≥98% of your legitimate mail aligned. Every step has a rollback, and nothing in your DNS changes without your written OK.",
           "inc_h": "What's included", "inc": ["Inventory of every service that sends as your domain, from DMARC reports, not guesses", "SPF fixed (one record, ≤10 lookups) and DKIM on each legitimate sender", "The exact DNS record for every stage and its rollback", "A final before/after report; optional monthly monitoring"],
           "price_h": "Prices", "prices": [("US$400", "Starter · 1 domain, up to 5 senders"), ("US$800", "Growth · up to 12 senders"), ("US$1,200", "Multi-domain"), ("US$49/mo", "Monitoring: reports, new-sender alerts, monthly report")],
           "launch": "Launch offer while I collect my first reviews: US$150–350 setup + US$49/month.",
           "faq_h": "Questions", "faq": [("Will my email stop working?", "No: that's why it goes in stages. Each stage affects only part of the mail at first, and a rollback takes minutes."), ("What do you need from me?", "Access to your DNS (or someone who publishes records), and the list of tools that send email: CRM, invoicing, newsletters, website forms."),
                                         ("How long does it take?", "2 to 6 weeks, mostly waiting for reports between stages."), ("Do you work with MSPs?", "Yes, white-label, with per-domain pricing and your logo on the reports.")],
           "case": "Case study: the DMARC lab on fictional data", "onb": "Already a client? Onboarding form", "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/", "other": "/", "ol": "English", "title": "DMARC a p=reject, llave en mano, sin perder correo real",
           "desc": "DMARC por etapas hasta p=reject para despachos, pymes y MSP: inventario de remitentes, SPF y DKIM corregidos, cuarentena y rechazo con plan de vuelta atrás. Chequeo pasivo gratuito de su dominio.",
           "skip": "Saltar al contenido", "tag": "Jeiperd Solutions",
           "h1": "Configuración de DMARC a p=reject, llave en mano", "hero": "Hoy cualquiera puede mandar una factura «de» su dominio. Si DMARC no existe o está en p=none, un correo falso de su empresa llega a la bandeja de sus clientes. Llevo su dominio a p=reject por etapas: los correos falsos se bloquean y su correo real sigue llegando.",
           "cta": "Revise su dominio gratis", "cta2": "Agenda 15 minutos",
           "why_h": "Por qué cuesta dinero", "why": ["El compromiso del correo empresarial y el fraude de transferencias fueron el 58 % de los incidentes del informe de reclamaciones 2026 de Coalition.", "Google, Yahoo y Microsoft exigen SPF, DKIM y DMARC a los remitentes masivos y rechazan cada año más correo que no cumple.",
                                                     "Solo el 22,9 % del top de 1,8 millones de dominios aplica DMARC en cuarentena o rechazo (EasyDMARC, datos de proveedor). La brecha está en las pymes."],
           "diag_h": "Chequeo gratuito: ¿se puede suplantar su dominio?", "diag_p": "Solo lee registros DNS públicos (SPF, DMARC, DKIM) por DNS sobre HTTPS de Cloudflare. No se escanea, no se envía ni se guarda nada.",
           "campo": "Su dominio", "boton": "Revisar",
           "how_h": "Cómo funciona: por etapas y con vuelta atrás", "etapas": [("p=none", "Observar 1–2 semanas: ¿quién envía en su nombre?"), ("SPF + DKIM", "Corregir cada remitente legítimo"), ("cuarentena 25 %", "Una cuarta parte de los falsos va a spam"), ("cuarentena 100 %", "Todos los falsos van a spam"), ("rechazo 25 %", "Los falsos empiezan a rebotar"), ("p=reject", "Suplantación bloqueada")],
           "regla": "Cada paso solo tras 14 días con ≥98 % de su correo legítimo alineado. Cada paso tiene vuelta atrás y nada cambia en su DNS sin su aprobación por escrito.",
           "inc_h": "Qué incluye", "inc": ["Inventario de todo servicio que envía con su dominio, a partir de los informes DMARC, no de suposiciones", "SPF corregido (un registro, ≤10 consultas) y DKIM en cada remitente legítimo", "El registro DNS exacto de cada etapa y su vuelta atrás", "Informe final de antes y después; monitoreo mensual opcional"],
           "price_h": "Precios", "prices": [("US$400", "Inicial · 1 dominio, hasta 5 remitentes"), ("US$800", "Crecimiento · hasta 12 remitentes"), ("US$1.200", "Varios dominios"), ("US$49/mes", "Monitoreo: informes, avisos de remitentes nuevos, informe mensual")],
           "launch": "Oferta de lanzamiento mientras consigo las primeras reseñas: US$150–350 de implementación + US$49 al mes.",
           "faq_h": "Preguntas", "faq": [("¿Se me va a caer el correo?", "No: para eso son las etapas. Cada una afecta al principio solo a parte del correo, y volver atrás lleva minutos."), ("¿Qué necesita de mí?", "Acceso a su DNS (o alguien que publique los registros) y la lista de herramientas que envían correo: CRM, facturación, boletines, formularios de la web."),
                                           ("¿Cuánto tarda?", "De 2 a 6 semanas, sobre todo esperando informes entre etapas."), ("¿Trabaja con MSP?", "Sí, en marca blanca, con precio por dominio y su logo en los informes.")],
           "case": "Caso de estudio: el laboratorio DMARC con datos ficticios", "onb": "¿Ya es cliente? Formulario de alta", "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}
ALTA = {"en": [("dominio", "Domain"), ("dns", "DNS provider (Cloudflare, GoDaddy…)"), ("correo", "Email provider (Google, Microsoft…)"), ("remitentes", "Tools that send email (CRM, invoicing, newsletters, forms)"), ("contacto", "Technical contact (name and email)")],
        "es": [("dominio", "Dominio"), ("dns", "Proveedor de DNS (Cloudflare, GoDaddy…)"), ("correo", "Proveedor de correo (Google, Microsoft…)"), ("remitentes", "Herramientas que envían correo (CRM, facturación, boletines, formularios)"), ("contacto", "Contacto técnico (nombre y correo)")]}


# Página propia del monitoreo mensual (producto aparte en negocio/creem-links.json). Solo hechos de negocio/CREEM-PRODUCTOS.md,
# negocio/INFORME-MENSUAL.md, negocio/RUNBOOK.md y negocio/SOW.md.
MON = {
    "en": {"path": "/dmarc-monitoring/", "other": "/es/monitoreo-dmarc/", "ol": "Español", "enlace": "DMARC monitoring after p=reject: US$49 a month",
           "title": "DMARC monitoring for small firms and MSPs | Jeiperd",
           "desc": "Monthly DMARC monitoring for US$49: your DMARC reports read, an alert when a new sender appears and a plain-language monthly report.",
           "h1": "DMARC monitoring, US$49 a month",
           "hero": "Reaching p=reject is not the end. Next month someone adds a CRM, a newsletter tool or an invoicing app that sends email as your domain, and if nobody notices, that mail starts to bounce. Monitoring reads your DMARC reports, warns you when a new sender appears and sends you a monthly report in plain language.",
           "cta": "Subscribe for US$49 a month", "cta2": "Book 15 minutes",
           "inc_h": "What's included", "inc": ["Your DMARC aggregate reports, read and sorted by sender", "An alert when a new source starts sending email as your domain", "A monthly report in plain language, in English or Spanish"],
           "inf_h": "What the monthly report shows", "inf_p": "One page per domain, this month next to last month:",
           "inf": ["The DMARC policy in force (p= and pct=)", "The share of your legitimate mail that is aligned", "How many spoofing messages were blocked", "New sources detected", "Incidents"],
           "inf2": "Then three short parts: what happened, what we do next, and what we need from you.",
           "reglas_h": "How it works", "reglas": ["It usually starts when the staged setup reaches p=reject: the same reports that guided the setup keep arriving every day.", "Nothing in your DNS changes without your written approval.", "Your DMARC reports and sender list are confidential and are kept out of public repositories."],
           "precio_h": "Price", "precio": "US$49 a month, paid by card through Creem (merchant of record: it handles tax and invoices).", "pagar": "Subscribe with Creem",
           "setup": "Not at p=reject yet? See the staged DMARC setup", "check": "Free check of your domain's SPF, DKIM and DMARC",
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/monitoreo-dmarc/", "other": "/dmarc-monitoring/", "ol": "English", "enlace": "Monitoreo de DMARC después de p=reject: US$49 al mes",
           "title": "Monitoreo DMARC para pymes y MSP | Jeiperd",
           "desc": "Monitoreo mensual de DMARC por US$49: lectura de sus informes DMARC, aviso cuando aparece un remitente nuevo e informe mensual en lenguaje claro.",
           "h1": "Monitoreo de DMARC, US$49 al mes",
           "hero": "Llegar a p=reject no es el final. Al mes siguiente alguien añade un CRM, una herramienta de boletines o un programa de facturación que envía correo con su dominio y, si nadie lo nota, ese correo empieza a rebotar. El monitoreo lee sus informes DMARC, le avisa cuando aparece un remitente nuevo y le envía cada mes un informe en lenguaje claro.",
           "cta": "Suscríbase por US$49 al mes", "cta2": "Agenda 15 minutos",
           "inc_h": "Qué incluye", "inc": ["Sus informes DMARC agregados, leídos y ordenados por remitente", "Un aviso cuando una fuente nueva empieza a enviar correo con su dominio", "Un informe mensual en lenguaje claro, en español o en inglés"],
           "inf_h": "Qué muestra el informe mensual", "inf_p": "Una página por dominio, este mes al lado del anterior:",
           "inf": ["La política DMARC vigente (p= y pct=)", "El porcentaje de su correo legítimo que está alineado", "Cuántos mensajes de suplantación se bloquearon", "Las fuentes nuevas detectadas", "Las incidencias"],
           "inf2": "Después, tres partes cortas: qué pasó, qué hacemos ahora y qué necesitamos de usted.",
           "reglas_h": "Cómo funciona", "reglas": ["Suele empezar cuando la configuración por etapas llega a p=reject: los mismos informes que guiaron la configuración siguen llegando cada día.", "Nada cambia en su DNS sin su aprobación por escrito.", "Sus informes DMARC y su lista de remitentes son confidenciales y no se guardan en repositorios públicos."],
           "precio_h": "Precio", "precio": "US$49 al mes, con tarjeta a través de Creem (comercio registrado: se ocupa de impuestos y facturas).", "pagar": "Suscribirse con Creem",
           "setup": "¿Todavía no está en p=reject? Vea la configuración de DMARC por etapas", "check": "Chequeo gratuito del SPF, DKIM y DMARC de su dominio",
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


def creem_url(nombre: str) -> str:
    return next(l["url"] for l in json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8")) if l["nombre"] == nombre)


def head(lang, title, desc, path, alt=("/", "/es/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta name="theme-color" content="#0f0e0b"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def page(lang: str) -> str:
    t = T[lang]
    et = "".join(f"<li><code>{E(a)}</code><br>{E(b)}</li>" for a, b in t["etapas"])
    pr = "".join(f'<div class="precio"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in t["prices"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "areaServed": ["US", "ES", "EU"], "offers": [{"@type": "Offer", "price": p.replace("US$", "").replace(",", "").replace(".", "").split("/")[0], "priceCurrency": "USD", "description": d} for p, d in t["prices"]]}
    pago = "".join(f'<a class="cta" href="{E(u)}">{E(n)}</a> ' for n, u in CREEM.items())
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><p class="registro" aria-label="v=DMARC1; p=none → p=reject"><s>p=none</s> → <b>p=reject</b></p><h1>{t["h1"]}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="#diag">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-why"><h2 id="h-why">{t["why_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["why"])}</ul></section>
<section id="diag" aria-labelledby="h-diag"><h2 id="h-diag">{t["diag_h"]}</h2><p class="lead">{E(t["diag_p"])}</p>
<div class="diag"><form id="diag-form"><label>{t["campo"]}<input name="dominio" type="text" inputmode="url" autocomplete="url" placeholder="empresa.com" required></label><button class="cta" type="submit">{t["boton"]}</button></form>
<div id="diag-salida" tabindex="-1" aria-live="polite"></div></div></section>
<section aria-labelledby="h-how"><h2 id="h-how">{t["how_h"]}</h2><ol class="etapas">{et}</ol><p>{E(t["regla"])}</p></section>
<section aria-labelledby="h-inc"><h2 id="h-inc">{t["inc_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["inc"])}</ul><p><a href="{MON[lang]["path"]}">{E(MON[lang]["enlace"])}</a></p><p><a href="{CASO}{"/es/" if lang == "es" else "/"}">{t["case"]}</a></p></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="precios">{pr}</div><p>{E(t["launch"])}</p><p>{pago}<a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}<p><a href="{"/es/alta/" if lang == "es" else "/alta/"}">{t["onb"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="{REPO}">GitHub</a></p></footer>
<script type="module" src="/diagnostico.js"></script></body></html>"""


def alta(lang: str) -> str:
    es = lang == "es"
    campos = "".join(f'<label>{E(et)}{"<textarea" if n == "remitentes" else "<input"} name="{n}" data-etiqueta="{E(et)}"{" rows=4></textarea>" if n == "remitentes" else " type=text>"}</label>' for n, et in ALTA[lang])
    tit = "Formulario de alta · DMARC" if es else "Onboarding form · DMARC"
    return head(lang, tit, tit, "/es/alta/" if es else "/alta/") + f"""</head><body><main class="wrap"><h1>{tit}</h1>
<p class="lead">{"No se envía nada a ningún servidor: al pulsar el botón se abre un correo con sus respuestas para que lo revise y lo envíe." if es else "Nothing is sent to any server: the button opens an email with your answers for you to review and send."}</p>
<form id="form-alta" class="form-alta">{campos}<button class="cta" type="submit">{"Preparar el correo" if es else "Prepare the email"}</button></form>
<p><a href="{"/es/" if es else "/"}">{"Volver" if es else "Back"}</a></p></main><script src="/alta.js"></script></body></html>"""


def monitoreo(lang: str) -> str:
    t, es = MON[lang], lang == "es"
    pago = creem_url("DMARC monitoring")
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "description": t["desc"], "url": URL + t["path"], "serviceType": "DMARC monitoring",
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": {"@type": "Offer", "price": "49", "priceCurrency": "USD", "url": pago,
                     "priceSpecification": {"@type": "UnitPriceSpecification", "price": "49", "priceCurrency": "USD", "unitCode": "MON"}}}
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    return head(lang, t["title"], t["desc"], t["path"], (MON["en"]["path"], MON["es"]["path"])) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{"Saltar al contenido" if es else "Skip to content"}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{"/es/" if es else "/"}">Jeiperd Solutions · DMARC</a><a href="{t["other"]}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><p class="registro" aria-label="v=DMARC1; p=reject; rua"><b>p=reject</b> + rua</p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="{E(pago)}" rel="noopener">{E(t["cta"])}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-inc"><h2 id="h-inc">{t["inc_h"]}</h2><ul class="note">{li(t["inc"])}</ul></section>
<section aria-labelledby="h-inf"><h2 id="h-inf">{t["inf_h"]}</h2><p class="lead">{E(t["inf_p"])}</p><ul class="note">{li(t["inf"])}</ul><p>{E(t["inf2"])}</p></section>
<section aria-labelledby="h-reglas"><h2 id="h-reglas">{t["reglas_h"]}</h2><ul class="note">{li(t["reglas"])}</ul>
<p><a href="{"/es/" if es else "/"}">{E(t["setup"])}</a></p><p><a href="{"/es/" if es else "/"}#diag">{E(t["check"])}</a></p></section>
<section id="comprar" aria-labelledby="h-comprar"><h2 id="h-comprar">{t["precio_h"]}</h2><div class="precios"><div class="precio"><b>US$49{"/mes" if es else "/mo"}</b><p>{E(t["precio"])}</p></div></div>
<p><a href="{E(pago)}" rel="noopener">{E(t["pagar"])}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def resumen(lang: str) -> str:
    t = T[lang]
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>@page{{size:A4;margin:14mm}}body{{font:10.5pt/1.5 Segoe UI,Arial,sans-serif;color:#1d1a14}}
h1{{font:700 20pt "Chakra Petch",Segoe UI,sans-serif;margin:0 0 6px}}h2{{font-size:12pt;margin:12px 0 4px;border-bottom:2px solid #1d1a14}}.r{{font:11pt Consolas,monospace}}.r s{{color:#7d7155}}.r b{{color:#b3260f}}
table{{border-collapse:collapse;width:100%}}td{{border:1px solid #d9ceb2;padding:4px 6px}}</style></head><body>
<p class="r"><s>p=none</s> → <b>p=reject</b></p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<h2>{t["why_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["why"])}</ul>
<h2>{t["how_h"]}</h2><p>{" → ".join(E(a) for a, _ in t["etapas"])}. {E(t["regla"])}</p>
<h2>{t["inc_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["inc"])}</ul>
<h2>{t["price_h"]}</h2><table>{"".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>" for a, b in t["prices"])}</table><p>{E(t["launch"])}</p>
<p><b>Jeremy López · Jeiperd Solutions</b> · {MAIL} · {CAL} · {URL}</p></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/alta", "alta", "negocio", MON["en"]["path"].strip("/"), MON["es"]["path"].strip("/")):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "diagnostico.js", "alta.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f in (ROOT / "negocio").iterdir():
        shutil.copy(f, SITE / "negocio" / f.name)
    (SITE / "index.html").write_text(page("en"), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(page("es"), encoding="utf-8")
    (SITE / "alta" / "index.html").write_text(alta("en"), encoding="utf-8")
    (SITE / "es" / "alta" / "index.html").write_text(alta("es"), encoding="utf-8")
    for l in ("en", "es"):
        (SITE / MON[l]["path"].strip("/") / "index.html").write_text(monitoreo(l), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for l in ("en", "es"):
            pg.set_content(resumen(l))
            pg.pdf(path=str(SITE / f"resumen-{l}.pdf"), format="A4", print_background=True)
        b.close()
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /alta/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/", "/es/", MON["en"]["path"], MON["es"]["path"])) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
