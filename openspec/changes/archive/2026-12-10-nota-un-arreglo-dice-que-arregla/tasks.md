## 1. Nota

- [x] 1.1 Crear `src/content/blog/2026-12-14-un-arreglo-dice-que-arregla.md` con frontmatter válido (`fecha: 2026-12-14`, `slug: un-arreglo-dice-que-arregla`, `tipo: analisis`, `borrador: false`) (se comprueba en `dist/blog/un-arreglo-dice-que-arregla/index.html`)
- [x] 1.2 Cada cifra de la nota coincide con `docs/blog/datos/arreglos-2026-12.json` (se comprueba leyendo el JSON)
- [x] 1.3 El JSON solo lleva fechas y recuentos: sin nombres de repositorio, títulos, rutas ni contenido (se comprueba leyendo el fichero)
- [x] 1.4 Portada propia en `src/assets/blog/un-arreglo-dice-que-arregla.webp` (1600×900, dos tintas, sin texto), hecha con `scripts/portadas/arreglos.py`, con `portadaAlt` (se comprueba en `dist/blog/index.html` y en la nota)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 Capturas de la nota a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
