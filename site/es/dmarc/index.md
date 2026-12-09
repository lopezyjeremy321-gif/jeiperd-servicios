---
title: "Configurar DMARC a p=reject para pymes | Jeiperd"
description: "Se corrige cada remitente legítimo y luego se pasa a p=reject por etapas, con vuelta atrás en cada paso. Desde $400 más monitoreo. Agenda 15 minutos."
url: "https://jeiperd-servicios.vercel.app/es/dmarc/"
lang: "es"
updated: "2026-12-08"
---

# Configurar DMARC a p=reject sin perder correo legítimo

Que nadie más pueda enviar correo en tu nombre. Primero se encuentra y corrige a cada remitente legítimo.

[Ver el demo en vivo](https://pp02-dmarc-lab.vercel.app)[Código fuente](https://github.com/lopezyjeremy321-gif/pp02-dmarc-lab)[Página completa del servicio, con casos y preguntas frecuentes](https://n01-dmarc-llave-en-mano.vercel.app/)

$400

desde · montaje · después monitoreo

Plazo: 2–6 semanas (por etapas, a propósito)
[Agenda 15 min](https://cal.com/viralclip-studio/15min)

## Por qué importa

Desde 2024 Google y Yahoo exigen SPF, DKIM y DMARC a los remitentes masivos; un dominio en p=none sigue siendo suplantable para facturas falsas. [Fuente](https://support.google.com/a/answer/81126)

## Qué incluye

- Lectura de tus reportes DMARC y lista de cada servicio que envía en tu nombre
- Corrección de SPF y DKIM de cada remitente legítimo
- Plan por etapas: cuarentena 25 % → 100 % → rechazo, con el registro DNS exacto de cada paso
- Plan de vuelta atrás en cada etapa
- Informe mensual: remitentes nuevos, intentos de suplantación y alineación

## Cómo funciona

- Activar los reportes (un registro DNS) y leer 1–2 semanas de datos
- Corregir los remitentes que se romperían
- Endurecer la política por etapas, solo cuando los datos lo permiten
- Monitoreo mensual

## Preguntas

### ¿Se me va a caer el correo?

No si se hace por etapas. Cada paso solo avanza cuando al menos el 98 % del correo legítimo está alineado durante 14 días, y cada paso tiene vuelta atrás.

### ¿Necesitas la clave de mi DNS?

No. Tú o tu proveedor aplican los registros que te doy, o me das un rol limitado de DNS que puedes quitar cuando quieras.

## Hablemos de tu caso

15 minutos, sin compromiso. O escribe a [jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com).

[Agenda 15 min](https://cal.com/viralclip-studio/15min)[Todos los servicios](https://jeiperd-servicios.vercel.app/es/#servicios)

## Preguntas frecuentes

### ¿Cuánto cuesta configurar DMARC hasta p=reject para el dominio de una pyme?

Desde $400 por un dominio con hasta 5 servicios que envían correo. Cada proyecto se cotiza por escrito antes de empezar.

### ¿Qué diferencia hay entre los planes Starter, Growth y Multi-domain de DMARC?

Starter cuesta $400 por un dominio y hasta 5 remitentes. Growth, $800 por hasta 12 remitentes. Multi-domain, $1.200 por varios dominios o subdominios.

### ¿Cuánto tarda llevar un dominio de p=none a p=reject?

Entre 2 y 6 semanas, por etapas a propósito. Depende de cuántos servicios envían en tu nombre y de la rapidez con que se aprueba cada cambio de DNS.

### ¿Por qué no pueden poner mi política DMARC en rechazo desde el primer día?

Porque la política solo se endurece cuando los datos lo permiten: al menos 98 % del correo legítimo alineado durante 14 días en cada paso. Adelantarse arriesga bloquear correo real.

### ¿Cómo y cuándo se paga el servicio de DMARC?

Con tarjeta a través de Creem. Cómo se reparte el total entre el inicio y el final se fija en el alcance escrito que firmas antes de empezar.

### ¿Qué pasa después de contratar y pagar el montaje?

Firmas el documento de alcance y haces el primer pago; luego me das el dominio, los sistemas de correo y un contacto técnico. El primer paso en el DNS activa los reportes, con tu aprobación escrita.

### ¿Qué necesito entregarte para empezar?

El dominio, acceso al DNS o a alguien que publique los registros, la lista de herramientas que envían correo (CRM, facturación, boletines, formularios web) y un contacto técnico.

### ¿En cuánto tiempo debe publicar mi encargado de TI los registros DNS que me envíes?

En cuanto pueda. El plazo cuenta con que los cambios de DNS se aprueben rápido, y las aprobaciones lentas llevan el proyecto al extremo largo del rango.

### ¿Van a cambiar mis registros DNS sin preguntarme antes?

No. Cada cambio de DNS necesita tu aprobación escrita antes de publicarse, y cada paso tiene su plan de vuelta atrás.

### ¿Qué recibo exactamente al terminar un proyecto de DMARC?

La lista de cada servicio que envía en tu nombre, las correcciones de SPF y DKIM de cada remitente legítimo, el registro DNS exacto de cada etapa, los planes de vuelta atrás y un informe final con el antes y el después.

### ¿Qué incluye el monitoreo mensual de DMARC y cuánto cuesta?

Informes, avisos de remitentes nuevos y un informe mensual. Es opcional y se paga cada mes: $49, $99 o $150 según el plan.

### ¿Tengo que pagar monitoreo cuando termine el montaje?

No, el monitoreo es opcional y va aparte del precio del montaje. Sirve para notar servicios nuevos que empiecen a enviar con tu dominio más adelante.

### ¿Qué trae el informe mensual de DMARC?

La política actual, cuánto correo legítimo está alineado, los remitentes nuevos, los intentos de suplantación, las incidencias y lo que se necesita de ti, en lenguaje llano.

### ¿El montaje de DMARC es un pago único o una suscripción?

El montaje es un pago único. Lo único recurrente es el monitoreo, que es opcional.

### ¿Puedo ver cómo funciona tu herramienta de DMARC antes de contratarte?

Sí. Hay un demo en vivo con datos ficticios (el dominio ortega-lane.test y rangos de IP de documentación) y la página enlaza el código fuente. No se usaron datos de clientes.

### ¿El código de tu lector de reportes DMARC es de código abierto?

La página enlaza el código fuente y el repositorio indica licencia MIT. El demo corre con datos inventados, no con reportes de ningún cliente.

### ¿Qué pasa si más de 5 servicios envían correo con mi dominio?

El plan Growth cubre hasta 12 remitentes por $800. Si hay más, el proyecto se cotiza por escrito antes de empezar.

### Tengo varios dominios y subdominios, ¿cómo se cobra?

El plan Multi-domain cuesta $1.200 y cubre varios dominios o subdominios. Como cada proyecto se cotiza por escrito, la cifra final se confirma antes de empezar.

### ¿Qué pasa si una de mis plataformas de correo no puede firmar DKIM?

Arreglar plataformas de terceros que no pueden firmar DKIM no está incluido. El informe te dirá cuál es, para que la cambies, envíes desde un subdominio o consultes al proveedor.

### ¿Prometes que mis correos llegarán siempre a la bandeja de entrada?

No. La llegada a la bandeja depende de cada proveedor receptor y no se promete. DMARC ayuda a probar quién envió un mensaje; no decide dónde cae.

### ¿Cómo encuentras todos los servicios que envían correo con mi dominio?

Leyendo 1 a 2 semanas de reportes agregados de DMARC y comparándolos con tu lista. Las fuentes dudosas se confirman contigo, nunca se adivinan.

### ¿Qué son los reportes agregados de DMARC y quién los envía?

Son resúmenes en XML que los proveedores de correo mandan a la dirección de tu etiqueta rua. Muestran qué IP envió con tu dominio y si pasaron SPF y DKIM.

### ¿Qué diferencia hay entre p=none, p=quarantine y p=reject?

Con none, los receptores solo informan. Con quarantine, el correo que falla suele ir a spam. Con reject, se rechaza. Cada receptor decide cuán estrictamente la aplica.

### ¿Qué significa pct=25 en un registro DMARC?

Aplica tu política al 25 % de los mensajes que fallan DMARC. Permite endurecer poco a poco, por ejemplo cuarentena al 25 %, luego al total, antes de pasar a rechazo.

### ¿Qué diferencia hay entre alineación SPF y alineación DKIM?

DMARC pasa cuando SPF o DKIM pasan y su dominio coincide con el dominio visible del remitente (From). Un remitente puede pasar SPF y aun así fallar DMARC si los dominios no coinciden.

### ¿Por qué SPF tiene un límite de 10 consultas DNS?

El estándar de SPF limita a 10 las consultas de los include y términos parecidos. Pasarse invalida el registro para algunos receptores, así que arreglar SPF suele implicar quitar servicios sin uso.

### ¿Puede mi dominio tener dos registros SPF?

No. Un dominio debe publicar un solo registro TXT de SPF. Dos registros pueden hacer que SPF falle, así que hay que unirlos en uno.

### ¿Qué es un selector DKIM y dónde se publica?

Es una etiqueta que apunta a una clave pública en un registro TXT bajo _domainkey de tu dominio. Cada servicio que envía suele tener su propio selector.

### ¿El reenvío de correo rompe DMARC?

Puede. El reenvío suele romper SPF, mientras que DKIM normalmente sobrevive si el mensaje no se modifica. Las listas de correo que editan el mensaje también pueden romper DKIM.

### ¿DMARC me protege de dominios parecidos al mío?

No. DMARC protege tu dominio exacto para que no se use como remitente. Los dominios que solo se parecen requieren otras medidas, como vigilancia y solicitudes de baja.

### ¿Necesito DMARC si solo envío unos pocos correos al mes?

Las exigencias de Google y Yahoo apuntan a remitentes masivos, pero cualquier dominio en p=none puede suplantarse para facturas falsas. Una política por etapas puede tener sentido también para un remitente pequeño.

### ¿Qué exigen Google y Yahoo a los remitentes masivos?

Desde 2024 piden SPF, DKIM y DMARC a los remitentes masivos. Los umbrales exactos los fija cada proveedor, así que conviene revisar sus guías vigentes.

### ¿Es suficiente dejar DMARC en p=none?

Es un inicio, porque da reportes, pero no bloquea nada. Un dominio en p=none sigue pudiendo suplantarse.

### ¿p=reject detiene todo el phishing dirigido a mis clientes?

No. Solo bloquea mensajes que suplantan tu dominio exacto y fallan DMARC. Los dominios parecidos y las cuentas reales comprometidas necesitan otras defensas.

### ¿Cómo es el plan de vuelta atrás en cada etapa?

Cada etapa tiene su camino de regreso: bajar pct o volver a la política anterior editando el registro TXT de DMARC. Lo ves antes de aprobar el paso.

### ¿Cuánto tarda en aplicarse un cambio de DNS de DMARC?

Depende del TTL del registro y de la caché de cada receptor, de minutos a horas. Bajar el TTL antes de un cambio ayuda a que una vuelta atrás surta efecto más rápido.

### ¿A dónde van los reportes DMARC y quién los puede leer?

A un buzón definido en tu etiqueta rua. Los reportes y la lista de remitentes se tratan como confidenciales, se guardan fuera de repositorios públicos y se borran 30 días después de terminar.

### ¿Escanean mis servidores o sistemas durante el proyecto?

No. El escaneo activo no forma parte del servicio. El trabajo usa registros DNS públicos y los reportes que recibe tu propio dominio.

### ¿Para qué plataformas de correo corriges SPF y DKIM?

Para cada remitente legítimo que aparezca en tus reportes, como Google, Microsoft, Mailchimp o una herramienta de facturación, siempre que la plataforma pueda firmar DKIM.

### ¿Puedo configurar DMARC yo mismo con una herramienta gratuita en vez de contratarte?

Se puede. Lo difícil es encontrar a todos los remitentes y endurecer sin riesgo, que es lo que cubren el plan por etapas y las vueltas atrás. La comparación es tu tiempo frente al precio.

### ¿En qué se diferencia esto de comprar una herramienta de monitoreo DMARC?

Una herramienta muestra reportes. Este servicio además los lee, corrige SPF y DKIM de cada remitente, endurece la política por etapas y envía un informe mensual.

### ¿Y si una herramienta que olvidé está enviando correo con mi dominio?

Para eso sirven las primeras semanas de reportes. Se lista y se corrige o se clasifica como suplantación antes de endurecer la política.

### ¿Qué pasa si aparece un remitente legítimo nuevo después de p=reject?

Su correo podría rechazarse hasta que se alinee. El monitoreo avisa de remitentes nuevos para corregirlos, y la vuelta atrás permite aflojar la política si se afecta algo importante.

### ¿Quién responde si algo sale mal durante el proyecto?

Eso se fija en el documento de alcance escrito que firmas antes de empezar. Si tu empresa lo exige, que lo revise tu abogado.

### ¿Puedo hablar contigo antes de pagar nada?

Sí. Hay una llamada gratuita de 15 minutos sin compromiso, o puedes escribir a jeremy@jeiperdservices.com o por WhatsApp.

### ¿Ofreces el servicio en español además de inglés?

Sí. La página del servicio y el documento de alcance existen en español e inglés.

### ¿Dónde está ubicado el proveedor?

Jeiperd Solutions está en República Dominicana y trabaja en remoto con clientes en español e inglés.

### ¿Qué pasa si mi equipo tarda en aprobar los cambios de DNS?

El plazo se alarga dentro del rango de 2 a 6 semanas. El segundo pago vence al llegar a p=reject o en la semana 6, lo que ocurra primero.

### ¿Un dominio desde el que nunca envío correo también necesita política DMARC?

Mucha gente publica p=reject en dominios estacionados, con un registro SPF vacío, para evitar que los suplanten. Es una opción técnica que se puede ver en tu caso.

### ¿Los subdominios necesitan su propia política DMARC?

Un subdominio hereda la política del dominio principal, salvo que el registro fije otra con la etiqueta sp o que el subdominio publique la suya. Los subdominios que envían correo conviene revisarlos.
