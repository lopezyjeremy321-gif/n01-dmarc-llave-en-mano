// Diagnóstico DMARC gratuito y PASIVO: solo lee registros DNS públicos (TXT) del dominio que escribe el visitante,
// a través de DNS sobre HTTPS de Cloudflare. No escanea servidores, no envía correo y no guarda nada.
// Límite: 6 consultas por minuto en este navegador.
"use strict";
const DOH = "https://cloudflare-dns.com/dns-query";
const SELECTORES = ["selector1", "selector2", "google", "default", "k1", "s1", "s2", "dkim", "zmail", "mail", "smtp", "mxvault"];

export function dominioValido(d) {
  return /^(?=.{4,253}$)(?!-)([a-z0-9-]{1,63}\.)+[a-z]{2,63}$/i.test(d);
}

export async function txt(nombre, fetcher = fetch) {
  const r = await fetcher(`${DOH}?name=${encodeURIComponent(nombre)}&type=TXT`, { headers: { accept: "application/dns-json" } });
  if (!r.ok) throw new Error("dns");
  const j = await r.json();
  return (j.Answer || []).filter((a) => a.type === 16).map((a) => a.data.replace(/^"|"$/g, "").replace(/"\s*"/g, ""));
}

// Lógica pura (probada): de los registros a los hallazgos en lenguaje llano.
export function evaluar({ spf, dmarc, dkim }) {
  const out = { spf: null, dmarc: null, politica: null, pct: 100, rua: false, dkim, hallazgos: [], nivel: "ok" };
  const spfs = spf.filter((t) => /^v=spf1\b/i.test(t));
  out.spf = spfs[0] || null;
  if (!spfs.length) out.hallazgos.push({ g: "alta", es: "No hay registro SPF: cualquiera puede enviar correo en nombre del dominio.", en: "No SPF record: anyone can send email as this domain." });
  else if (spfs.length > 1) out.hallazgos.push({ g: "alta", es: "Hay más de un SPF: los servidores lo tratan como si no hubiera ninguno.", en: "More than one SPF record: receivers treat it as if there were none." });
  else {
    const incl = (out.spf.match(/\b(include:|a\b|mx\b|exists:|redirect=)/gi) || []).length;
    if (incl > 10) out.hallazgos.push({ g: "media", es: `SPF con unas ${incl} consultas DNS: supera el límite de 10 y puede fallar.`, en: `SPF with about ${incl} DNS lookups: over the limit of 10, it may fail.` });
    if (/\+all\b/i.test(out.spf)) out.hallazgos.push({ g: "alta", es: "El SPF termina en +all: autoriza a todo Internet.", en: "SPF ends in +all: it authorizes the whole internet." });
  }
  const dm = dmarc.filter((t) => /^v=DMARC1\b/i.test(t));
  out.dmarc = dm[0] || null;
  if (!dm.length) {
    out.hallazgos.push({ g: "alta", es: "No hay DMARC: nadie le avisa si suplantan su dominio y los buzones no saben qué hacer con los correos falsos.", en: "No DMARC: nobody tells you when your domain is spoofed and mailboxes don't know what to do with fake mail." });
  } else {
    const tags = Object.fromEntries(out.dmarc.split(";").map((p) => p.trim().split("=")).filter((x) => x.length === 2).map(([k, v]) => [k.toLowerCase(), v.trim()]));
    out.politica = (tags.p || "").toLowerCase() || null;
    out.pct = tags.pct ? Number(tags.pct) : 100;
    out.rua = !!tags.rua;
    if (out.politica === "none") out.hallazgos.push({ g: "alta", es: "DMARC en p=none: solo observa. Un correo falso con su dominio llega igual a la bandeja de sus clientes.", en: "DMARC at p=none: it only observes. A fake email from your domain still lands in your clients' inbox." });
    else if (out.politica === "quarantine") out.hallazgos.push({ g: "media", es: "DMARC en cuarentena: los falsos van a spam. El paso final es p=reject.", en: "DMARC at quarantine: fakes go to spam. The final step is p=reject." });
    if (out.politica !== "none" && out.pct < 100) out.hallazgos.push({ g: "media", es: `La política solo se aplica al ${out.pct} % del correo.`, en: `The policy applies to only ${out.pct}% of mail.` });
    if (!out.rua) out.hallazgos.push({ g: "media", es: "DMARC sin rua: no recibe los informes que muestran quién envía en su nombre.", en: "DMARC without rua: you get no reports showing who sends as you." });
  }
  if (!dkim.length) out.hallazgos.push({ g: "baja", es: "No encontramos DKIM en los selectores habituales (puede usar otro nombre; lo comprobamos en el diagnóstico completo).", en: "No DKIM found on common selectors (it may use another name; the full review checks it)." });
  out.nivel = out.hallazgos.some((h) => h.g === "alta") ? "alto" : out.hallazgos.length ? "medio" : "ok";
  return out;
}

