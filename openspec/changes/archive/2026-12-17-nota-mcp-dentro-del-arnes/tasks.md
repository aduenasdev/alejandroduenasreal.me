## 1. Nota

- [x] 1.1 Crear `src/content/blog/2026-12-23-mcp-dentro-del-arnes.md` con frontmatter válido (`fecha: 2026-12-23`, `slug: mcp-dentro-del-arnes`, `tipo: guia`, `borrador: false`) (se comprueba en `dist/blog/mcp-dentro-del-arnes/index.html`)
- [x] 1.2 Sin cifras propias; cada afirmación técnica tiene su fuente enlazada en la documentación de Claude Code, la especificación de MCP o el artículo de Simon Willison (se comprueba leyendo la nota contra cada página)
- [x] 1.3 El hook de ejemplo funciona: para las herramientas que escriben, deja pasar las demás y las de la lista, y registra cada llamada (se comprueba ejecutándolo con entradas de prueba)
- [x] 1.4 Portada propia en `src/assets/blog/mcp-dentro-del-arnes.webp` (1600×900, dos tintas, sin texto), hecha con IA de imágenes y revisada a mano, con `portadaAlt` que la describe (se comprueba en `dist/blog/index.html` y en la nota)
- [x] 1.5 `docs/blog/PLANTILLA.md` admite portadas con IA de imágenes y guías sin cifras propias; lo que lleva texto exacto sigue con código (se comprueba leyendo el fichero)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; lychee sin enlaces rotos en `dist/`
- [x] 2.2 Capturas de la nota a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
