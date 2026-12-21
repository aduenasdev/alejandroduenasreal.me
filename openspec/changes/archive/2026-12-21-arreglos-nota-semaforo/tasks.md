## 1. Arreglos

- [x] 1.1 La cinta usa `.cinta-pista` y `.cinta-pista-inversa`; `.pista` solo la usan los gráficos (se comprueba con `grep` en `src/`)
- [x] 1.2 Los bloques `text` de las notas parten las líneas (se comprueba en la ficha a 390 y 1440 px: `scrollWidth` igual a `clientWidth`)
- [x] 1.3 `scripts/medir-semaforo.py` guarda `lineas_specs`; el JSON regenerado tiene las mismas 50 filas que antes más ese campo (se comprueba comparando con la versión de `main`)
- [x] 1.4 La nota lleva el título nuevo, el tramo del nivel 1, lo que no cuenta para el nivel, las 330 líneas, la ficha partida, «plan de reversión» y la salida de emergencia; ninguna otra cifra cambia (se comprueba con la salida del script)

## 2. Comprobación

- [x] 2.1 `npm run check`, `npm run build` y `openspec validate --all --strict --no-interactive` en verde
- [x] 2.2 Las barras de los gráficos de las tres notas no se mueven entre dos medidas separadas 20 s y empiezan en el borde de su nombre
- [x] 2.3 Capturas de la nota a 390 y 1440 px, en noche y en día, sin desbordamiento horizontal ni errores de consola; la cinta de la portada sigue moviéndose
- [x] 2.4 El cambio se archiva en el último commit de este PR
