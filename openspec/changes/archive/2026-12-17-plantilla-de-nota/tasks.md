## 1. Plantilla

- [x] 1.1 Campos `actualizada` y `cierre` en el esquema; el build falla si `actualizada` < `fecha` (se comprueba con una nota de prueba)
- [x] 1.2 Firma, «Actualizado el» y `dateModified` (se comprueba en `dist/blog/ficha-tecnica-de-un-ingeniero/index.html`)
- [x] 1.3 Imagen para compartir de 1200×630 sacada de la portada (se comprueba el `og:image` de `dist/blog/un-arreglo-dice-que-arregla/index.html` y el tamaño del JPEG)
- [x] 1.4 Etiquetas visibles y hasta tres relacionadas sin repetir anterior ni siguiente (se comprueba en dos notas)
- [x] 1.5 Una sola llamada al final: cada nota pasa su frase a `cierre` y el cuerpo ya no enlaza a `/#hablemos` al final (se comprueba buscando `/#hablemos` en cada nota de `dist/`: una sola vez dentro del artículo)
- [x] 1.6 Tarjetas con año y enlace visible al RSS en el índice (se comprueba en `dist/blog/index.html`)
- [x] 1.7 `lastmod` del sitemap con `actualizada` cuando la hay (se comprueba en `dist/sitemap.xml`)
- [x] 1.8 `docs/blog/PLANTILLA.md` explica los dos campos (se comprueba leyendo el fichero)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/blog/`, una nota con portada y una sin ella a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
