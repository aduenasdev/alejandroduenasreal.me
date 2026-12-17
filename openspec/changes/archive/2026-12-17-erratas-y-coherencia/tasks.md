## 1. Erratas y coherencia

- [x] 1.1 Espacio antes de la licencia en el crédito de «Cómo se hace» (se comprueba buscando «con licencia CC BY 4.0» en el texto de `dist/como-se-hace/index.html`)
- [x] 1.2 La frase de «Medido» dice que fusiono en otra sesión tras mirar la vista previa y el diff (se comprueba: `dist/como-se-hace/index.html` no contiene «en cuanto el agente los abre»)
- [x] 1.3 Mediana hasta fusionar en minutos aproximados si baja de una hora (se comprueba con la foto de `agentes.json` cambiada a 0,3: la página dice «≈ 18 min»)
- [x] 1.4 La ficha técnica usa la misma foto que «Las mismas barreras»: 20 PR y unos 6 minutos de mediana a 22-11-2026 (se comprueba recalculando con `gh pr list` hasta las 20:41 UTC del 22-11)

## 2. Accesibilidad

- [x] 2.1 Capítulos atenuados a opacidad 0,8 (se comprueba calculando el contraste del cuerpo en noche y en día: 4,5:1 o más)
- [x] 2.2 `aria-current="page"` en el menú compacto (se comprueba en `dist/como-se-hace/index.html` y `dist/index.html`)

## 3. Comprobación

- [x] 3.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 3.2 Capturas de `/` y `/como-se-hace/` a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 3.3 El cambio se archiva en el último commit de este PR antes de abrirlo
