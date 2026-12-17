## Por qué

Dos huecos detectados al auditar las portadas del blog:

- **`portadaAlt` no se comprueba en el esquema.** `docs/blog/PLANTILLA.md` dice «obligatorio si hay portada» y la spec
  `blog` exige que `og:image:alt` sea igual a `portadaAlt`, pero `src/content.config.ts` permite `portada` sin
  `portadaAlt`. Si alguien olvida `portadaAlt`, el build pasa en verde dejando `alt=""` en la tarjeta y en la cabecera,
  y `titulo` en `og:image:alt`.
- **Bloqueo de calendario con el #43.** La actualización de `docs/blog/PLANTILLA.md` que permite portadas sin texto
  hechas con IA de imágenes estaba solo en el PR #43, cuya nota lleva `fecha: 2026-12-23` y no se fusiona hasta ese día.
  Eso obligaba a esperar al 23-dic para fusionar los PR #55 a #57 de la pila, o a dejar `PLANTILLA.md` contradiciendo a
  las portadas ya publicadas durante seis días.

## Qué cambia

- **`src/content.config.ts`** y **spec `blog` («Imagen para compartir de cada nota»)**: si una nota tiene `portada`,
  `portadaAlt` es obligatorio y no puede ir vacío; si falta, el build falla.
- **`docs/blog/PLANTILLA.md`**: recoge ya en la pila que las portadas sin texto pueden hacerse con código o, desde el
  16 de diciembre de 2026, con IA de imágenes revisadas a mano (mismo texto que el #43, comprobado sin conflicto con
  `git merge-tree`).

## Qué queda fuera

- **Filtrar notas con `fecha` futura en `src/blog.ts`.** El #43 sigue programado para fusionarse el 23 de diciembre.
- **Cambiar las imágenes o los textos de las notas**, ya cubiertos en el #55 y el #57.
