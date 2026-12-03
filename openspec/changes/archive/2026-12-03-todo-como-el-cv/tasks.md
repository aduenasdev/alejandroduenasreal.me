## 1. Textos y tarjetas

- [x] 1.1 `src/data/perfil.ts`: capítulo 2022 sin WordPress, cifras de las tarjetas en su propio campo, textos más cortos y cinta reordenada (se comprueba con búsqueda en `dist/index.html`)
- [x] 1.2 `src/pages/index.astro`: lista de cifras en las tarjetas (se comprueba con capturas)
- [x] 1.3 `scripts/og.html` y `public/og.png` con la cinta reordenada (se comprueba mirando la imagen)
- [x] 1.4 Nota «La ficha técnica de un ingeniero» y «Medido»: cifras del CV y «con mi aprobación» (se comprueba leyendo la nota)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 Capturas de «Trabajo» a 390, 768 y 1440 px, de noche y de día (sin desbordamiento horizontal)
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
