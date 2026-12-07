## 1. Nota

- [x] 1.1 Crear `src/content/blog/2026-12-07-la-calidad-no-la-pone-el-bucle.md` con frontmatter válido (`fecha: 2026-12-07`, `slug: la-calidad-no-la-pone-el-bucle`, `tipo: analisis`, `borrador: false`) (se comprueba en `dist/blog/la-calidad-no-la-pone-el-bucle/index.html`)
- [x] 1.2 Cada cifra de la nota coincide con la suma de `docs/blog/datos/comprobaciones-2026-12.json` (se comprueba sumando el JSON)
- [x] 1.3 El JSON solo lleva fechas y recuentos: sin rutas, órdenes ni contenido (se comprueba leyendo el fichero)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 El cambio se archiva en el último commit de este PR antes de abrirlo
