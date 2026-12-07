## 1. Portada

- [x] 1.1 `scripts/portadas/calidad.py` genera el SVG; rasterizado a 1600×900 y pasado a WebP con sharp (`quality: 82`) (se comprueba con las dimensiones del fichero)
- [x] 1.2 La nota referencia la portada con `portada` y `portadaAlt` (se comprueba en la tarjeta de `/blog/` y en la página de la nota)
- [x] 1.3 `docs/blog/PLANTILLA.md` dice que la portada es obligatoria y única en las notas nuevas

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 El cambio se archiva en el último commit de este PR antes de abrirlo
