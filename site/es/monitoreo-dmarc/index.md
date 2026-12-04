---
title: "Monitoreo DMARC para pymes y MSP | Jeiperd"
description: "Monitoreo DMARC por US$49 al mes: lectura de sus informes DMARC, aviso de remitentes nuevos e informe mensual en lenguaje claro. Suscríbase hoy."
url: "https://n01-dmarc-llave-en-mano.vercel.app/es/monitoreo-dmarc/"
lang: "es"
updated: "2026-12-04"
---

## Qué incluye

- Sus informes DMARC agregados, leídos y ordenados por remitente
- Un aviso cuando una fuente nueva empieza a enviar correo con su dominio
- Un informe mensual en lenguaje claro, en español o en inglés

## Qué muestra el informe mensual

Una página por dominio, este mes al lado del anterior:

- La política DMARC vigente (p= y pct=)
- El porcentaje de su correo legítimo que está alineado
- Cuántos mensajes de suplantación se bloquearon
- Las fuentes nuevas detectadas
- Las incidencias

Después, tres partes cortas: qué pasó, qué hacemos ahora y qué necesitamos de usted.

## Cómo funciona

- Suele empezar cuando la configuración por etapas llega a p=reject: los mismos informes que guiaron la configuración siguen llegando cada día.
- Nada cambia en su DNS sin su aprobación por escrito.
- Sus informes DMARC y su lista de remitentes son confidenciales y no se guardan en repositorios públicos.

