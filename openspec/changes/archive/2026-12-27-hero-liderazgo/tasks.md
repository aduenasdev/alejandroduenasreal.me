## 1. Portada

- [x] 1.1 Titular, entrada, ubicación y estado en `src/data/perfil.ts`; la portada no tiene texto propio (se comprueba leyendo `src/pages/index.astro`)
- [x] 1.2 «Escríbeme» se ve entero sin hacer scroll a 360×740, 390×844, 540×1170, 768×1024 y 1440×900 (se mide su borde inferior)
- [x] 1.3 La tarjeta de la foto dice la misma ubicación y el mismo estado, sin cortarse a 360 px
- [x] 1.4 Descripción para buscadores de 160 caracteres como mucho y `addressLocality` en el JSON-LD (se comprueba en `dist/index.html`)
- [x] 1.5 `public/og.png` regenerada desde `scripts/og.html`: 1200×630, menos de 100 KB y sin cortes

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 Capturas a 360, 390, 540, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 Imprimir la portada da 3 páginas A4 como mucho (se comprueba con el PDF)
- [x] 2.4 El cambio se archiva en el último commit de este PR
