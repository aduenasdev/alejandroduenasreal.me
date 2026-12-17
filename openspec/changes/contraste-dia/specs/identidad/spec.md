## ADDED Requirements

### Requirement: Formas de color con contraste
Las tintas de capa `prod`, `lid` e `ia`, que se usan en barras y formas, MUST llegar al menos a 3:1 sobre `fondo`,
`fondo-2` y `tarjeta` en los dos temas.

#### Scenario: Gris de día
- **WHEN** la página está en día
- **THEN** `--prod` es `#8a8a8a`, a 3,16:1 sobre `fondo-2` (`#f4f5f4`)
