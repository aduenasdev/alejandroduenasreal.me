## Por qué

La auditoría del 16-12-2026 pidió gráficos en las notas de análisis. Hoy sus cifras solo están en tablas: hay que leer
números para ver que el agente cierra casi nueve de cada diez tareas, o que la cuenta fácil de arreglos multiplica por
cuatro la buena.

## Qué cambia

- **Estilo `.grafico`** en `src/styles/global.css`. Es una lista de medidas: cada fila lleva su nombre, su barra y su
  cifra.
  - Está hecho en HTML y CSS: el texto se lee a cualquier ancho y sin JavaScript, y los colores siguen al tema.
  - El gris es contexto, y el verde solo marca la fila que importa.
  - Va con `print-color-adjust` para imprimir y con colores del sistema en `forced-colors`.
- **«Un arreglo tiene que decir qué arregla»**: un gráfico con las cuatro cuentas del repositorio que lleva número en
  cada PR (92, 69, 20 y 16), antes de la tabla, que sigue con las dos columnas.
- **«Quién para a un agente»**: el gráfico sustituye a la tabla «Cómo acabó la tarea». Lleva las mismas cinco filas y
  cifras, que suman 1.184. Recibe `actualizada: 2026-12-17`.
- **`docs/blog/PLANTILLA.md`**: una sección «Gráficos» con el patrón y sus reglas.

## Decisiones

- **Énfasis, no colores por categoría.** El validador de paletas suspende tres colores con la paleta de la web: dos de
  ellos son grises (croma 0) y no sirven como identidad. Un verde y un gris de contexto sí funcionan, y la identidad la
  da el nombre de cada fila.
- **Sin capa de hover.** Cada fila ya lleva su cifra escrita: un tooltip no añadiría nada y pediría JavaScript.
- **En «Un arreglo», el repositorio con número en cada PR (92) y no el total de 346.** Solo en ese repositorio se pueden
  medir las dos cuentas. Con el total, el 5 % sería engañoso, porque en los otros cuatro repositorios la cuenta buena no
  se puede hacer.

## Qué queda fuera

- **Gráficos como portada o imagen para compartir.** Las portadas no llevan texto (`PLANTILLA.md`) y un gráfico sin
  cifras no dice nada. «Quién para» sigue con la trama.
- **Gráficos en «Lo que vuelve de un subagente» y «La calidad no la pone el bucle»**: en otro cambio, si hacen falta.
