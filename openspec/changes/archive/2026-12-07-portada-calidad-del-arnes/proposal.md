## Por qué

Alejandro quiere que cada nota del blog tenga su propia portada, como «Lo que vuelve de un subagente», en lugar de la
trama genérica del tipo. Se empieza por la nota publicada el 7 de diciembre y la regla queda escrita para las siguientes.

## Qué cambia

- Portada de «La calidad no la pone el bucle»: `src/assets/blog/la-calidad-no-la-pone-el-bucle.webp` (1600×900),
  hecha con código en `scripts/portadas/calidad.py` (el bucle del agente en el centro, tres murallas con puerta como
  capas del arnés y el trabajo saliendo por ellas), con `portada` y `portadaAlt` en el frontmatter de la nota.
- `docs/blog/PLANTILLA.md`: la portada pasa a ser obligatoria y única en las notas nuevas.

## Qué queda fuera

- Portadas para las notas anteriores que no tienen (se pueden hacer en otro cambio).
- Cambiar el esquema: `portada` sigue siendo opcional en `src/content.config.ts` para no romper las notas antiguas.
