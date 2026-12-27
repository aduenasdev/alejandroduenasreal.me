## Por qué

En un móvil de 360 o 390 px, el menú escondía «Notas» y «Cómo se hace» fuera de la pantalla, y varias tablas y bloques
de código de las notas quedaban cortados sin que se notara que se pueden desplazar.

## Qué cambia

- **Menú compacto:** enseña los seis enlaces a la vez, en dos líneas si no caben en una. Ya no se desplaza, así que
  sobra el script que movía el enlace con foco.
- **Tablas de las notas:** `src/components/Prosa.astro` las envuelve, al compilar, en una caja que se desplaza, recibe el
  foco y lleva como nombre sus cabeceras. En pantallas de hasta 480 px, la letra y los márgenes son algo menores.
- **Sombra** más ancha y visible en el borde por donde queda contenido, en tablas y en código, solo con CSS.

## Decisiones

- Los fondos de la cabecera y de las filas pares pasan a ser translúcidos: uno opaco taparía la sombra.
- La tabla deja de ser `display: block`, que puede quitarle su semántica de tabla a un lector de pantalla.

## Qué queda fuera

- Rehacer tablas o código de las notas.
- El menú de escritorio.
