import { test } from "node:test";
import assert from "node:assert/strict";
import { evaluar, dominioValido, diagnosticar } from "../web/diagnostico.js";

test("dominio sin nada: tres hallazgos graves o medios", () => {
  const r = evaluar({ spf: [], dmarc: [], dkim: [] });
  assert.equal(r.nivel, "alto");
  assert.ok(r.hallazgos.length >= 3);
});

test("p=none se marca como suplantable aunque haya SPF y DKIM", () => {
  const r = evaluar({ spf: ["v=spf1 include:_spf.google.com ~all"], dmarc: ["v=DMARC1; p=none; rua=mailto:x@y.com"], dkim: ["google"] });
  assert.equal(r.politica, "none");
  assert.equal(r.nivel, "alto");
});

test("p=reject al 100 % con rua y DKIM: bien protegido", () => {
  const r = evaluar({ spf: ["v=spf1 include:spf.protection.outlook.com -all"], dmarc: ["v=DMARC1; p=reject; rua=mailto:d@x.com"], dkim: ["selector1"] });
  assert.equal(r.nivel, "ok");
  assert.deepEqual(r.hallazgos, []);
});

test("dos SPF, +all, pct parcial y sin rua", () => {
  const r = evaluar({ spf: ["v=spf1 +all", "v=spf1 -all"], dmarc: ["v=DMARC1; p=quarantine; pct=25"], dkim: [] });
  const t = r.hallazgos.map((h) => h.es).join(" ");
  assert.match(t, /más de un SPF/);
  assert.match(t, /25 %/);
  assert.match(t, /sin rua/);
});

test("validación de dominio", () => {
  assert.ok(dominioValido("bufete-ortega.com"));
  assert.ok(!dominioValido("http://x"));
  assert.ok(!dominioValido("<script>.com"));
});

test("diagnosticar usa solo consultas TXT por DNS sobre HTTPS", async () => {
  const pedidas = [];
  const fake = async (url) => {
    pedidas.push(url);
    const n = new URL(url).searchParams.get("name");
    const data = n === "ejemplo.com" ? ['"v=spf1 -all"'] : n === "_dmarc.ejemplo.com" ? ['"v=DMARC1; p=reject; rua=mailto:a@b.c"'] : n === "selector1._domainkey.ejemplo.com" ? ['"v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC"'] : [];
    return { ok: true, json: async () => ({ Answer: data.map((d) => ({ type: 16, data: d })) }) };
  };
  const r = await diagnosticar("ejemplo.com", fake);
  assert.equal(r.nivel, "ok");
  assert.ok(pedidas.every((u) => u.startsWith("https://cloudflare-dns.com/dns-query?") && u.endsWith("&type=TXT")));
});

test("una clave DKIM vacía (p=) no cuenta como DKIM", async () => {
  const fake = async (url) => {
    const n = new URL(url).searchParams.get("name");
    const data = n.includes("._domainkey.") ? ['"v=DKIM1; p="'] : n.startsWith("_dmarc.") ? ['"v=DMARC1; p=reject; rua=mailto:a@b.c"'] : ['"v=spf1 -all"'];
    return { ok: true, json: async () => ({ Answer: data.map((d) => ({ type: 16, data: d })) }) };
  };
  const r = await diagnosticar("ejemplo.com", fake);
  assert.deepEqual(r.dkim, []);
});