function permitido() {
  try {
    const ahora = Date.now();
    const l = JSON.parse(sessionStorage.getItem("diag-dmarc") || "[]").filter((t) => ahora - t < 60000);
    if (l.length >= 6) return false;
    l.push(ahora);
    sessionStorage.setItem("diag-dmarc", JSON.stringify(l));
  } catch { /* sin almacenamiento: sin límite local */ }
  return true;
}

export async function diagnosticar(dominio, fetcher = fetch) {
  const [spf, dmarc, ...dk] = await Promise.all([txt(dominio, fetcher), txt(`_dmarc.${dominio}`, fetcher), ...SELECTORES.map((s) => txt(`${s}._domainkey.${dominio}`, fetcher).catch(() => []))]);
  const dkim = SELECTORES.filter((_, i) => dk[i].some((t) => /\bp=[A-Za-z0-9+/]{20,}/.test(t)));   // «p=» vacío = clave revocada: no cuenta
  return evaluar({ spf, dmarc, dkim });
}

if (typeof document !== "undefined") {
  const f = document.getElementById("diag-form");
  if (f) {
    const es = document.documentElement.lang === "es";
    const salida = document.getElementById("diag-salida");
    f.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const d = f.dominio.value.trim().toLowerCase().replace(/^https?:\/\//, "").replace(/\/.*$/, "").replace(/^www\./, "");
      salida.textContent = "";
      if (!dominioValido(d)) { salida.textContent = es ? "Escriba un dominio, por ejemplo empresa.com" : "Type a domain, for example company.com"; return; }
      if (!permitido()) { salida.textContent = es ? "Demasiadas consultas: espere un minuto." : "Too many checks: wait a minute."; return; }
      salida.textContent = es ? "Consultando el DNS público…" : "Checking public DNS…";
      try {
        const r = await diagnosticar(d);
        salida.textContent = "";
        const h = document.createElement("h3");
        h.textContent = { alto: es ? `${d}: se puede suplantar` : `${d}: can be spoofed`, medio: es ? `${d}: protegido a medias` : `${d}: partly protected`, ok: es ? `${d}: bien protegido` : `${d}: well protected` }[r.nivel];
        h.className = `nivel-${r.nivel}`;
        const dl = document.createElement("dl");
        for (const [k, v] of [["SPF", r.spf || "—"], ["DMARC", r.dmarc || "—"], ["DKIM", r.dkim.join(", ") || "—"]]) {
          const dt = document.createElement("dt"); dt.textContent = k; const dd = document.createElement("dd"); dd.textContent = v; dl.append(dt, dd);
        }
        const ul = document.createElement("ul");
        for (const x of r.hallazgos) { const li = document.createElement("li"); li.textContent = es ? x.es : x.en; li.className = `g-${x.g}`; ul.append(li); }
        const p = document.createElement("p");
        p.textContent = es ? "Esto es una lectura del DNS público, no una auditoría. Para llegar a p=reject sin perder correo real hace falta el inventario de remitentes." : "This reads public DNS only; it is not an audit. Reaching p=reject without losing real mail needs the sender inventory.";
        salida.append(h, dl, ul, p);
        salida.focus();
      } catch {
        salida.textContent = es ? "No se pudo consultar el DNS. Inténtelo de nuevo." : "Could not query DNS. Try again.";
      }
    });
  }
}
