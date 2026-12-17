## Por qué

La auditoría del 16-12-2026 encontró que la página de cada nota y el índice del blog se quedan cortos para quien llega
desde fuera:

- ninguna nota lleva firma visible ni fecha de actualización, aunque algunas cifras se han corregido después;
- el índice da las fechas sin año («lun 23 nov»);
- todas las notas comparten `og.png` como imagen para compartir, aunque tengan portada propia;
- al final de cada nota hay dos llamadas seguidas al mismo sitio: la frase propia de la nota con su «hablemos» y la caja
  genérica «¿Te ha servido?»;
- el RSS solo se anuncia en el `<head>`, las etiquetas no se ven y no hay notas relacionadas, solo anterior y siguiente.

## Qué cambia

- Esquema del blog (`src/content.config.ts`): campos opcionales `actualizada` (fecha) y `cierre` (≤ 200 caracteres).
  El build falla si `actualizada` es anterior a `fecha`.
- Página de la nota (`EntradaBlog.astro`):
  - firma «Por Alejandro Dueñas Real» enlazada a la portada, y «Actualizado el …» si hay `actualizada`;
  - `dateModified` en el JSON-LD;
  - imagen para compartir propia: la portada recortada a 1200×630 (JPEG), en `og:image`, `twitter:image` y el JSON-LD.
    Sin portada, `og.png`;
  - etiquetas visibles (sin enlace: con 9 notas no compensan páginas por etiqueta);
  - una sola llamada final: la caja enseña el `cierre` de la nota junto al botón «Hablemos →», o «¿Te ha servido?» si no
    lo tiene;
  - hasta tres notas relacionadas (primero de la misma serie, luego por etiquetas), sin repetir anterior ni siguiente.
- Las notas publicadas pasan su frase final a `cierre` y la quitan del cuerpo. Las que se han corregido después de
  publicarse (la ficha técnica y las del cambio `precision-de-las-notas`) llevan `actualizada: 2026-12-17`.
- Índice (`ListaBlog.astro`): enlace visible «Suscríbete por RSS». Tarjetas con año («23 nov 2026»).
- `sitemap.xml`: el `lastmod` de cada nota es `actualizada` o, si no hay, `fecha`.
- `docs/blog/PLANTILLA.md`: los dos campos nuevos y sus reglas.

## Qué queda fuera

- Páginas por etiqueta o por serie.
- Imágenes para compartir de las notas sin portada (llegarán con los gráficos de `graficos-de-las-notas`).
- Cambiar el aspecto de las tarjetas (va en `contraste-dia`).
