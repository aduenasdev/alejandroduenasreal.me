## Por qué

La auditoría del 16-12-2026 echó en falta una página que diga qué pasa con los datos de quien visita la web. La web
mide visitas y guarda el tema en el navegador, y quien la visita no tiene dónde leerlo. Decidido: una página corta de
privacidad, sin aviso legal formal, enlazada desde el pie.

## Qué cambia

- **`/privacidad/`.** Una página corta que cuenta:
  - que la web no tiene cookies, formularios ni cuentas;
  - qué mide Cloudflare Web Analytics, con lo que dice Cloudflare enlazado: sin estado en el navegador, sin
    identificar por IP ni por navegador, sin la parte de la URL tras «?», 7 días de datos completos;
  - qué se guarda en el navegador: la clave `tema` en `localStorage`;
  - quién más ve la visita: Cloudflare, que sirve la web, y GitHub, por la insignia de «Cómo se hace»;
  - qué pasa si escribes, quién responde y dónde reclamar (AEPD).
- **Pie de todas las páginas** con el enlace «Privacidad».
- **Sitemap** con `/privacidad/`. Su `lastmod` es la fecha de revisión, en `src/data/privacidad.ts`, no la del build.

## Qué queda fuera

- **Aviso legal formal.** La web no vende ni recoge nada.
- **Banner de cookies.** No hay cookies.
- **Cambiar el correo de contacto.** Espera a que funcione el reenvío del dominio propio. Cuando cambie, la frase del
  buzón de Gmail se revisa en el mismo PR.
