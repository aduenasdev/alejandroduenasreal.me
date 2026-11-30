---
titulo: Lo que aprendí liderando los billetes de un país
descripcion: "Tres años al frente de 6 equipos en la plataforma de billetes de Cuba. Lo que me enseñó sobre liderar un sistema crítico, y dónde metería hoy la IA."
fecha: 2026-12-07
slug: lo-que-aprendi-liderando-los-billetes-de-un-pais
tipo: caso
etiquetas: [liderazgo, sistemas críticos, equipos, migraciones, agentes]
borrador: false
---

Cuando una plataforma vende los billetes de autobús y tren de todo un país, un fallo no es una incidencia en un panel:
es gente en una estación sin poder viajar. De 2021 a 2024 fui Team Leader de Viajando, y lo que más aprendí no tiene que
ver con ningún lenguaje ni con ninguna cola de mensajes. **Lo difícil casi nunca es la tecnología, sino que todos sepan
hacia dónde se va y por qué.**

## El contexto

| Cifra | De dónde sale |
|---|---|
| Más de 45 millones de pasajeros al año | [CV de LinkedIn](https://www.linkedin.com/in/aduenasdev), experiencia en SITRANS |
| 6 equipos y más de 15 personas: desarrollo, QA, soporte, y despliegue e infraestructura | [CV de LinkedIn](https://www.linkedin.com/in/aduenasdev), experiencia en SITRANS |
| De 2014 a 2021, desarrollador de la app Android y de la web; de 2021 a 2024, Team Leader | [Trayectoria](/#trayectoria) |

Mi trabajo era la arquitectura y la dirección técnica, las entregas, los pagos y el antifraude, en coordinación con el
operador y el ministerio. Lo que entregamos en esos años: pagos integrados, controles contra la reventa, colas
automáticas y la app Android migrada de Java a Kotlin sin parar el servicio.

## Cinco cosas que aprendí

Lo que sigue es opinión: no tengo cifras para medirlo, solo los tres años en que lo viví.

### 1. Haber escrito el código ayuda, pero no es el trabajo

Llegué a liderar después de siete años programando esa misma app. Eso me dio algo valioso: sabía qué partes eran
frágiles y cuánto costaba de verdad un cambio. Pero el riesgo es seguir siendo quien lo arregla todo. Con seis equipos,
cada vez que el arreglo dependía de mí, el cuello de botella era yo. El trabajo pasó a ser que otros pudieran decidir
sin preguntarme.

### 2. En un sistema crítico, lo importante se decide antes de escribir código

Los pagos, los controles contra la reventa y las colas no eran funcionalidades más: eran la razón de que la gente se
fiara de la plataforma. Esas decisiones no se pueden dejar a la improvisación del día de un pico de demanda. Se
escriben, se revisan y se prueban antes, con tanto detalle como riesgo tenga el cambio.

### 3. Una migración se hace por partes, o no se hace

Pasar la app de Java a Kotlin sin parar el servicio solo es posible porque los dos lenguajes
[conviven en el mismo proyecto](https://kotlinlang.org/docs/java-interop.html). La lección va más allá de Kotlin: una
migración grande que exige un día de corte es una apuesta; una que avanza pieza a pieza, con el servicio funcionando,
es un plan.

### 4. QA y soporte dentro del equipo, no al final

Cuando soporte y QA están en el mismo equipo que desarrollo, lo que falla en producción llega antes a quien puede
arreglarlo, y vuelve como una prueba nueva. Si están al final de la cadena, cada fallo es una discusión sobre de quién
es la culpa.

### 5. Con varios equipos y organismos de por medio, se escribe

Seis equipos, un operador y un ministerio no comparten una misma cabeza. Lo que no está escrito, cada uno lo recuerda a
su manera. Las decisiones escritas ahorran reuniones y, sobre todo, evitan que dos equipos construyan dos cosas
distintas creyendo que hacen la misma.

## Dónde metería hoy la IA

Entonces no había agentes de código. Si hoy volviera a liderar esa plataforma, esto es lo que haría. Es una propuesta,
no un resultado:

| Tarea | Qué haría un agente | Qué barrera lleva |
|---|---|---|
| La migración de Java a Kotlin | Convertir pieza a pieza y escribir las pruebas de cada una | Un PR por pieza, la misma CI y una persona que revisa |
| Las incidencias de soporte | Agruparlas y proponer la prueba que reproduce cada una | Solo lectura en producción; la prueba entra por PR |
| Las reglas contra la reventa | Revisar cada cambio contra la especificación escrita | La especificación la aprueba una persona; el agente no decide |
| Los pagos | Nada en producción. Pruebas y revisión del código | Ni secretos ni acceso a pagos reales |

Es la misma idea que cuento en [Las mismas barreras para personas y agentes](/blog/mismas-barreras-personas-y-agentes/):
lo que funcionaba con seis equipos de personas es lo que hoy pongo alrededor de los agentes. Reglas escritas, cambios
pequeños, revisión humana y una forma de volver atrás.

Si tu equipo lleva un sistema del que depende mucha gente y quiere sumar agentes sin perder el control,
[hablemos](/#hablemos).
