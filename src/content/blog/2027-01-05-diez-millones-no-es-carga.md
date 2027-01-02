---
titulo: "10 millones de usuarios no es una métrica de carga"
descripcion: "10 millones de registrados pueden cargar casi lo mismo que 5.000 empleados a las nueve. Qué medir y qué fallo justifica cada pieza de arquitectura."
fecha: 2027-01-05
slug: diez-millones-no-es-carga
tipo: guia
portada: ../../assets/blog/diez-millones-no-es-carga.webp
portadaAlt: "Ilustración isométrica: una multitud de figuras grises, quietas y en filas, llena el suelo de la escena; solo tres figuras verdes avanzan por un camino de puntos hacia un único servidor."
etiquetas: [arquitectura, rendimiento, escalabilidad, DevOps, liderazgo técnico]
cierre: "¿Tu equipo está a punto de añadir una pieza y no tiene claro qué fallo arregla?"
borrador: false
---

«Tiene que aguantar 10 millones de usuarios» suena a requisito, pero no dice casi nada de la carga. Falta saber cuántos
entran, cuándo y qué hacen al entrar.

Estos son tres sistemas inventados, con los supuestos a la vista:

| Sistema | Supuestos | Pico |
|---|---|---|
| 10 millones de registrados | Entran una vez al mes, con 30 peticiones por visita; el pico es 5 veces la media | **579 peticiones/s** |
| 5.000 empleados | Abren la herramienta entre las 9:00 y las 9:05, con 30 peticiones cada uno | **500 peticiones/s** |
| 100.000 personas comprando a la vez | Una petición cada 10 segundos por persona | **10.000 peticiones/s** |

Los 10 millones de registrados y los 5.000 empleados cargan casi lo mismo. El tercer sistema tiene cien veces menos
usuarios que el primero y carga 17 veces más.

Con otros supuestos salen otros números, y de eso se trata: los supuestos son el requisito. El número de usuarios, solo,
no lo es.

## Con cifras reales pasa igual

Fui Team Leader de una plataforma nacional de billetes con más de 45 millones de pasajeros al año. Repartidos por igual,
son 1,4 pasajeros por segundo. La cifra anual impresiona y la media tranquiliza, pero ninguna de las dos sirve para
dimensionar nada: hace falta la hora punta.

Otro caso, este público. En 2016, Stack Overflow
[contó 209 millones de peticiones HTTP en un día](https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/),
unas 2.400 por segundo de media. En su lista de máquinas había 11 servidores web y 4 de base de datos, además de los de
caché, búsqueda y balanceo. No era un sistema simple, pero tampoco lo que uno dibuja al oír esa cifra.

## Qué preguntaría antes de dibujar

