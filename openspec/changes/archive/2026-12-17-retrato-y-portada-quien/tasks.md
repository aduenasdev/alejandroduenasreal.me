## 1. Imágenes

- [x] 1.1 `retrato.webp` nuevo, 1024×1024, sin metadatos (se comprueba con sharp: sin EXIF, XMP ni ICC)
- [x] 1.2 El retrato cabe entero en la ventana redonda (se comprueba recortándolo a 320 px y en las capturas de `/`)
- [x] 1.3 `quien-para-a-un-agente.webp`, 1344×756, sin metadatos, sin letras y con las tintas de la web (se comprueba a tamaño real y ampliada)
- [x] 1.4 `portada` y `portadaAlt` en la nota, y la imagen para compartir de la nota sale de la portada (se comprueba en `dist/`: `og:image` de 1200×630)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/`, `/blog/` y la nota a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
