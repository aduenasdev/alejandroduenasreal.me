---
titulo: "Cuánta especificación necesita cada cambio: un semáforo, aplicado hacia atrás a 50 PR"
descripcion: "Pasé por un semáforo de cuatro niveles los 50 PR de un mes de esta web, hechos con agentes y OpenSpec: qué sobró, qué faltó y dónde falló la regla."
fecha: 2026-12-21
slug: semaforo-de-especificacion
tipo: analisis
serie: Agentes en producción
portada: ../../assets/blog/semaforo-de-especificacion.webp
portadaAlt: "Ilustración isométrica: una cinta de cajas pasa junto a un semáforo de cuatro luces y se abre en cuatro carriles que luego vuelven a unirse. Por el primero pasan muchas cajas pequeñas bajo un arco libre; en el segundo, cada caja recibe una ficha; en el tercero, un taco de hojas; en el cuarto se detienen ante una barrera a rayas junto a una persona que revisa un plano."
etiquetas: [OpenSpec, especificación, agentes, revisión, CI, liderazgo técnico]
cierre: "¿Tu equipo trabaja con agentes y especifica todo por costumbre o nada por prisa?"
borrador: false
---

Con agentes, escribir código es barato. Lo caro es saber qué hay que escribir y comprobar que se hizo. Por eso
escribir antes una especificación, lo que se llama desarrollo guiado por especificaciones, ha pasado de idea a
herramienta en un año.

El problema que veo como tech lead no es si especificar, sino cuánto. Las críticas ya están escritas:

