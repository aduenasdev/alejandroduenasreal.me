## ADDED Requirements

### Requirement: Imagen para compartir legible en miniatura
`public/og.png` SHALL medir 1200×630, pesar menos de 100 KB y generarse con código desde `scripts/og.html`. Ningún
texto MUST quedar cortado por los bordes ni tapado por otro elemento, y ninguno SHALL medir menos de 20 px en la
plantilla. Como su URL lleva la versión del contenido, SHALL servirse con caché de un año.

#### Scenario: Peso y tamaño
- **WHEN** se lee `public/og.png`
- **THEN** mide 1200×630 y pesa menos de 100 KB

#### Scenario: Nada cortado
- **WHEN** se mira `public/og.png`
- **THEN** el nombre, la píldora, el titular completo, las cuatro etiquetas y el dominio se ven enteros, sin solaparse

#### Scenario: Caché
- **WHEN** se pide `/og.png` en producción
- **THEN** la respuesta lleva `Cache-Control: public, max-age=31536000, immutable`
