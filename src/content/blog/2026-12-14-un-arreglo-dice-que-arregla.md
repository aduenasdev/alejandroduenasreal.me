---
titulo: "Un arreglo tiene que decir qué arregla: 346 PR de agentes, medidos"
descripcion: "En el repositorio con número en cada PR (92), la cuenta fácil dice que hubo que arreglar el 75 % de los PR de mis agentes; leyendo los arreglos, el 17 %."
fecha: 2026-12-14
actualizada: 2026-12-17
slug: un-arreglo-dice-que-arregla
tipo: analisis
serie: Agentes en producción
portada: ../../assets/blog/un-arreglo-dice-que-arregla.webp
portadaAlt: "Ilustración isométrica: una rejilla de losas grises; cuatro losas verdes están unidas por un arco verde a la única losa que arreglan, que lleva su misma marca, y por hilos grises de puntos a las vecinas que solo comparten ficheros."
etiquetas: [agentes, calidad, métricas, pull requests, Claude Code]
cierre: "¿Tu equipo trabaja con agentes y quiere saber cuánto de lo que fusiona vuelve?"
borrador: false
---

Con un equipo de personas hay una pregunta clásica: **de lo que se fusiona, cuánto hay que arreglar después**. Con
agentes la pregunta pesa más, porque abren PR más deprisa de lo que nadie los lee con calma. Quise responderla con mis
propios repositorios, y lo primero que aprendí es que la respuesta depende de cómo cuentes.

## Mi flujo, en corto

Cada cambio empieza con una especificación que lleva número, por ejemplo `0124f`. El agente trabaja en su rama y abre
un PR con ese número en el título: `feat(0124f): reportes en CSV`. Otro agente, que no escribió el código, lo revisa, y
yo fusiono. Si después algo falla, el arreglo lleva el mismo número: `fix(0124f): …`.

Ese último detalle parecía de orden. Resultó ser lo único que deja medir.

## Qué medí

Los PR de agentes fusionados del 1 de octubre al 2 de diciembre de 2026 en cinco repositorios: esta web, un producto
que hago con otro desarrollador, una aplicación clínica en la que trabajé y dos proyectos ya cerrados. Son **386 PR**;
**346** tocaron código. Cuento los que abrí yo: en estos repositorios el código lo escribe un agente (Claude Code) y yo
reviso y fusiono. Los PR del otro desarrollador no entran.

Conté de dos maneras si un PR «necesitó un arreglo» en los siete días siguientes:

- **La cuenta fácil:** se fusionó otro PR de arreglo (`fix`, «arregla», «corrige»…) que toca alguno de sus ficheros de
  código. Es la que sale sola de GitHub.
- **La cuenta buena:** el arreglo **nombra** al PR original, por su número, su ticket o el número de su especificación.
  Y después leí cada arreglo para ver si de verdad corregía un fallo de ese PR.

