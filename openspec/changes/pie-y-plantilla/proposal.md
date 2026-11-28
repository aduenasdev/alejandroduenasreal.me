## Por qué

- En el pie, Astro recorta el salto de línea entre «por mí ·» y el enlace, y se ve «por mí ·Cómo se hace».
- `docs/blog/PLANTILLA.md` aún describe portadas con amarillo, azul y rojo, colores que ya no están en la paleta.

## Qué cambia

- `src/layouts/Base.astro`: `{' '}` después de «·» (la trampa de espacios de Astro descrita en `AGENTS.md`).
- `docs/blog/PLANTILLA.md`: colores de tipo reales (los de `colorTipo` en `src/blog.ts`) y una sección «Portadas» con las
  dos tintas comunes (menta y gris claro sobre noche) y cómo se hacen con código.

## Qué queda fuera

- Cambiar colores, textos del pie u otros componentes.
- El script de la primera portada (`scripts/portadas/subagente.py`) llega con el PR de la nota (#30); la plantilla ya lo
  cita como ejemplo.
