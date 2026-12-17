---
titulo: "La calidad no la pone el bucle: 812 comprobaciones de un agente, medidas"
descripcion: "Un agente para cuando deja de pedir herramientas, no cuando el trabajo está bien. Medí qué comprueba el arnés que le pongo alrededor y por dónde se escapa."
fecha: 2026-12-07
actualizada: 2026-12-17
slug: la-calidad-no-la-pone-el-bucle
tipo: analisis
serie: Agentes en producción
portada: ../../assets/blog/la-calidad-no-la-pone-el-bucle.webp
portadaAlt: "Ilustración isométrica: una figura camina en un bucle en el centro, rodeada por tres murallas con una puerta cada una, y una hoja de trabajo sale por las tres puertas."
etiquetas: [agentes, calidad, tests, hooks, Claude Code]
cierre: "¿Tu equipo trabaja con agentes y quiere saber qué comprueba de verdad su arnés?"
borrador: false
---

El bucle de un agente de código es corto: pide una herramienta, recibe el resultado y vuelve a empezar, hasta que deja
de pedir. Ese final dice que **el agente ha terminado**, no que el trabajo esté bien. Lo que decide la calidad es lo que
hay alrededor del bucle: el arnés. Las instrucciones, los permisos, los hooks, los tests, la CI y la revisión.

En [Quién para a un agente](/blog/quien-para-a-un-agente/) medí que el 87 % de mis tareas las cierra el propio agente.
Esta vez quise ver la otra cara: qué comprueba de verdad mi arnés antes de que ese «hecho» llegue a ningún sitio.

## Qué medí

Mis sesiones de Claude Code del 7 de noviembre al 6 de diciembre de 2026: **84 sesiones y 1.501 tareas**. Cuento
como tarea cada mensaje mío y todo lo que hace el agente hasta el siguiente. Solo 159 de esas tareas (el 10,6 %)
cambiaron código, y son la base de los porcentajes por tarea. Cuento como **comprobación** cada orden que ejecuta
tests, lint, tipos, build o validación de especificaciones: `npm test`, `npx tsc`, `pytest`, `openspec validate` y
parecidas.

El [script que lo mide](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/scripts/medir-comprobaciones.py)
y los [datos](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/docs/blog/datos/comprobaciones-2026-12.json)
están en el repositorio de esta web: una fila por sesión, solo con recuentos, sin rutas, sin órdenes y sin contenido.

## Lo que salió

| Medida | Valor |
|---|---|
| Comprobaciones ejecutadas | 812 |
| De ellas, mutantes: el arreglo deshecho a propósito para ver fallar el test | 38 |
| Del resto (774), con un filtro detrás (`\| tail`, `\| grep`, `\| head`…) | 603 (78 %) |
| Con filtro y sin nada que conserve el código de salida | 440 (57 %) |
| Fallos que dio el código de salida | 11 |
| Fallos que solo estaban en el texto de la salida | 40 |
| Tareas que cambiaron código | 159 |
| De ellas, con una comprobación después del último cambio | 80 (50 %) |

Tres cosas me llamaron la atención.

### 1. Casi todos los fallos llegaron por el texto, no por el código

De los 51 fallos que vi, **40 solo estaban en el texto**. La orden era `npm test | tail -20`: el código de salida que
devuelve es el de `tail`, que siempre sale bien. El agente leyó el texto y los arregló, porque leer es lo que mejor
hace. Pero para cualquier cosa automática que mire el resultado, un hook, un script o un simple `&&`, esas 40
comprobaciones estaban en verde.

Me pasó una vez: un commit con el lint en rojo, porque la orden era `npm run check | grep error && git commit`. El
`&&` vio el código del `grep`, no el del check. Desde entonces la regla en mis proyectos es que **la verificación se
mira por su código de salida, no por su salida**:

```sh
npm run check > check.log 2>&1; echo "salida: $?"
```

### 2. La mitad de las tareas con código se cerraron sin comprobar el último cambio

En 79 de las 159 tareas que cambiaron código, no hubo ninguna comprobación después del último cambio. No todas son un
problema: a veces la comprobación va en la tarea siguiente, y la CI pasa igual antes de fusionar. Pero en esas 79 el
«hecho» del agente era, otra vez, una opinión.

Claude Code permite [ejecutar órdenes propias en momentos fijos](https://code.claude.com/docs/en/hooks), también
cuando el agente va a terminar. Un hook ahí que pase la comprobación si se tocó código convierte esa opinión en un
dato, y no depende de que el agente se acuerde.

### 3. Un test que no falla con el arreglo deshecho no prueba nada

Las 38 comprobaciones mutantes son la parte del arnés que más me ha enseñado. En un proyecto con datos sensibles, la
regla es que un arreglo de seguridad no se da por bueno con un test que busca un texto en el código fuente: ese test
sigue pasando aunque se deshaga el arreglo, si el texto sigue ahí. Así que el agente guarda una copia del fichero,
deshace el arreglo, pasa el test, **comprueba que falla** y restaura la copia. Es barato y separa un test que vigila
de uno que decora.

## El arnés, por capas

Ordenado de más blando a más duro. Cada capa tapa algo que la anterior deja pasar.

| Capa | Quién la hace cumplir | Qué se escapa si falta |
|---|---|---|
| Instrucciones (`AGENTS.md`) | El agente, si las lee | Todo: son una petición |
| Permisos | La herramienta | Otra orden que haga lo mismo |
| Hooks (antes de cada acción, al terminar, en el commit) | El sistema, siempre | Lo que nadie mira |
| Comprobación leída por su código de salida | La orden | El fallo escondido tras un filtro |
| Mutante | El test | El test que pasa con todo |
| CI obligatoria y `main` solo con PR | GitHub | Lo que se hizo fuera de la sesión |
| Revisión en otra sesión | Yo | Lo que solo «parece» bien |

Las dos últimas las cuento en [Las mismas barreras para personas y agentes](/blog/mismas-barreras-personas-y-agentes/).

## Lo que cambio con esto

1. **Ninguna comprobación sin su código de salida.** Si hace falta recortar la salida, se guarda en un fichero y se
   imprime el código aparte.
2. **Un hook al terminar** que pase la comprobación del proyecto cuando la tarea ha tocado código.
3. **Mutante obligatorio** en los tests de seguridad y de datos sensibles, no solo cuando me acuerdo.

## Límites de estos datos

- **Es una persona y un mes.** Mis proyectos son webs en TypeScript y servicios en Python; otro trabajo daría otras
  cifras.
- **La clasificación es automática y mira la orden.** Un filtro sin código de salida no siempre es un error: el agente
  lee el texto. El problema es lo que viene después si algo automático confía en ese verde.
- **Los fallos en el texto se detectan por patrones** (`# fail 1`, `2 failed`, `error TS`…). Revisé a mano 32 de
  esos casos y afiné un patrón que contaba avisos del lint como errores; puede quedar alguno que no reconozca.
- **«Después del último cambio» mira solo la misma tarea.** La CI no se cuenta.
- **Un mutante se reconoce por la copia `.bak`** que guarda el agente antes de romper el fichero.
- **Aparté las sesiones de prueba** de mis propias reglas, que no eran trabajo.
- **Solo cuentan las sesiones principales**, no los subagentes, que medí en
  [Lo que vuelve de un subagente](/blog/lo-que-vuelve-de-un-subagente/).
