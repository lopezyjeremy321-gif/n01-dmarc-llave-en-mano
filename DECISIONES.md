# Decisiones · N1

1. **Sitio propio** (`n01-dmarc-llave-en-mano.vercel.app`) en lugar de tocar la landing `studio.jeiperdservices.com`: la integración en `/dmarc` y `/es/dmarc` la decide Jeremy (ver PENDIENTES). Así no se cambia su web principal sin su aprobación.
2. **Diagnóstico en el navegador con DNS sobre HTTPS de Cloudflare**: sin servidor, sin guardar nada, con límite de 6 consultas por minuto. La CSP solo permite conectar con `cloudflare-dns.com`. El aviso de la página lo dice.
3. **Misma identidad visual que PP02** (arena, tinta, rojo señal; Chakra Petch + IBM Plex Sans + JetBrains Mono): la oferta y su prueba técnica se ven como una sola marca.
4. **Formulario de alta sin servidor**: arma un correo con las respuestas para que el cliente lo revise y lo envíe.
5. **Sin botones de pago** hasta que Jeremy cree los productos en Creem (`negocio/CREEM-PRODUCTOS.md`); la constante `CREEM` de `build_site.py` los muestra cuando existan.
6. **Precios del encargo**: US$400/800/1.200 + monitoreo US$49/99/150, con oferta de lanzamiento US$150–350 + US$49/mes mientras no haya reseñas.
7. **Cifras de mercado citadas tal como las da el encargo** (Coalition 2026: 58 % BEC + fraude de transferencias; EasyDMARC: 22,9 %, marcada como dato de proveedor).
