## 1. Cambios

- [x] 1.1 Bloque «¿Quieres este circuito…?» después de «Medido», sin plazo (se comprueba en las capturas a 390 y 1440 px)
- [x] 1.2 Glosario con los ocho términos y sus enlaces (se comprueba en `dist/como-se-hace/index.html`: 8 `dt` y anclas `#h-comprobaciones` y `#h-atras` existentes)
- [x] 1.3 DORA tal como lo dice https://dora.dev/ y https://dora.dev/guides/dora-metrics/ (leídas el 17-12-2026)
- [x] 1.4 Enlace al glosario desde la introducción

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/como-se-hace/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
