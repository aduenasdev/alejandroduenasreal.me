## 1. Menú

- [x] 1.1 Los seis enlaces se ven a 360 y 390 px, en dos líneas como mucho, y en una a 540 y 768 px (se mide `scrollWidth` y el alto)
- [x] 1.2 Cada enlace mide al menos 24 px de alto

## 2. Tablas y código

- [x] 2.1 Cada tabla de las notas va en su caja con `tabindex="0"` y nombre (se comprueba en `dist/blog/`)
- [x] 2.2 La sombra se ve en el borde derecho al principio y en el izquierdo al final, en noche y en día (capturas)
- [x] 2.3 Con el foco en la tabla, la flecha derecha la desplaza

## 3. Comprobación

- [x] 3.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 3.2 Capturas a 360, 390, 540, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 3.3 El cambio se archiva en el último commit de este PR
