## MODIFIED Requirements

### Requirement: Imagen para compartir de cada nota
Una nota con `portada` MUST llevar `portadaAlt` no vacío (si falta, el build MUST fallar) y SHALL usar como imagen para
compartir su portada recortada a 1200×630, en `og:image`, `twitter:image` y el JSON-LD. Una nota sin portada SHALL usar
`og.png`.

#### Scenario: Nota con portada
- **WHEN** se lee el `<head>` de una nota con portada
- **THEN** `og:image` apunta a un JPEG de 1200×630 sacado de su portada, con `og:image:alt` igual a `portadaAlt`

#### Scenario: Nota con portada sin texto alternativo
- **WHEN** una nota tiene `portada` y no tiene `portadaAlt` (o está en blanco)
- **THEN** `npm run build` falla indicando que falta `portadaAlt`