[¿Todavía no está en p=reject? Vea la configuración de DMARC por etapas](https://n01-dmarc-llave-en-mano.vercel.app/es/)

[Chequeo gratuito del SPF, DKIM y DMARC de su dominio](https://n01-dmarc-llave-en-mano.vercel.app/es/#diag)

## Precio

**US$49/mes**

US$49 al mes, con tarjeta a través de Creem (comercio registrado: se ocupa de impuestos y facturas).

[Suscribirse con Creem](https://www.creem.io/payment/prod_1KPEQRpZU5YWEtc6FO6N5)

## Preguntas frecuentes

### ¿Cuánto cuesta al mes el monitoreo de informes DMARC para un dominio de empresa?

US$49 al mes, con tarjeta a través de Creem. Incluye la lectura de sus informes DMARC, avisos cuando aparece un remitente nuevo y un informe mensual.

### ¿Qué recibo exactamente cada mes con el plan de monitoreo DMARC de US$49?

Un informe de una página por dominio que compara este mes con el anterior: política, correo legítimo alineado, suplantación bloqueada, fuentes nuevas e incidencias. Termina con qué pasó, qué hacemos ahora y qué necesitamos de usted.

### ¿Quién lee mis informes DMARC agregados si contrato el monitoreo?

Los lee Jeremy López y ordena cada fuente de envío por servicio, para que usted no tenga que abrir los archivos XML.

### ¿Qué es un informe DMARC agregado, en palabras sencillas?

Es un resumen diario que los grandes proveedores de correo envían a la dirección de su etiqueta rua. Dice qué servidores enviaron correo con su dominio, cuántos mensajes y si SPF y DKIM pasaron y estaban alineados.

### ¿Por qué no puedo leer yo mismo los informes DMARC en XML que llegan a mi buzón?

Puede, pero cada informe es XML con direcciones IP en vez de nombres de servicio, y varios proveedores envían uno al día. El monitoreo los convierte en una lista corta de remitentes y un resumen claro.

### ¿Qué es la etiqueta rua de un registro DMARC y por qué la necesita el monitoreo?

Es el buzón al que los receptores envían los informes agregados. Sin ella nadie recibe los datos y el monitoreo no tiene nada que leer.

### ¿Qué diferencia hay entre los informes DMARC agregados y los forenses?

Los agregados (rua) son recuentos diarios por fuente de envío. Los forenses o de fallo (ruf) son copias de mensajes concretos que fallan, y muchos grandes proveedores no los envían, así que el monitoreo se basa en los agregados.

### ¿Qué cuenta como remitente nuevo en un aviso del monitoreo DMARC?

Cualquier servidor o servicio que empieza a enviar correo con su dominio y no estaba en el inventario. Puede ser una herramienta nueva de su equipo o alguien intentando suplantarle.

### ¿Qué hago cuando me llega un aviso de remitente nuevo del monitoreo DMARC?

Díganos si reconoce el servicio. Si es suyo, hay que configurarle SPF o DKIM con su dominio; si no lo es, probablemente es suplantación y p=reject ya lo bloquea.

### ¿Qué pasa si mi equipo añade un CRM nuevo cuando el dominio ya está en p=reject?

Si el CRM no tiene SPF o DKIM alineados con su dominio, los receptores rechazarán su correo. El monitoreo sirve para detectar esa fuente nueva a tiempo y corregirla.

### ¿El monitoreo evita que reboten mis facturas si añadimos un programa de facturación?

No evita el rebote por sí solo, pero el aviso de remitente nuevo muestra el problema pronto. Después se configura DKIM o SPF para su dominio, con su aprobación escrita para cualquier cambio de DNS.

### ¿Van a cambiar mis registros DNS durante el monitoreo sin preguntarme?

No. Nada cambia en su DNS sin su aprobación por escrito, la misma regla que en la configuración.

### ¿Sirve el monitoreo DMARC si mi dominio sigue en p=none?

Muestra quién envía con su dominio, pero en p=none el correo suplantado sigue llegando. Lo que lo bloquea es la configuración por etapas hasta p=reject; el monitoreo suele empezar cuando termina.

### ¿Cuándo suele empezar el monitoreo DMARC?

Normalmente cuando la configuración por etapas llega a p=reject. Los mismos informes diarios que guiaron la configuración siguen llegando y el monitoreo los sigue leyendo.

### ¿Qué significa la cifra de mensajes de suplantación bloqueados en el informe mensual?

Cuenta los mensajes que usaron su dominio, fallaron DMARC y los receptores mandaron a spam o rechazaron según su política. Muestra que alguien lo intentó y que la política funcionó.

### ¿Qué significa correo legítimo alineado en el informe de monitoreo DMARC?

Es el porcentaje del correo de sus propios servicios que pasa SPF o DKIM con su dominio en el remitente visible. Si baja, una de sus herramientas dejó de autenticarse bien.

### ¿Por qué bajaría el porcentaje de correo alineado de un mes a otro?

Lo habitual es una herramienta nueva que envía sin DKIM, un proveedor que cambia sus servidores de envío o una clave DKIM que se borró. El informe nombra la fuente para revisarla.

### ¿El informe mensual de DMARC muestra mi política actual y el valor de pct?

Sí. La primera línea de cada informe es la política DMARC vigente, con sus valores p= y pct=, al lado de la del mes anterior.

### ¿El informe del monitoreo DMARC viene en español o en inglés?

En cualquiera de los dos. La plantilla del informe es bilingüe y usted elige el idioma.

### ¿Puede recibir también el informe mensual mi informático o mi MSP?

Sí, díganos quién debe recibirlo. El informe también dice qué necesitamos de usted, así que conviene enviarlo a quien gestiona su DNS.

### ¿Un MSP puede revender el monitoreo DMARC con su propia marca?

Se ofrece trabajo en marca blanca para MSP, con precio por dominio y su logo en los informes. Reserve una llamada de 15 minutos para acordar los detalles.

### ¿Cómo monitoreo DMARC en varios dominios o subdominios?

El plan de US$49 tiene enlace de pago para una suscripción. Para varios dominios, reserve una llamada de 15 minutos y acordamos el alcance antes de pagar.

### ¿Tengo que haber hecho la configuración DMARC con usted para contratar el monitoreo?

El monitoreo se ofrece como paso siguiente a la configuración por etapas. Si su dominio llegó a p=reject por otra vía, reserve antes una llamada para revisar sus informes y remitentes actuales.

### ¿Mis informes DMARC y mi lista de remitentes se mantienen privados durante el monitoreo?

Sí. Son confidenciales, no se guardan en repositorios públicos y se borran 30 días después de terminar el servicio.

### ¿Los informes DMARC agregados contienen el texto de mis correos?

No. Contienen recuentos, direcciones IP de envío, dominios y resultados de autenticación, no el asunto ni el cuerpo de sus mensajes.

### ¿El monitoreo DMARC lee mi buzón o necesita la contraseña de mi correo?

No. Trabaja con los informes agregados que llegan a su dirección rua, no con los buzones ni las contraseñas de sus usuarios.

### ¿El monitoreo DMARC escanea mis servidores o mi red?

No. Lee los informes que los receptores envían sobre su dominio; no hace escaneos activos de sus sistemas.

### ¿El monitoreo DMARC detecta dominios parecidos como suempresa-facturas.com?

No. Los informes DMARC solo cubren el correo que usa exactamente su dominio, así que los dominios parecidos quedan fuera.

### ¿El monitoreo DMARC mejora la llegada a la bandeja de entrada o la tasa de apertura?

No de forma directa. Mantiene autenticados sus remitentes, lo que ayuda, pero la llegada a la bandeja depende de cada receptor, del contenido y de la reputación.

### ¿Cómo se paga el monitoreo DMARC y quién emite la factura?

Con tarjeta a través de Creem, que es el comercio registrado y se ocupa de impuestos y facturas. El plan se cobra cada mes.

### ¿Por qué algunos proveedores de correo no envían informes DMARC?

Enviar informes es opcional para los receptores. Los grandes como Google y Microsoft los envían, pero algunos pequeños nunca lo hacen, así que los informes muestran la mayor parte de su correo y no cada mensaje.

### ¿El correo reenviado puede aparecer como fallo en mis informes DMARC?

Sí. El reenvío suele romper SPF, y DKIM puede romperse si el reenviador modifica el mensaje. La revisión mensual separa esos casos de la suplantación antes de alarmar a nadie.

### ¿Por qué veo en mis informes DMARC servidores de Google o Microsoft que no uso?

Suele ser reenvío, una plataforma compartida o alguien que suplanta su dominio desde esa nube. El monitoreo compara cada caso con su inventario de remitentes en vez de adivinar.

### ¿Qué pasa si una campaña de suplantación ataca mi dominio mientras tengo monitoreo?

En p=reject los receptores ya rechazan esos mensajes. Aparece en el informe mensual como suplantación bloqueada e incidencia, explicado en lenguaje claro.

### ¿El monitoreo DMARC incluye arreglar un SPF o un DKIM roto?

El informe dice qué hay que corregir, quién debe hacerlo y qué necesitamos de usted. Cualquier cambio de DNS sigue necesitando su aprobación escrita antes de publicarse.

### ¿Por qué hay que vigilar el SPF aunque el dominio ya esté en p=reject?

Cada herramienta nueva puede pasar el límite de 10 consultas de SPF o añadir un segundo registro SPF, y ambas cosas rompen la autenticación. Los informes mensuales muestran cuándo el correo legítimo empieza a fallar.

### ¿El monitoreo DMARC me avisa si una clave DKIM dejó de funcionar?

Muestra cuándo el correo de uno de sus servicios deja de pasar DKIM, que es la señal visible de una clave borrada o rota. El informe nombra la fuente.

### ¿Qué significa una incidencia en el informe mensual de DMARC?

Cualquier cosa que afectó a su correo ese mes, como una herramienta legítima que dejó de estar alineada o un pico de suplantación, explicada en lenguaje claro con lo que se hizo.

### ¿Vale la pena pagar US$49 al mes si mi empresa usa pocas herramientas de correo?

Depende de cuánto cambien sus herramientas. Las empresas que añaden CRM, facturación o boletines durante el año son las que más lo aprovechan, porque cada uno puede empezar a fallar en p=reject.

### ¿Necesito monitoreo DMARC si mi proveedor de correo ya tiene filtros de seguridad?

Los filtros de su proveedor protegen su bandeja del correo que entra. El monitoreo DMARC mira el correo que se envía con su dominio a todos los demás, algo que esos filtros no cubren.

### ¿Puedo ver la herramienta de DMARC antes de suscribirme?

Sí. El caso de estudio del laboratorio DMARC muestra el lector de informes con datos ficticios, y la portada tiene un chequeo gratuito de los registros públicos de su dominio.

### ¿Cómo reviso el registro DMARC de mi dominio antes de contratar el monitoreo?

Use el chequeo gratuito de la portada. Lee sus registros públicos SPF, DKIM y DMARC por DNS sobre HTTPS y no guarda nada.

### ¿Qué necesita de mí para empezar el monitoreo DMARC?

Su dominio, el buzón de su etiqueta rua o permiso para dirigirla a un buzón de informes, y una persona que pueda aprobar los cambios de DNS.

### ¿El monitoreo me ayuda a responder las preguntas de correo de mi seguro cibernético?

Los informes mensuales documentan su política DMARC y la suplantación bloqueada a lo largo del tiempo, y puede compartirlos. Si eso basta para un cuestionario depende de su aseguradora.

### ¿En qué horario e idioma trabaja el monitoreo DMARC?

Jeremy López trabaja desde República Dominicana (UTC-4) en español e inglés, por correo y llamadas cortas agendadas.

### ¿El monitoreo DMARC cubre el correo enviado desde mis subdominios?

Los informes incluyen también el correo que usa sus subdominios, y la etiqueta sp fija su política. Díganos qué subdominios usa para que aparezcan bien en el inventario.

### ¿Qué diferencia hay entre el monitoreo DMARC y un chequeo DMARC puntual?

Un chequeo es una foto de sus registros públicos de hoy. El monitoreo lee lo que pasó con su correo cada día e informa de los cambios cada mes.

### ¿Por qué llegan informes DMARC de proveedores a los que nunca escribo?

Los receptores informan de todo el correo que dice venir de su dominio, incluidos los mensajes suplantados y los que reenvían sus contactos. Por eso sirven para detectar abusos.

### ¿Puedo volver a p=none si el monitoreo encuentra un problema?

Sí. Bajar pct o la política es la vuelta atrás, y solo se hace con su aprobación por escrito.

### ¿Cómo reservo una llamada sobre el monitoreo DMARC?

Use el enlace para agendar 15 minutos de esta página o escriba a jeremy@jeiperdservices.com.
