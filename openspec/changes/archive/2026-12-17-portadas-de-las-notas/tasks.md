## 1. Imágenes y notas

- [x] 1.1 `hola-soy-alejandro.webp`, `ficha-tecnica-de-un-ingeniero.webp`, `mismas-barreras-personas-y-agentes.webp` y `agentes-de-codigo-en-90-dias.webp` en `src/assets/blog/`, 1344×756, sin metadatos, sin letras y con las dos tintas sobre papel noche (se comprueba con sharp, en los cuatro recortes ×2 y en el recorte 1200×630)
- [x] 1.2 `portada` y `portadaAlt` añadidos en las cuatro notas sin tocar `actualizada`, y la imagen para compartir de cada una sale de su portada (se comprueba en `dist/blog/<slug>/index.html`: `og:image` JPEG de 1200×630 y `og:image:alt` igual a `portadaAlt`)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/`, `/blog/` y las cuatro notas a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
