## 1. Gráficos

- [x] 1.1 Estilo `.grafico` en `global.css`, con impresión y `forced-colors` (se comprueba en las capturas de los dos temas)
- [x] 1.2 Gráfico en «Un arreglo» con 92, 69 (75 %), 20 (22 %) y 16 (17 %) (se comprueba contra la tabla de la nota: 20/92 = 21,7 %, 16/92 = 17,4 %)
- [x] 1.3 Gráfico en lugar de la tabla en «Quién para», con las mismas cifras (se comprueba: 1.030 + 134 + 13 + 5 + 2 = 1.184)
- [x] 1.4 Paleta comprobada con el validador de la guía de visualización: tres colores por categoría suspenden y el énfasis verde y gris pasa el contraste (8,5:1 y 6,0:1 de noche; 5,0:1 y 3,4:1 de día)
- [x] 1.5 Sección «Gráficos» en `docs/blog/PLANTILLA.md`

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de las dos notas a 390, 768 y 1440 px, en noche y en día, sin desbordamiento ni errores de consola
- [x] 2.3 Las dos notas con JavaScript desactivado muestran los gráficos enteros
- [x] 2.4 El cambio se archiva en el último commit de este PR antes de abrirlo
