## 1. Validación y plantilla

- [x] 1.1 `src/content.config.ts` rechaza una nota con `portada` sin `portadaAlt` no vacío (se comprueba quitando temporalmente `portadaAlt` en una nota: `astro check` y `npm run build` fallan; restaurado, pasan en verde)
- [x] 1.2 `docs/blog/PLANTILLA.md` documenta las portadas sin texto hechas con IA de imágenes sin chocar con el #43 (se comprueba con `git merge-tree --write-tree HEAD feat/nota-mcp-dentro-del-arnes` con código 0)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build`, `openspec validate --all --strict --no-interactive` y enlaces internos de `dist/` en verde
- [x] 2.2 Capturas con el script corregido (`loading="eager"` antes de capturar): las 8 tarjetas de `/blog/` se ven renderizadas también a 390 px en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
