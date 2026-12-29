---
titulo: "¿Uno o varios agentes? Un mes de mis sesiones, medido"
descripcion: "Anthropic propone juntar los subagentes en un solo agente. Medí un mes de mis sesiones: dos de cada tres no delegaron nada. Para qué y cuánto delegó el resto."
fecha: 2026-12-29
slug: uno-o-varios-agentes
tipo: analisis
serie: Agentes en producción
portada: ../../assets/blog/uno-o-varios-agentes.webp
portadaAlt: "Ilustración isométrica: una figura grande trabaja en una mesa llena de papeles y bloques, sobre una plataforma que ocupa casi toda la escena. A la derecha, unidos por caminos de puntos, tres encargos pequeños: un libro abierto, una lupa con una marca de verificación y una ventana de código con dos bloques."
etiquetas: [agentes, subagentes, multiagente, Claude Code, métricas]
cierre: "¿Tu equipo trabaja con agentes y quiere saber cuándo le compensa delegar?"
borrador: false
---

Este mes la misma pregunta me ha salido en varias conversaciones: ¿uno o varios agentes? Unos montan un equipo entero,
con un agente de QA, otro de seguridad y otro de producto. Otros dicen que con un buen agente, el repositorio y unos
Markdown sobra.

En octubre, Anthropic dio su respuesta. En
[«Building agents: When to fold subagents into your main agent loop»](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
(22 de octubre de 2026) propone revisar cada subagente y, si se puede, convertirlo en una skill (unas instrucciones
que el agente carga solo cuando le hacen falta) o en una herramienta. Según la guía, así puede mejorar la calidad y
bajar el coste y la latencia. Cuenta el caso de un cliente al que el agente único le fue unas dos veces más rápido.

No dice que los subagentes sobren. Los deja para tres casos:

1. cuando el contexto del agente único crece tanto que **se nota en el resultado**, y se puede medir;
2. cuando hay **trabajo en paralelo** que necesita contextos limpios;
3. cuando un solo agente **no sabe elegir herramienta** o sus instrucciones se contradicen.

Aparte, nombra usos que encajan bien en un subagente: líneas de investigación independientes, piezas con una entrada
y una salida claras, y la verificación «de caja negra», un agente que comprueba sin haber hecho el trabajo.

Quería saber cuánto de mi día a día cae en esos casos. Así que medí mis sesiones.

## Lo que ya se sabía

- **Varios agentes gastan mucho más.** En su sistema de investigación, Anthropic midió que un agente gasta unas 4 veces
  los tokens de un chat, y un sistema multiagente, unas 15. Ese sistema sacó un 90,2 % más que un solo agente (Opus 4
  al mando con subagentes Sonnet 4, frente a Opus 4 solo) en su evaluación interna, pero con tareas de investigación
  que se reparten bien. El mismo artículo avisa de que en el código hay
  [menos tareas que se puedan hacer en paralelo](https://www.anthropic.com/engineering/multi-agent-research-system)
  (junio de 2025).
- **Con el mismo presupuesto, uno basta.** Un estudio de abril de 2026 da a uno y a varios agentes los mismos tokens de
  razonamiento: en preguntas de varios saltos, el agente único
  [iguala o supera al sistema multiagente](https://arxiv.org/abs/2604.02460). Varios agentes solo se ponen a su altura
  cuando el agente único aprovecha mal su contexto o cuando se gasta más.

Las dos fuentes apuntan a lo mismo: el segundo agente se paga, y compensa en casos concretos.

## Qué medí

Todas mis sesiones de Claude Code que empezaron del 21 de noviembre al 20 de diciembre de 2026, salvo las de carpetas
temporales y de pruebas: **97 sesiones de trabajo real** (webs, aplicaciones, revisiones, documentación y búsqueda de
información).

- **Sesión que delega:** la que lanzó al menos un subagente.
- **Tokens:** la suma de entrada, caché y salida de cada respuesta, según el campo `usage` de las transcripciones.
- **Finalidad:** la saco del tipo de subagente y de la descripción del encargo. Es mi clasificación, con reglas que
  están en el script.

El [script que lo mide](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/scripts/medir-delegaciones.py)
y los [datos](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/docs/blog/datos/delegaciones-2026-12.json),
una fila por sesión y otra por subagente, sin rutas, encargos ni contenido, están en el repositorio de esta web. El
script lee las transcripciones de Claude Code del equipo donde se ejecuta, así que sirve para medir las tuyas, no para
repetir las mías. Medí el 21 de diciembre, y las transcripciones más antiguas ya no están en mi equipo. Con los datos publicados se pueden recalcular todas las cifras de la nota.

Es el mismo tipo de medida que [«Lo que vuelve de un subagente»](/blog/lo-que-vuelve-de-un-subagente/), sobre otro
mes que se solapa una semana con aquel.

## Lo que salió

**66 de las 97 sesiones (el 68 %) no delegaron nada.** Un solo agente, de principio a fin.

<figure class="grafico">
<figcaption>Las 97 sesiones de Claude Code del 21 de noviembre al 20 de diciembre de 2026. Cada barra es su parte del total.</figcaption>
<dl>
  <div class="destacada"><dt>Sin ningún subagente</dt><dd><span class="pista"><span class="barra" style="width: 68%"></span></span><span class="cifra">66 · 68&nbsp;%</span></dd></div>
  <div><dt>Con uno o más subagentes</dt><dd><span class="pista"><span class="barra" style="width: 32%"></span></span><span class="cifra">31 · 32&nbsp;%</span></dd></div>
</dl>
</figure>

Las otras 31 lanzaron 118 subagentes. La mitad lanzó uno solo (16 de 31), y el máximo fue 18.

En tokens procesados, los subagentes fueron el **7,1 %** del total del mes. No es el 7,1 % del coste: casi todo son
lecturas de caché, que se cobran mucho más baratas, y cada modelo tiene su precio. Sin las lecturas de caché, los
subagentes suben al 24,4 %. En tokens de salida, lo que escriben los modelos, el 18,6 %.

Las sesiones largas delegan más. Entre la cuarta parte con más tokens en la conversación principal, delegaron 13 de
24; en el resto, 18 de 73. No sé si delegan porque son largas o si son largas por lo que delegan.

| Para qué delegué | Subagentes | Parte de los tokens delegados | Modelo |
|---|---|---|---|
| Leer páginas web y documentación | 55 | 4,0 % | Haiku, el pequeño, en los 55 |
| Verificar: revisar una rama, repasar una aplicación por partes, evaluar un texto a ciegas | 31 | 14,1 % | Opus en 19, Sonnet en 12 |
| Investigar o redactar algo aparte | 21 | 9,9 % | Opus en 17, Sonnet en 4 |
| Implementar partes independientes | 11 | 72,0 % | Opus, y 3 forks que heredan la conversación |
| **Total** | **118** | **100 %** (el 7,1 % de los tokens del mes) | |

## Para qué delegué, y qué dice la guía

Tres de mis cuatro finalidades tienen su sitio en la guía, aunque no las elegí con ella delante:

- **Leer fuera para no llenar el contexto.** Es casi la mitad de los subagentes (55 de 118) y solo el 4 % de sus
  tokens, porque son encargos cortos. Y van con Haiku, el modelo pequeño, que cobra menos por token: leer y resumir una
  página no necesita el grande. Aquí decide tanto la herramienta como yo: Claude Code lee las webs con un subagente
  propio que va con Haiku. Se parece a su caso del contexto que crece, solo que yo delego antes de que se note, sin
  medirlo.
- **Verificar con alguien que no hizo el trabajo.** Es su verificación «de caja negra». En el repositorio donde lo
  tengo definido, las ramas las revisa antes del PR un subagente `revisor` con Sonnet, que no escribió el código y
  empieza sin la conversación. Es el único agente con un papel fijo; el resto son encargos sueltos. Al evaluar un
  texto, lo mismo: varios lectores a ciegas, cada uno sin ver lo que dijeron los otros. En
  [Un arreglo tiene que decir qué arregla](/blog/un-arreglo-dice-que-arregla/), un revisor sin el contexto de quien
  escribió el código encontró 11 de los 16 fallos que hubo que arreglar en un repositorio.
- **Implementar partes que no se tocan.** Se parece a su caso del paralelo, y es lo más caro: 11 subagentes, el 72 % de los tokens
  delegados, y todo en tres días: tres forks el 27 de noviembre, siete subagentes el 30 y uno el 2 de diciembre. Uno solo se llevó el 27&nbsp;% de todo lo delegado. El script no mide si de verdad corrieron a la vez.

La cuarta, investigar o redactar algo aparte, se parece a sus «líneas de investigación independientes». De su tercer
caso, un agente que no sabe elegir herramienta, no tengo ninguno.

Lo que no hago: un equipo de agentes con roles que trabajan siempre juntos, uno de QA, otro de seguridad. Cada
subagente es un encargo con su entrada y su salida claras, y vuelve con un informe. Las decisiones se quedan en la
conversación principal.

## Cómo lo decido ahora

La regla 1 es de la guía. La 4 parte de ella, que pide piezas separadas y con interfaces claras. La 2 y la 3 salen de lo
que hago. No he medido si con ellas sale mejor.

1. **Por defecto, un agente.** Con reglas, skills y las herramientas que hacen falta, no más.
2. **La lectura larga o de fuera va a un subagente** con el modelo pequeño, y le pido el informe con forma y tamaño.
3. **Delego la verificación siempre que el cambio importa.** Quien revisa no puede ser quien escribió: es la misma
   barrera que pongo a las personas ([Las mismas barreras para personas y
   agentes](/blog/mismas-barreras-personas-y-agentes/)). Cuando puedo, uso otro modelo; es una preferencia, no algo
   que haya medido.
4. **El paralelo, solo si las partes no se tocan.** Si dos partes comparten ficheros o decisiones, las hace un solo
   agente, una detrás de otra.

## Límites de estos datos

- **Una persona, una herramienta y un mes.** Mis proyectos y mi forma de trabajar, no un experimento.
- **Sin comparación.** No repetí ninguna tarea con y sin subagentes, que es justo lo que pide la guía antes de quitar
  uno. Las cifras dicen cuándo delegué y cuántos tokens se llevó, no si acerté.
- **La finalidad es mía.** La saqué de la descripción de cada encargo con reglas sencillas. «Investigar o redactar» es
  lo que no encaja en las otras reglas, así que puede llevar trabajo de otro tipo. Los tres forks los cuento como
  implementación por su tipo, sin mirar el encargo.
- **La guía habla de otro terreno.** Está pensada para agentes de empresa; yo la aplico a mi forma de programar.
- **Tokens, no euros.** El precio cambia con el modelo y con cuánto es caché, y no lo he calculado.
