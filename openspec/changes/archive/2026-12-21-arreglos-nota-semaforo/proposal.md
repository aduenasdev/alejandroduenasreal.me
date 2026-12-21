## Por qué

Revisada en producción, la nota «Cuánta especificación necesita cada cambio» tenía dos fallos de presentación y varios
huecos de contenido:

- Las barras de sus gráficos se desplazaban hacia la izquierda en bucle. La clase `.pista` de la cinta animada de la
  portada (`animation: cinta 40s linear infinite`) es la misma que usan los gráficos de las notas, que heredaban la
  animación. Pasaba también en «Un arreglo tiene que decir qué arregla» y en «Quién para a un agente».
- La ficha de nivel 1 obligaba a desplazarse en horizontal, también en escritorio.
- El título decía «probado» cuando el semáforo se aplicó hacia atrás, antes de activarlo en la CI; la tabla no decía
  cuándo un cambio es de nivel 1; no explicaba que la especificación no cuenta para el nivel; lo que «sobró» no tenía
  cifra, y faltaba una salida de emergencia para la zona roja.

## Qué cambia

- **CSS:** la cinta animada pasa a llamarse `.cinta-pista` (y `.cinta-pista-inversa`) en `src/styles/global.css` y
  `src/components/Cintas.astro`. Así `.pista` queda solo para los gráficos, y las tres notas y `docs/blog/PLANTILLA.md`
  no cambian. Los bloques `text` de las notas parten las líneas (`white-space: pre-wrap`); los de código no cambian.
- **Nota** `src/content/blog/2026-12-21-semaforo-de-especificacion.md`:
  - título «…un semáforo, aplicado hacia atrás a 50 PR»;
  - el nivel 1 con su tramo automático (de 21 a 300 líneas de código, en 10 ficheros o menos), como en la política del
    script;
  - qué deja fuera el recuento de líneas (OpenSpec, Markdown, documentación, lockfiles y pruebas) y por qué;
  - las 330 líneas de requisitos y escenarios de los 17 PR que no los necesitaban (mediana de 14), sin estimar tiempo;
  - la ficha partida en CUANDO y ENTONCES, con coma;
  - «plan de reversión» en lugar de «vuelta atrás»;
  - una salida de emergencia para la zona roja en «Lo que hace el tech lead aquí».
- **Script** `scripts/medir-semaforo.py`: guarda `lineas_specs` en cada fila (líneas añadidas en los `specs/` del cambio
  propio del PR) y lo suma para los PR de nivel 0 o 1 con specs. `docs/blog/datos/semaforo-web-2026-12.json` se
  regenera: las 50 filas son las mismas, con el campo nuevo.

## Qué queda fuera

- Cambiar los niveles, las demás cifras o la estructura de la nota.
- Estimar el tiempo de revisión: no está medido.
- El post de LinkedIn de la nota.
