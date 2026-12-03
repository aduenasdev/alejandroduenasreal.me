## 1. Nota

- [x] 1.1 Crear la nota con frontmatter válido (`fecha: 2026-12-03`, `slug: agentes-de-codigo-en-90-dias`, `tipo: guia`, `borrador: false`) (se comprueba en `dist/blog/agentes-de-codigo-en-90-dias/index.html`)
- [x] 1.2 Las cifras de DORA coinciden con la fuente enlazada y los enlaces internos existen (se comprueba abriendo la fuente y con lychee sobre `dist/`)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 Capturas de la nota a 390, 768 y 1440 px, de noche y de día (se comprueba mirándolas y sin desbordamiento horizontal)
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
