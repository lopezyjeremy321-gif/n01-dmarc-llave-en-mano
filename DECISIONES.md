# Decisiones · N1

1. **Sitio propio** (`n01-dmarc-llave-en-mano.vercel.app`) en lugar de tocar la landing `studio.jeiperdservices.com`: la integración en `/dmarc` y `/es/dmarc` la decide Jeremy (ver PENDIENTES). Así no se cambia su web principal sin su aprobación.
2. **Diagnóstico en el navegador con DNS sobre HTTPS de Cloudflare**: sin servidor, sin guardar nada, con límite de 6 consultas por minuto. La CSP solo permite conectar con `cloudflare-dns.com`. El aviso de la página lo dice.
3. **Misma identidad visual que PP02** (arena, tinta, rojo señal; Chakra Petch + IBM Plex Sans + JetBrains Mono): la oferta y su prueba técnica se ven como una sola marca.
4. **Formulario de alta sin servidor**: arma un correo con las respuestas para que el cliente lo revise y lo envíe.
5. **Sin botones de pago** hasta que Jeremy cree los productos en Creem (`negocio/CREEM-PRODUCTOS.md`); la constante `CREEM` de `build_site.py` los muestra cuando existan.
6. **Precios del encargo**: US$400/800/1.200 + monitoreo US$49/99/150, con oferta de lanzamiento US$150–350 + US$49/mes mientras no haya reseñas.
7. **Cifras de mercado citadas tal como las da el encargo** (Coalition 2026: 58 % BEC + fraude de transferencias; EasyDMARC: 22,9 %, marcada como dato de proveedor).

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| DMARC to p=reject · Starter | US$400 | https://www.creem.io/payment/prod_78xolK7fctIq4YXyCFbczs |
| DMARC to p=reject · Growth | US$800 | https://www.creem.io/payment/prod_42LD7R78jrgNl4tWVvlPRR |
| DMARC to p=reject · Multi-domain | US$1,200 | https://www.creem.io/payment/prod_qLNMYRoPSJtfzf8JRU7WV |
| DMARC monitoring | US$49/mes | https://www.creem.io/payment/prod_1KPEQRpZU5YWEtc6FO6N5 |

