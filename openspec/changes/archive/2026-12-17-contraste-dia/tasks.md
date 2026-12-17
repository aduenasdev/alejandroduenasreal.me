## 1. Contraste y forma

- [x] 1.1 `--prod` de día a `#8a8a8a` (se comprueba con la fórmula de WCAG: 3,16:1 sobre `#f4f5f4`, 3,39:1 sobre `#fdfdfd`)
- [x] 1.2 `MarcaTipo.astro` y `formaTipo` en la tarjeta y en la nota (se comprueba en la captura de `/blog/`: rombo, cuadrado y círculo)
- [x] 1.3 Tablas con cabecera y filas alternas (se comprueba en la captura de día de «Lo que vuelve de un subagente»)
- [x] 1.4 Título subrayado al pasar (se comprueba con `hover` en la captura de `/blog/`)
- [x] 1.5 Trama de «Hablemos» y «Por qué lo cuento» más pequeña en móvil y tableta (se comprueba midiendo la distancia del círculo a cada línea de texto a 390, 768, 1024, 1280 y 1440 px: ningún solape)
- [x] 1.6 `docs/blog/PLANTILLA.md` con el gris nuevo y la forma de cada tipo

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/`, `/blog/`, una nota y `/como-se-hace/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
