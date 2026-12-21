## 1. Nota

- [x] 1.1 Crear `src/content/blog/2026-12-21-semaforo-de-especificacion.md` con frontmatter válido (`fecha: 2026-12-21`, `slug: semaforo-de-especificacion`, `tipo: analisis`, `borrador: true`) (se comprueba con `npm run check`; como borrador no entra en `dist/`)
- [x] 1.2 `scripts/medir-semaforo.py` reproduce `docs/blog/datos/semaforo-web-2026-12.json` byte a byte, con y sin argumentos (se comprueba ejecutándolo y comparando)
- [x] 1.3 Cada cifra de la nota sale del JSON y cada afirmación externa tiene su fuente enlazada (se comprueba leyendo la nota contra el JSON y contra cada página)
- [ ] 1.4 Portada propia en `src/assets/blog/semaforo-de-especificacion.webp` (1600×900, dos tintas, sin texto), con `portadaAlt` que la describe, y `borrador: false` (la añade el autor en esta rama; se comprueba en `dist/blog/semaforo-de-especificacion/index.html`)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [ ] 2.2 Capturas de la nota a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal (cuando lleve portada y deje de ser borrador)
- [x] 2.3 El cambio se archiva en el último commit de este PR
