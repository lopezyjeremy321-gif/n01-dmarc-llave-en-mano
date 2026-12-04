---
title: "Configuración DMARC a p=reject para pymes | Jeiperd"
description: "DMARC por etapas hasta p=reject para despachos, pymes y MSP: inventario de remitentes, SPF y DKIM corregidos y vuelta atrás. Revise su dominio gratis."
url: "https://n01-dmarc-llave-en-mano.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

## Por qué cuesta dinero

- El compromiso del correo empresarial y el fraude de transferencias fueron el 58 % de los incidentes del informe de reclamaciones 2026 de Coalition.
- Google, Yahoo y Microsoft exigen SPF, DKIM y DMARC a los remitentes masivos y rechazan cada año más correo que no cumple.
- Solo el 22,9 % del top de 1,8 millones de dominios aplica DMARC en cuarentena o rechazo (EasyDMARC, datos de proveedor). La brecha está en las pymes.

## Chequeo gratuito: ¿se puede suplantar su dominio?

Solo lee registros DNS públicos (SPF, DMARC, DKIM) por DNS sobre HTTPS de Cloudflare. No se escanea, no se envía ni se guarda nada.

## Cómo funciona: por etapas y con vuelta atrás

- `p=none`
Observar 1–2 semanas: ¿quién envía en su nombre?
- `SPF + DKIM`
Corregir cada remitente legítimo
- `cuarentena 25 %`
Una cuarta parte de los falsos va a spam
- `cuarentena 100 %`
Todos los falsos van a spam
- `rechazo 25 %`
Los falsos empiezan a rebotar
- `p=reject`
Suplantación bloqueada

Cada paso solo tras 14 días con ≥98 % de su correo legítimo alineado. Cada paso tiene vuelta atrás y nada cambia en su DNS sin su aprobación por escrito.

## Qué incluye

- Inventario de todo servicio que envía con su dominio, a partir de los informes DMARC, no de suposiciones
- SPF corregido (un registro, ≤10 consultas) y DKIM en cada remitente legítimo
- El registro DNS exacto de cada etapa y su vuelta atrás
- Informe final de antes y después; monitoreo mensual opcional

[Monitoreo de DMARC después de p=reject: US$49 al mes](https://n01-dmarc-llave-en-mano.vercel.app/es/monitoreo-dmarc/)

[Caso de estudio: el laboratorio DMARC con datos ficticios](https://pp02-dmarc-lab.vercel.app/es/)

## Precios

**US$400**

Inicial · 1 dominio, hasta 5 remitentes

**US$800**

Crecimiento · hasta 12 remitentes

**US$1.200**

Varios dominios

**US$49/mes**

Monitoreo: informes, avisos de remitentes nuevos, informe mensual

Oferta de lanzamiento mientras consigo las primeras reseñas: US$150–350 de implementación + US$49 al mes.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Preguntas

### ¿Se me va a caer el correo?

No: para eso son las etapas. Cada una afecta al principio solo a parte del correo, y volver atrás lleva minutos.

### ¿Qué necesita de mí?

Acceso a su DNS (o alguien que publique los registros) y la lista de herramientas que envían correo: CRM, facturación, boletines, formularios de la web.

### ¿Cuánto tarda?

De 2 a 6 semanas, sobre todo esperando informes entre etapas.

### ¿Trabaja con MSP?

Sí, en marca blanca, con precio por dominio y su logo en los informes.

### ¿Cuánto cuesta llevar el dominio de mi empresa de p=none a DMARC p=reject?

US$400 con el plan Inicial, que cubre un dominio con hasta 5 servicios que envían correo. Crecimiento cubre hasta 12 remitentes por US$800, y los casos de varios dominios cuestan US$1.200.

### ¿Qué pasa si más de 5 herramientas envían correo con mi dominio, como el CRM, la facturación y los boletines?

Pasa al plan Crecimiento, de US$800, que cubre hasta 12 remitentes. A cada remitente legítimo se le corrigen SPF y DKIM antes de endurecer la política.

### ¿Qué incluye exactamente la configuración de DMARC a p=reject llave en mano?

Un inventario de todo servicio que envía con su dominio, hecho a partir de los informes DMARC, SPF corregido a un solo registro con 10 consultas o menos, DKIM en cada remitente legítimo, el registro DNS exacto y la vuelta atrás de cada etapa, y un informe final de antes y después.

### ¿Cuánto cuesta el monitoreo de DMARC cuando el dominio ya está en p=reject?

El monitoreo es opcional y cuesta US$49 al mes. Incluye revisión de informes, avisos cuando aparece un remitente nuevo y un informe mensual.

### ¿Cuándo pasa la política DMARC de cuarentena a rechazo?

Cada paso se da solo tras 14 días con al menos el 98 % de su correo legítimo alineado. Nada cambia en su DNS sin su aprobación por escrito, y cada paso tiene vuelta atrás.

### ¿El chequeo gratuito de DMARC escanea mis servidores o guarda mi dominio?

No. Solo lee sus registros públicos SPF, DMARC y DKIM por DNS sobre HTTPS de Cloudflare, y no se escanea, no se envía ni se guarda nada.

### ¿Qué es DMARC, en palabras sencillas, para el dueño de una pyme?

DMARC es un registro DNS que dice a los servidores de correo qué hacer con el correo que dice venir de su dominio pero no pasa la autenticación: entregarlo, mandarlo a spam o rechazarlo. Además le envía informes de quién envía en su nombre.

### ¿Qué diferencia hay entre SPF, DKIM y DMARC?

SPF lista los servidores autorizados a enviar por su dominio, DKIM añade una firma criptográfica a cada mensaje, y DMARC comprueba que uno de los dos coincida con el dominio visible del remitente y fija la política para los fallos.

### ¿DMARC en p=none protege mi dominio de la suplantación?

No. p=none solo recoge informes; el correo falso se sigue entregando. Es el primer paso correcto para saber quién envía en su nombre, pero la protección empieza en cuarentena y rechazo.

### ¿Qué diferencia hay entre cuarentena y rechazo en DMARC?

Con cuarentena, los receptores mandan a spam el correo que falla, así que alguien aún puede encontrar y abrir el falso. Con rechazo lo rechazan, y el falso nunca llega al buzón.

### ¿Qué significa pct=25 en un registro DMARC?

Aplica la política a cerca de una cuarta parte del correo que falla, y el resto se trata un nivel más suave. Así cada etapa empieza en pequeño antes de llegar al 100 %.

### ¿Qué es la alineación DMARC y por qué importa el 98 %?

Alinear significa que el dominio verificado por SPF o DKIM coincide con el dominio del remitente que ve la gente. Cada etapa espera a que al menos el 98 % de su correo legítimo esté alineado durante 14 días.

### ¿Por qué SPF tiene un límite de 10 consultas DNS?

El estándar de SPF limita a 10 las consultas DNS que hace un receptor al revisar el registro. Si se pasa, la revisión da error y SPF falla, por eso el registro se corrige para quedar dentro del límite.

### ¿Mi dominio puede tener dos registros SPF, uno para Google y otro para el CRM?

No. Dos registros SPF hacen que la revisión falle con error. Todos los remitentes deben unirse en un solo registro SPF, y eso forma parte de la corrección.

### ¿Por qué es peligroso +all en un registro SPF?

+all le dice a los receptores que cualquier servidor del mundo puede enviar con su dominio, lo que anula el sentido de SPF. El chequeo gratuito lo señala, igual que los registros SPF duplicados.

### ¿Qué son los informes agregados de DMARC y quién los envía?

Son archivos XML diarios que los grandes proveedores de correo envían a la dirección de su etiqueta rua. Indican qué IP enviaron correo con su dominio y si pasaron SPF, DKIM y DMARC.

### ¿Por qué hacer el inventario de remitentes con los informes y no solo preguntándonos?

Porque los equipos olvidan herramientas: un formulario viejo, el sistema de facturación o una cuenta de boletines. Los informes muestran quién envía de verdad, y cada fuente dudosa se confirma con usted, nunca se adivina.

### ¿Cuál es el primer registro DNS que se publica en un proyecto DMARC?

Un registro de observación con p=none y una dirección para los informes agregados, publicado solo tras su aprobación por escrito. Durante 7 a 14 días no cambia nada para sus usuarios mientras llegan los datos.

### ¿Qué pasa si una de mis herramientas no puede firmar DKIM con mi dominio?

Arreglar una plataforma de terceros que no puede firmar DKIM no está incluido, pero queda señalada en el inventario para que usted decida qué hacer con ella antes de endurecer la política.

### ¿Llegar a p=reject hace que todos mis correos lleguen a la bandeja de entrada?

No. La entrega en bandeja depende de cada receptor, así que no se promete una entrega absoluta. DMARC prueba que su correo es realmente suyo y bloquea los falsos que usan su dominio.

### ¿DMARC frena dominios parecidos como mi-empresa-facturas.com?

No. DMARC protege su dominio exacto. Los dominios parecidos los registra otra persona y necesitan otras defensas, como la formación del equipo y la vigilancia.

### ¿Cómo se vuelve atrás una etapa de DMARC si algo falla?

Bajando el valor de pct o la política, por ejemplo de vuelta a p=none. El registro exacto para volver atrás se prepara de antemano en cada etapa.

### ¿Tengo que aprobar cada cambio de DNS durante el proyecto?

Sí. Nada se publica en su DNS sin su aprobación por escrito, en ninguna etapa.

### ¿En cuánto tiempo debo publicar los registros DNS que me envían?

El alcance del servicio pide acceso al DNS, o una persona que publique los registros, en 2 días hábiles. Las aprobaciones lentas alargan el plazo de 2 a 6 semanas.

### ¿Cómo se reparte el pago del proyecto DMARC?

50 % al empezar y 50 % al llegar a p=reject o en la semana 6, lo que ocurra antes. El pago es con tarjeta por Creem.

### ¿Hay precio de lanzamiento para el servicio de DMARC?

Sí. Mientras llegan las primeras reseñas, la oferta de lanzamiento es de US$150 a US$350 de implementación más US$49 al mes.

### ¿Quién procesa el pago y emite la factura?

Creem, como comerciante registrado, gestiona el pago seguro y se ocupa de impuestos y facturas. Lo que se cotiza aparte se paga con un enlace que llega con la cotización.

### ¿Qué cuenta como remitente o servicio que envía en los planes de DMARC?

Toda herramienta que envía correo con su dominio: los buzones de Google o Microsoft, el CRM, la facturación, los boletines y los formularios de la web. Inicial cubre hasta 5 y Crecimiento hasta 12.

### ¿Puede configurar DKIM para Google Workspace y Microsoft 365?

Sí. DKIM se activa en cada remitente legítimo, incluidos los proveedores de buzón como Google y Microsoft, antes de endurecer la política.

### ¿Mi herramienta de boletines o de marketing seguirá entregando tras p=reject?

Debería, porque herramientas como Mailchimp se alinean antes con SPF o DKIM. Un remitente sin alinear sería rechazado, por eso se corrige antes del rechazo.

### ¿Qué significa cada resultado del chequeo gratuito de DMARC?

Se puede suplantar significa que DMARC falta o es demasiado débil, protegido a medias que los falsos se filtran pero aún no se rechazan, y bien protegido que la configuración parece completa.

### Mi dominio tiene p=quarantine, ¿por qué el chequeo dice protegido a medias?

Porque la cuarentena manda los falsos a spam, donde alguien aún puede abrirlos. El paso final es p=reject, que los rechaza del todo.

### ¿Por qué el chequeo gratuito dice que no encontró DKIM si creo que lo tengo?

Las claves DKIM se publican bajo un nombre de selector, y el chequeo gratuito solo mira los selectores habituales. Su proveedor puede usar otro nombre; el diagnóstico completo lo comprueba.

### ¿Qué trae el informe mensual del monitoreo de DMARC?

La política vigente, el porcentaje de correo legítimo alineado, los mensajes de suplantación bloqueados, las fuentes nuevas y las incidencias, con un resumen en lenguaje llano y los próximos pasos.

### ¿Por qué seguir vigilando DMARC cuando el dominio ya está en p=reject?

Porque se añaden herramientas: si un CRM nuevo empieza a enviar en su nombre sin alinear, su correo se rechaza. El monitoreo avisa cuando aparece un remitente nuevo.

### ¿Mis informes DMARC y la lista de remitentes se tratan como confidenciales?

Sí. Se guardan fuera de repositorios públicos y se borran 30 días después de terminar el trabajo.

### ¿Hacen escaneos activos de mis servidores durante el proyecto?

No. Los escaneos activos no forman parte del servicio; el trabajo usa sus informes DMARC y sus registros DNS públicos.

### ¿Qué recibo al terminar el proyecto de DMARC?

Un informe final con el antes y el después de su dominio, los registros vigentes y la vuelta atrás de cada uno, más la opción de monitoreo mensual.

### ¿Por qué Google, Yahoo y Microsoft exigen ahora DMARC a los remitentes?

Exigen SPF, DKIM y DMARC a los remitentes masivos y rechazan cada año más correo que no cumple, así que la autenticación ya decide si su correo se acepta.

### ¿Por qué la suplantación de correo es un problema de dinero para una pyme?

Las facturas falsas y los cambios de cuenta enviados desde su propio dominio son difíciles de detectar. El informe de reclamaciones 2026 de Coalition situó el fraude de correo empresarial y de transferencias en el 58 % de los incidentes.

### ¿Cuántos dominios aplican DMARC de verdad?

Solo el 22,9 % del top de 1,8 millones de dominios aplica DMARC en cuarentena o rechazo, según datos del proveedor EasyDMARC. Las pymes son gran parte de esa brecha.

### ¿Qué plan necesito si mi empresa usa varios dominios de correo?

El plan Varios dominios, de US$1.200, cubre configuraciones con más de un dominio. Inicial es para un dominio con hasta 5 remitentes.

### ¿Qué pide el formulario de alta de DMARC?

Su dominio, el proveedor de DNS, el proveedor de correo, las herramientas que envían correo y un contacto técnico. El botón abre un correo con sus respuestas para que lo revise y lo envíe; nada va a un servidor.

### ¿Puedo ver la herramienta de DMARC antes de contratar?

Sí. El caso de estudio usa la herramienta real con datos ficticios: el dominio de un despacho con 9 remitentes que pasa de p=none a p=reject por etapas, con correcciones y vuelta atrás.

### ¿Qué significa fo=1 en el primer registro DMARC?

Pide a los receptores que envían informes de fallo que reporten un mensaje cuando falla cualquier comprobación, no solo cuando fallan todas, lo que ayuda a ver pronto los remitentes rotos.

### ¿Los dominios que nunca envían correo también necesitan política DMARC?

Sí, es una práctica habitual: un dominio que no envía correo puede publicar un SPF estricto y p=reject para que nadie lo use en falsos. Conviene revisarlo en un caso de varios dominios.

### ¿Para qué sirve la etiqueta sp en un registro DMARC?

Fija la política de los subdominios. Sin ella, los subdominios siguen la política principal, lo que importa si una herramienta envía desde algo como correo.sudominio.com.

### ¿Qué pasa si después de 14 días menos del 98 % de mi correo está alineado?

La etapa espera. Se corrigen los remitentes que faltan y la cuenta de 14 días vuelve a empezar antes de avanzar la política.

### ¿El reenvío de correo rompe DMARC?

El reenvío suele romper SPF porque el servidor que reenvía no está en su registro, pero la firma DKIM normalmente sobrevive. Por eso se configura DKIM en cada remitente legítimo.

### ¿Hay un resumen de una página del servicio DMARC para compartir con mi socio?

Sí. Hay un resumen en PDF de una página en español y en inglés, enlazado desde la página del proyecto.

[¿Ya es cliente? Formulario de alta](https://n01-dmarc-llave-en-mano.vercel.app/es/alta/)

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [DMARC to p=reject · Starter · US$400](https://www.creem.io/payment/prod_78xolK7fctIq4YXyCFbczs)
- [DMARC to p=reject · Growth · US$800](https://www.creem.io/payment/prod_42LD7R78jrgNl4tWVvlPRR)
- [DMARC to p=reject · Multi-domain · US$1.200](https://www.creem.io/payment/prod_qLNMYRoPSJtfzf8JRU7WV)
- [DMARC monitoring · US$49/mes](https://www.creem.io/payment/prod_1KPEQRpZU5YWEtc6FO6N5)
