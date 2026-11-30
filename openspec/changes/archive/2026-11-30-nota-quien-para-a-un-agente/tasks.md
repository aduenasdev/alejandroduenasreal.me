## 1. Nota

- [x] 1.1 Crear la nota con frontmatter válido (`fecha: 2026-11-30`, `slug: quien-para-a-un-agente`, `tipo: analisis`, `borrador: false`) (se comprueba en `dist/blog/quien-para-a-un-agente/index.html`)
- [x] 1.2 Cada cifra sale de `docs/blog/datos/paradas-2026-11.json`, sin nombres de proyectos, clientes ni empleador (se comprueba recalculando los totales con el JSON y leyendo la nota)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 Capturas de la nota a 390, 768 y 1440 px, de noche y de día (se comprueba mirándolas y sin desbordamiento horizontal)
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