- Birgitta Böckeler probó tres herramientas en
  [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (octubre de 2025). Con una,
  un bug pequeño se convirtió en 4 historias de usuario con 16 criterios de aceptación. Con otra, le tocó revisar
  tantos ficheros Markdown que prefería revisar el código. Su conclusión: ningún flujo único sirve para todos los
  tamaños de cambio.
- Thoughtworks lo dejó en «Assess» en su
  [Technology Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development) (noviembre de 2025), y
  avisa de que hay herramientas que generan especificaciones largas y difíciles de revisar.

Si un equipo especifica todo, se cansa y deja de leer lo que escribe. Si no especifica nada, el agente rellena los
huecos a su manera. Hace falta una regla de cuánto, y que no dependa de la buena voluntad.

## El semáforo

Ya conté los cuatro niveles por encima en [Las mismas barreras para personas y
agentes](/blog/mismas-barreras-personas-y-agentes/). La idea es que el mínimo lo calcule la CI (las comprobaciones
automáticas de cada PR) a partir de los ficheros y las líneas que toca el PR (el diff). Se puede declarar más nivel, nunca menos.

| Nivel | Cuándo | Qué lleva |
|---|---|---|
| 0 · nada | Documentación, formato, dependencias o hasta 20 líneas de código | Nada |
| 1 · ficha | De 21 a 300 líneas de código, en 10 ficheros o menos | Una ficha en el PR: el problema y cómo se comprueba |
| 2 · especificación | Más de 300 líneas o de 10 ficheros de código | Un cambio de OpenSpec, validado antes de programar y archivado al fusionar |
| 3 · zona roja | Datos, seguridad, pagos, infraestructura, CI | Lo del nivel 2, más un diseño con alternativas y plan de reversión, aprobado antes de programar |

Al contar líneas, el comprobador deja fuera la propia especificación (OpenSpec), el Markdown, la documentación, los
lockfiles y las pruebas. Si contara la especificación, escribir más subiría el nivel que decide cuánta hay que escribir.

La ficha de nivel 1 no es otro documento: son unas líneas en la descripción del propio PR. Así habría quedado la de
un cambio real de esta web, el que quitó el tope de una nota por semana (#26):

```text
Nivel de especificación: 1
Problema: el build falla si dos notas caen en la misma semana, aunque las dos estén listas.
CUANDO hay dos notas con fechas de la misma semana y slugs distintos,
ENTONCES el build publica las dos.
CUANDO dos notas comparten slug,
ENTONCES el build falla y dice cuál.
```

Para el nivel 2 uso [OpenSpec](https://github.com/Fission-AI/OpenSpec), porque es ligero, vive en el repositorio y
separa lo que el sistema hace hoy de los cambios propuestos. Al archivar un cambio, su especificación pasa a formar
parte de la vigente: no se escribe y se tira.

Antes de activar el comprobador en la CI o proponérselo a un equipo, lo pasé hacia atrás por el primer mes de esta
web: un sitio estático, con mucho contenido y poco código, donde hasta ahora todo cambio pasaba por OpenSpec, sin
niveles.

## Qué medí

Los PR fusionados del [repositorio de esta web](https://github.com/aduenasdev/alejandroduenasreal.me) del 21 de
noviembre al 17 de diciembre de 2026: 55 en total. Quité los 5 primeros que solo archivaban cambios ya publicados, y
quedan **50 PR de cambios**. Casi todo el código lo escribió un agente; los reviso y los fusiono yo, como se ve en
[Cómo se hace](/como-se-hace/).

A cada PR le apliqué la política por defecto del semáforo y lo comparé con lo que hice de verdad. 49 de los 50
llevaron su propio cambio de OpenSpec, con propuesta y tareas; el que falta solo publicó el borrador de la primera
nota. 25 llevaron además requisitos y escenarios.

Un detalle de medida: el PR #7 salió de una pila de ramas y GitHub le atribuye el diff de todas. Lo medí por su diff
propio.

El [script que lo mide](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/scripts/medir-semaforo.py) y
[una fila por PR](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/docs/blog/datos/semaforo-web-2026-12.json)
están en el repositorio de esta web. Los PR son públicos: cualquiera puede repetirlo con `gh`.

## Lo que salió

<figure class="grafico">
<figcaption>Nivel mínimo que pedía el semáforo en los 50 PR del mes, y cuántos de nivel 0 o 1 llevaron igualmente requisitos de OpenSpec.</figcaption>
<dl>
  <div><dt>Nivel 0: nada</dt><dd><span class="pista"><span class="barra" style="width: 56%"></span></span><span class="cifra">28 · 56&nbsp;%</span></dd></div>
  <div><dt>Nivel 1: una ficha en el PR</dt><dd><span class="pista"><span class="barra" style="width: 24%"></span></span><span class="cifra">12 · 24&nbsp;%</span></dd></div>
  <div><dt>Nivel 2: un cambio de OpenSpec</dt><dd><span class="pista"><span class="barra" style="width: 12%"></span></span><span class="cifra">6 · 12&nbsp;%</span></dd></div>
  <div><dt>Nivel 3: zona roja (tocaban la CI)</dt><dd><span class="pista"><span class="barra" style="width: 8%"></span></span><span class="cifra">4 · 8&nbsp;%</span></dd></div>
  <div class="destacada"><dt>Nivel 0 o 1, y aun así con requisitos y escenarios de OpenSpec</dt><dd><span class="pista"><span class="barra" style="width: 34%"></span></span><span class="cifra">17 · 34&nbsp;%</span></dd></div>
</dl>
</figure>

| Nivel mínimo del semáforo | PR | Con requisitos y escenarios | Solo propuesta y tareas | Sin cambio propio |
|---|---|---|---|---|
| 0 · nada | 28 | 9 | 18 | 1 |
| 1 · ficha | 12 | 8 | 4 | 0 |
| 2 · especificación | 6 | 4 | 2 | 0 |
| 3 · zona roja | 4 | 4 | 0 | 0 |
| **Total** | **50** | **25** | **24** | **1** |

**40 de los 50 cambios (el 80 %) no necesitaban más que una ficha en el PR.** Salvo uno, los hice todos con un
cambio de OpenSpec. En 17 escribí además requisitos y escenarios en OpenSpec que el semáforo por defecto no pedía: en
el nivel 0 no pide nada, y en el 1 basta la ficha. Por ejemplo, cambiar el título de un capítulo (#39) o añadir los
iconos para los buscadores (#18). Fueron 330 líneas de requisitos y escenarios, una mediana de 14 por PR: poco texto,
pero cada línea hay que escribirla, leerla al revisar y mantenerla. El tiempo que costó no lo tengo medido.

**Faltó en 2.** Dos PR de nivel 2 entraron sin requisitos: el primero de todos, que montaba el proyecto, y la nota
[Un arreglo tiene que decir qué arregla](/blog/un-arreglo-dice-que-arregla/), que traía dos scripts, el de la medida
y el de su portada, con 411 líneas entre los dos.

**La zona roja, a medias.** Los 4 PR de nivel 3 tocaban la CI y los 4 llevaron requisitos y escenarios. Solo uno
incluyó un diseño con alternativas y plan de reversión, y en ninguno quedó escrita una aprobación del diseño antes de
programar: los aprobé todos al revisar y fusionar el PR.

## Dónde falló el semáforo

La política por defecto y el recuento de líneas por fichero dejaron tres huecos. Uno es de no haber ajustado aún las
rutas de esta web; los otros dos, de que contar líneas no dice qué cambia dentro de un fichero:

1. **La analítica de visitas salió nivel 0.** De las 49 líneas del PR, 47 eran de OpenSpec. El cambio real fue una
   sola línea en las cabeceras de seguridad, para dejar pasar la analítica. Para una persona es privacidad y
   seguridad; para la política por defecto, que no conoce ese fichero, un cambio mínimo.
2. **Subir Astro a la versión 7 salió nivel 0.** Eran más de 8.000 líneas, casi todas del lockfile, el fichero que
   fija las versiones exactas de las dependencias. La regla lo trata como dependencias, pero una versión mayor del
   framework no es «nada».
3. **Las notas del blog salen nivel 0 porque son Markdown.** En esta web, el Markdown es el producto, y una nota con
   cifras necesita que alguien compruebe las cifras.

## Lo que cambiaría

- **La zona roja se escribe por repositorio.** La política por defecto sirve para un servicio con base de datos. En una
  web, la zona roja también son las cabeceras de seguridad, la analítica y lo que recoge datos.
- **Una versión mayor de una dependencia sube a nivel 2**, aunque sean solo líneas del lockfile.
- **Nivel 1 por defecto para el contenido con cifras**, con una ficha que diga de dónde sale cada número.
- **Los scripts puntuales, aparte.** Un script de medida o de portada de una nota no tiene el riesgo del código de la
  web: mientras no corra en la CI, le basta la ficha.
- **En la zona roja, el diseño antes del código.** Aprobar al fusionar llega tarde: para entonces el agente ya ha
  elegido la solución.
- **Dejar de especificar por costumbre.** Para cambiar un texto sin cifras basta la descripción normal del PR (nivel
  0), y para un ajuste pequeño de código basta la ficha (nivel 1).

## Lo que hace el tech lead aquí

El semáforo no decide por el equipo: pone un suelo automático. Cualquiera puede declarar más nivel cuando un cambio de
dos líneas tiene riesgo de negocio; nadie puede declarar menos.

En un equipo, las rutas de la zona roja llevan además responsables fijos (CODEOWNERS), y el fichero donde se escribe la
política es zona roja: ni un agente ni alguien con prisa bajan el listón sin que lo revise su responsable. Son las
mismas barreras para personas y agentes.

Y cuando la regla se equivoca, como aquí con Astro 7 o con la analítica, no se discute en cada PR: el tech lead
ajusta la política en su propio PR, y desde ese momento la CI la aplica a todos por igual.

Falta una salida de emergencia, o el primer incidente se lleva la política por delante. Un arreglo urgente en la zona
roja, un viernes por la noche, no puede esperar a un diseño aprobado. Yo lo dejaría así: entra con «urgente» en el
título, lo aprueba quien esté de guardia, el PR explica por qué no esperó, y el diseño y la especificación llegan en
otro PR en los dos días laborables siguientes. En esta web ya existe la primera parte: solo un arreglo urgente de
producción, con «urgente» en el título, se fusiona sin esperar a otra sesión.

## Límites de estos datos

- **Un repositorio, una persona y un mes.** Una web con poco código y mucho contenido; en un servicio con base de
  datos, el reparto de niveles sería otro.
- **El nivel es el de la política por defecto.** Con la zona roja ajustada a esta web, algunos PR subirían de nivel.
- **No mide si la especificación sirvió.** Dice cuánta se escribió frente a cuánta pedía la regla, no cuántos errores
  evitó.
- **Uno de los 17 solo corregía otra especificación** (#56): no cambió la web, pero en OpenSpec corregir lo vigente
  también pasa por un cambio con requisitos.
