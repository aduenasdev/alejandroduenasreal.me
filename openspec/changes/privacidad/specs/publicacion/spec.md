## ADDED Requirements

### Requirement: Página de privacidad
El sitio SHALL tener `/privacidad/`, enlazada desde el pie de todas las páginas e incluida en el sitemap. SHALL decir
que no hay cookies ni formularios, qué mide Cloudflare Web Analytics, qué se guarda en el navegador (`tema`), quién
más recibe la visita y cómo pedir que se borre un correo. Cada afirmación sobre un tercero MUST enlazar su fuente.

#### Scenario: Desde cualquier página
- **WHEN** se abre cualquier página del sitio
- **THEN** el pie enlaza a `/privacidad/`, y en `/privacidad/` ese enlace lleva `aria-current="page"`

#### Scenario: Sitemap
- **WHEN** se lee `/sitemap.xml`
- **THEN** incluye `/privacidad/` con la fecha de revisión de la página como `lastmod`
