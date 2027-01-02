## 1. Nota

- [x] 1.1 Crear `src/content/blog/2027-01-05-diez-millones-no-es-carga.md` con frontmatter válido y `borrador: false` (se comprueba en `dist/blog/diez-millones-no-es-carga/index.html`)
- [x] 1.2 Cada cuenta de la nota sale de los supuestos que la acompañan (se recalculan todas y se comparan)
- [x] 1.3 Cada afirmación externa está en su fuente enlazada, y los enlaces responden (se comprueba leyendo las páginas)
- [x] 1.4 Portada en `src/assets/blog/diez-millones-no-es-carga.webp` (1600×900, dos tintas, sin texto), con `portadaAlt` que la describe

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde, y 0 enlaces internos rotos
- [x] 2.2 Capturas de la nota a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR
