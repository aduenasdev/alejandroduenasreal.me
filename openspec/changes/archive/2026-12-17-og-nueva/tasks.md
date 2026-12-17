## 1. Imagen

- [x] 1.1 `scripts/og.html` nuevo: titular igual que el H1, nada girado ni cortado, texto de 21 px o más (se comprueba mirando la captura a tamaño real y a 500 px de ancho)
- [x] 1.2 `scripts/og-comprimir.mjs` y `public/og.png` de 1200×630 y menos de 100 KB (se comprueba con sharp: 60,8 KB)
- [x] 1.3 `og:image` cambia de versión (se comprueba en `dist/index.html`: `?v=` distinto del de `main`)
- [x] 1.4 Caché de un año para `/og.png` en `public/_headers` (se comprueba en la vista previa con `curl -I`)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
