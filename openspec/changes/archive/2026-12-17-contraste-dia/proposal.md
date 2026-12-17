## Por qué

La auditoría del 16-12-2026 encontró cuatro fallos de contraste y lectura, sobre todo de día:

- El gris de las barras y formas (`--prod` `#a0a0a0`) se queda en 2,39:1 sobre `fondo-2`, por debajo del 3:1 que pide
  WCAG para elementos gráficos.
- De noche, guía y opinión llevan el mismo verde (`#3fcf8e`): la marca del tipo no los distingue.
- Las tablas de las notas, de día, casi no tienen bordes: cuesta seguir una fila.
- A 390 px, la trama de «Hablemos» se monta sobre el titular. Midiéndolo apareció otro solape que se le escapó a la
  auditoría: a 768 px la trama tapa 79 px del texto.

## Qué cambia

- `--prod` de día pasa a `#8a8a8a`: 3,16:1 sobre `fondo-2` y 3,39:1 sobre `fondo`.
- Cada tipo de nota lleva una forma, además de su color: guía cuadrado, opinión círculo, análisis rombo y caso
  triángulo. Componente `MarcaTipo.astro`, con la forma en `formaTipo` (`src/blog.ts`).
- Tablas de las notas: cabecera con fondo propio y en negrita, y filas alternas, en los dos temas.
- Tarjetas de nota: al pasar el ratón, el título se subraya en verde.
- Trama de «Hablemos» y de «Por qué lo cuento»: 160 px en móvil, más pequeña en tableta y la de siempre en escritorio.
  Con ese tamaño no toca el texto en ningún ancho.
- `docs/blog/PLANTILLA.md`: la tabla de tipos dice el gris nuevo y la forma de cada tipo.

## Qué queda fuera

- La menta de día (`--senal`, 1,96:1 sobre blanco) se queda como está. Es el relleno de señal de toda la web y en la
  etiqueta de tipo va siempre junto a su nombre.
- La trama de las tarjetas sin portada sigue siendo un círculo del color del tipo: el nombre del tipo está debajo.
