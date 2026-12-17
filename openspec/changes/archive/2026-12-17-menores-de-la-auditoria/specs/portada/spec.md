## ADDED Requirements

### Requirement: Empleador y certificados en los datos estructurados
El JSON-LD `Person` de la portada SHALL llevar `worksFor` con el nombre del empleador actual, sin URL, y
`hasCredential` con cada certificado de «Formación», con su emisor y su URL de verificación.

#### Scenario: Validar el JSON-LD de la portada
- **WHEN** se lee el JSON-LD de `/`
- **THEN** `worksFor.name` es «Pangeanic», `worksFor` no tiene `url` y `hasCredential` tiene cinco elementos con `url`

### Requirement: Menú compacto en una línea
En móvil y tableta, el menú compacto SHALL ocupar una sola línea. Si no cabe, se desplaza en horizontal, y el enlace
que recibe el foco con el teclado MUST verse entero.

#### Scenario: Móvil con teclado
- **WHEN** se abre `/blog/` a 390 px y se recorre el menú con Tab
- **THEN** el menú mide una línea de alto y cada enlace con foco queda entero dentro del menú
