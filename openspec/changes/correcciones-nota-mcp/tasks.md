## 1. Nota

- [x] 1.1 `fecha: 2026-12-17` y fichero renombrado a `src/content/blog/2026-12-17-mcp-dentro-del-arnes.md` (se comprueba en `dist/blog/mcp-dentro-del-arnes/index.html`: `datePublished` y `<time datetime="2026-12-17">`)
- [x] 1.2 Sin el párrafo de FTChart (se comprueba con `grep -c -i ftchart` sobre la nota y sobre `dist/blog/mcp-dentro-del-arnes/index.html`: 0)

## 2. Comprobaciones

- [x] 2.1 `npx astro check` sin errores ni avisos y `npm run build` sin avisos
- [x] 2.2 `npx -y @fission-ai/openspec@2.1.1 validate --all --strict --no-interactive` en verde
