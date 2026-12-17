## Por qué

La auditoría del 16-12-2026 dejó varios arreglos pequeños, cada uno de poco valor por separado:

- datos estructurados incompletos;
- una cabecera CORS abierta que la web no necesita;
- un bloque de código que no avisa de que se desplaza;
- una insignia sin ancho;
- un menú móvil de dos líneas;
- ninguna comprobación de enlaces externos.

## Qué cambia

- **JSON-LD de la portada.** `Person` gana `worksFor` (Pangeanic, sin URL: la web no enlaza al empleador) y
  `hasCredential` con los cinco certificados de «Formación», cada uno con su emisor y su URL de verificación.
- **JSON-LD de «Cómo se hace».** Un `WebPage` con nombre, descripción, URL, idioma y autor.
- **Cabeceras.**
  - Se quita `Access-Control-Allow-Origin: *`, que Cloudflare Pages añade por defecto; se quita con `!` en `_headers`.
  - Se añade `Cross-Origin-Opener-Policy: same-origin`.
- **El `ci-cd.yml` de «Cómo se hace»** dice cuántas líneas tiene, y una sombra en el borde avisa de que hay más. Es
  solo CSS: capas `local` que la tapan al llegar al final.
- **La insignia de GitHub** lleva `width="104"`, el ancho de la insignia «passing».
- **Menú compacto en una línea.**
  - A 390 px se desplaza en horizontal, con la misma sombra en el borde. Antes ocupaba dos líneas y la cabecera, tres
    filas.
  - Una línea de JavaScript lleva a la vista entero el enlace que recibe el foco con el teclado. Chrome no desplaza un
    elemento que ya se ve en parte, y su anillo de foco quedaba cortado.
- **`enlaces-externos.yml`.** Comprobación semanal de los enlaces externos con lychee, la misma versión fijada que la
  CI. No bloquea ningún PR. LinkedIn se excluye porque responde 999 a cualquier cliente automático.

## Qué queda fuera

- Un tema de colores propio para los bloques de código: decidido no hacerlo.
- Una cabecera fija al desplazar: decidido no hacerlo.
- Abrir una incidencia automática cuando falla un enlace externo: el run en rojo y su resumen bastan para una web de
  una persona.
