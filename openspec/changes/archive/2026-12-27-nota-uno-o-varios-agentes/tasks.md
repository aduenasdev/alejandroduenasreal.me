## 1. Nota

- [x] 1.1 Crear `src/content/blog/2026-12-29-uno-o-varios-agentes.md` con frontmatter válido y `borrador: false` (se comprueba en `dist/blog/uno-o-varios-agentes/index.html`)
- [x] 1.2 Cada cifra propia sale de `docs/blog/datos/delegaciones-2026-12.json` (se recalcula desde el JSON y se compara con la nota)
- [x] 1.3 El JSON no lleva rutas, identificadores, encargos ni contenido (se comprueba con la lista de sus campos)
- [x] 1.4 Cada afirmación externa está en su fuente enlazada (se comprueba leyendo las tres páginas)
- [x] 1.5 Portada en `src/assets/blog/uno-o-varios-agentes.webp` (1600×900, dos tintas, sin texto), con `portadaAlt` que la describe

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde, y 0 enlaces internos rotos
- [x] 2.2 Capturas de la nota a 360, 390, 540, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR
