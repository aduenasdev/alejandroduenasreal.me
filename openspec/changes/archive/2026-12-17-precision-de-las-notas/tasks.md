## 1. Notas

- [x] 1.1 «Un arreglo»: descripción con su base (92 PR) y límite de la muestra de 30 parejas (se comprueba leyendo el frontmatter, ≤ 160 caracteres, y los límites)
- [x] 1.2 «Lo que vuelve»: mediana de las proporciones, «20 veces más pequeño» y 63 frente a 68 explicado (se comprueba recalculando con `docs/blog/datos/`)
- [x] 1.3 «La calidad»: «la otra cara» y 159 de 1.501 tareas (10,6 %) en «Qué medí» (se comprueba con los datos de la nota)
- [x] 1.4 «90 días»: sin «umbrales» (se comprueba con `grep -i umbral`)
- [x] 1.5 «Hola»: próximas notas sin fecha, la de 90 días enlazada y las demás pendientes (se comprueba leyendo la lista)
- [x] 1.6 «Barreras»: sin la promesa de otra nota y SmartBear como dice su página (se comprueba contra la página)
- [x] 1.7 Cada nota publicada recibe al menos un enlace desde el cuerpo de otra (se comprueba contando los enlaces en `dist/blog/*/index.html`)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde; enlaces internos de `dist/` sin rotos
- [x] 2.2 Capturas de las notas cambiadas a 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola
- [x] 2.3 El cambio se archiva en el último commit de este PR antes de abrirlo