1. **Cuántas peticiones por segundo hay en el peor minuto.** La media del día esconde justo lo que tumba el sistema.
2. **Qué cuesta cada petición.** Google avisa en su
   [libro de SRE](https://sre.google/sre-book/handling-overload/) de que las peticiones por segundo también engañan,
   porque unas cuestan mucho más que otras. Recomienda medir la capacidad en recursos, como la CPU.
3. **Cuánto se lee y cuánto se escribe.** Las lecturas se pueden copiar y repartir. Las escrituras, mucho menos.
4. **Qué pasa cuando una dependencia tarda 30 segundos en contestar.** Es la que más se olvida, y va aparte más abajo.
5. **Cuánto cuesta estar caído una hora.** Sin ese dato no se puede decidir cuánta redundancia compensa.

## Por qué todo va bien hasta que deja de ir

Un servidor no se degrada poco a poco. En el [modelo de cola más sencillo](https://en.wikipedia.org/wiki/M/M/1_queue),
con un solo servidor y llegadas al azar, una petición que tarda 100 ms con el sistema vacío tarda esto de media:

| Ocupación | Tiempo medio de respuesta |
|---|---|
| 50 % | 200 ms |
| 80 % | 500 ms |
| 90 % | 1 s |
| 95 % | 2 s |

Del 90 al 95 % de ocupación, la espera se duplica. Un sistema real tiene más de un hilo y otra curva, pero la forma se
parece. Por eso la alarma se pone en la ocupación y en los tiempos de respuesta más lentos, antes de que se queje nadie.

## Cada pieza, por un fallo medido

Esta es la tabla que usaría en lugar de la de «hasta mil usuarios, hasta un millón». El punto de partida es un servidor y
una base de datos, con índices y un pool de conexiones bien puesto.

| Lo que se mide | Antes de añadir nada | La pieza | Lo que cobra |
|---|---|---|---|
| La CPU del servidor, al límite en el pico | Buscar la petición cara; una máquina mayor | Más instancias y un balanceador | La sesión ya no puede vivir en la memoria de un servidor |
| La base de datos repite las mismas lecturas | Índices y consultas | Caché; CDN para los estáticos | Datos viejos, y un golpe a la base de datos si la caché cae |
| La base de datos no da abasto leyendo | Separar los informes del resto | Réplicas de lectura | Retraso: guardas tu dirección y lees la antigua |
| El usuario espera al correo o a la factura | Quitar lo que no haga falta en ese momento | Cola de mensajes | Mensajes repetidos: el trabajo tiene que ser idempotente |
| Una dependencia lenta arrastra al resto | Un tiempo máximo de espera corto | Cortacircuitos (*circuit breaker*) | Hay que decidir qué se le dice al usuario mientras |
| Las escrituras superan a la base de datos principal | Archivar lo viejo; una máquina mayor | Partir los datos (*sharding*) | Consultas entre particiones, y repartir otra vez si la clave era mala |

Lo que cobra cada pieza está documentado por quien la ofrece o la usa. PostgreSQL dice que los datos de una réplica
[tardan un tiempo en llegar](https://www.postgresql.org/docs/current/hot-standby.html). Amazon avisa de que una cola
estándar [puede entregar un mensaje más de una vez](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html)
y cuenta cómo un servicio [acaba dependiendo de su caché](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/)
sin haberlo decidido.

El orden de las filas no es un plan. Si lo único que falla es el correo que bloquea la compra, la cola va primero y las
réplicas quizá no lleguen nunca.

## La dependencia que tarda 30 segundos

Un servidor Tomcat atiende por defecto
[200 peticiones a la vez](https://tomcat.apache.org/tomcat-11.0-doc/config/http.html), una por hilo. Si cada una tarda
100 ms, caben hasta 2.000 por segundo.

Ahora un proveedor externo se queda colgado y cada petición espera 30 segundos. Los mismos 200 hilos dan para **menos de
7 por segundo**. No ha entrado ni un usuario más y la CPU está casi parada, pero el sistema está caído.

Más servidores apenas lo mejoran. Lo arregla un tiempo máximo de espera corto y, si el fallo se repite, dejar de llamar
un rato. Y reintentar con cuidado: si la llamada cobra o crea algo,
[no es seguro repetirla](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) a menos que
sea idempotente.

## Lo que pediría en la revisión

Antes de aprobar una pieza nueva, tres líneas en el PR:

```text
Fallo: qué se ha medido, cuándo y con qué carga.
Alternativa barata: qué se probó antes y por qué no bastó.
Precio: qué fallo nuevo trae esta pieza y quién lo va a vigilar.
```

Si la primera línea es «porque vamos a crecer», falta una prueba de carga. El libro de SRE recomienda
[cargar cada componente hasta que se rompa](https://sre.google/sre-book/addressing-cascading-failures/): así se sabe qué
falla primero y cuánto margen queda.

Hay excepciones. Las copias de seguridad, los tiempos máximos de espera y las operaciones idempotentes se ponen desde el
primer día, porque añadirlas después del fallo sale caro. Y si hay una fecha de mucho tráfico en el calendario, se
prepara antes, con la misma prueba de carga.

## Límites de esta guía

- **Los tres sistemas del principio son ejemplos**, no mediciones. Sirven para comparar, no para dimensionar el tuyo.
- **La tabla de piezas es mi criterio**, apoyado en la documentación enlazada. No hay un umbral universal de usuarios ni
  de peticiones para ninguna de ellas.
- **El cálculo de los 200 hilos** es para un servidor con un hilo por petición. Con hilos virtuales o código asíncrono el
  límite cambia de sitio: las conexiones, la memoria o el propio proveedor.