El [script](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/scripts/medir-arreglos.py) y los
[datos](https://github.com/aduenasdev/alejandroduenasreal.me/blob/main/docs/blog/datos/arreglos-2026-12.json) están en
el repositorio de esta web: solo recuentos, sin títulos, sin rutas y sin nombres de repositorio.

## Lo que salió

<figure class="grafico">
<figcaption>En el repositorio que lleva número en cada PR: cuántos de sus 92 PR «necesitaron un arreglo», según cómo se cuente.</figcaption>
<dl>
  <div><dt>PR de agentes con código</dt><dd><span class="pista"><span class="barra" style="width: 100%"></span></span><span class="cifra">92</span></dd></div>
  <div><dt>Cuenta fácil: un arreglo tocó sus ficheros</dt><dd><span class="pista"><span class="barra" style="width: 75%"></span></span><span class="cifra">69 · 75&nbsp;%</span></dd></div>
  <div><dt>Cuenta buena: el arreglo lo nombra</dt><dd><span class="pista"><span class="barra" style="width: 21.7%"></span></span><span class="cifra">20 · 22&nbsp;%</span></dd></div>
  <div class="destacada"><dt>Cuenta buena, tras leer cada arreglo</dt><dd><span class="pista"><span class="barra" style="width: 17.4%"></span></span><span class="cifra">16 · 17&nbsp;%</span></dd></div>
</dl>
</figure>

| Medida | Los cinco repositorios | El que lleva número en cada PR |
|---|---|---|
| PR de agentes con código | 346 | 92 |
| Con número de especificación o ticket | 96 (28 %) | 77 (84 %) |
| Cuenta fácil: un arreglo tocó sus ficheros | 108 (31 %) | 69 (75 %) |
| Cuenta buena: el arreglo lo nombra | 25 | 20 |
| Cuenta buena, tras leer cada arreglo | 16 (5 %) | 16 (17 %) |

### 1. La cuenta fácil mide lo caliente que está un fichero

En el repositorio que comparto, la cuenta fácil dice que **tres de cada cuatro** PR hubo que arreglarlos. No es verdad.
Muchos PR tocan los mismos ficheros: la navegación, la sincronización, el cliente de la API. Cualquier arreglo en uno
de ellos durante esa semana marca a todos los PR anteriores que pasaron por ahí.

Leí 30 parejas al azar de la cuenta fácil: **7** eran un arreglo del PR (5 seguras y 2 probables), **20** no tenían
nada que ver y 3 no las pude decidir. Si con esa cifra juzgas a un equipo, de personas o de agentes, castigas al que
trabaja en los ficheros que comparte todo el mundo.

### 2. La cuenta buena solo funciona donde el flujo deja rastro

Los 16 arreglos de verdad están en el repositorio donde el 84 % de los PR llevan su número. En los otros cuatro salen
**cero**, y no porque no hubiera arreglos: allí los arreglos no dicen qué arreglan, así que no hay forma de unirlos al
PR que corrigen.

Y aun nombrándolo, hay que leerlo. De los 25 arreglos que nombraban un PR, 9 no corregían un fallo suyo: 4 terminaban
trabajo previsto, 3 ampliaban lo hecho, 1 se adaptaba a un cambio del servidor y 1 solo lo citaba de paso.

### 3. La mayoría los encontró la revisión, no producción

| Quién encontró el fallo | Arreglos |
|---|---|
| La revisión de otro agente, que no escribió el código | 11 |
| El hook que pasa los tests antes del push | 1 |
| Producción | 1 |
| El PR no lo dice | 3 |

Es la capa de la que hablaba en [Las mismas barreras para personas y agentes](/blog/mismas-barreras-personas-y-agentes/):
un revisor sin el contexto de quien escribió el código encontró **11 de los 16**.

Por tamaño, en ese repositorio: de los PR de 50 líneas o menos, 1 de 22 necesitó arreglo; de 51 a 500 líneas, 10 de
38; de más de 500, 5 de 32. No es una línea recta y son pocos casos. Lo único que me atrevo a decir es que los PR
pequeños casi no vuelven.

## Lo que cambio con esto

1. **Cada PR lleva el número de su especificación o de su ticket en el título, y cada arreglo, el del PR que arregla.**
   Lo pide el `AGENTS.md` de cada repositorio y lo comprueba la CI: un PR de arreglo sin referencia no pasa.
2. **La revisión del otro agente queda escrita en GitHub** como revisión, con «Aprobar» o «Pedir cambios». Hoy no
   lo está, y por eso no puedo contar cuántos PR se aceptan a la primera.
3. **Mido la cuenta buena cada mes, y la leo.** La fácil sirve para buscar dónde mirar, no para juzgar a nadie.

## Límites de estos datos

- **Es una persona y dos meses**, en cinco repositorios muy distintos. Otro equipo daría otras cifras.
- **Siete días.** Un fallo que aparece más tarde no cuenta.
- **Un arreglo se reconoce por su título o su rama** (`fix`, «arregla», «corrige»…). Uno que no lo diga no cuenta.
- **La lectura de los arreglos es mía.** Quité 9 de 25 y conté de dónde venía cada fallo según lo que dice su PR.
- **Las 30 parejas leídas no se pueden repetir exactas.** La muestra no guardó semilla ni la lista de las parejas.
- **14 PR tocaron más de 100 ficheros** y GitHub solo da los 100 primeros. Afecta solo a la cuenta fácil.
- **El 17 % es del repositorio con número en cada PR.** En los demás no sé la cifra, y eso es justo lo que cambio.
