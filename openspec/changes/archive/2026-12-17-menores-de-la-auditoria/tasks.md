## 1. Cambios

- [x] 1.1 `worksFor` y `hasCredential` en el JSON-LD de la portada (se comprueba leyendo `dist/index.html`: Pangeanic sin URL y cinco certificados)
- [x] 1.2 `WebPage` en «Cómo se hace» (se comprueba leyendo `dist/como-se-hace/index.html`)
- [x] 1.3 `_headers` sin `Access-Control-Allow-Origin` y con COOP (se comprueba con `curl -I` en la vista previa)
- [x] 1.4 Número de líneas y sombra en el bloque de `ci-cd.yml` (se comprueba en la captura a 390 px, de noche y de día)
- [x] 1.5 `width="104"` en la insignia
- [x] 1.6 Menú compacto en una línea, con el enlace enfocado entero (se comprueba con Tab a 390 px: «Notas» y «Cómo se hace» quedan dentro del menú)
- [x] 1.7 `enlaces-externos.yml`, semanal y con `workflow_dispatch` (se comprueba: el YAML se lee bien y usa las mismas acciones fijadas por SHA que `ci-cd.yml`. Lanzarlo a mano solo se puede después de fusionar: GitHub solo ejecuta los workflows programados y manuales de la rama principal)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de `/`, `/blog/` y `/como-se-hace/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
