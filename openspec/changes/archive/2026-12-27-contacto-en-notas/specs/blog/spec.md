## ADDED Requirements

### Requirement: Contacto al final del índice
Con notas publicadas, el índice del blog SHALL terminar con una sola caja que enlace a `/#hablemos`, después de las
tarjetas. MUST NOT prometer un plazo de respuesta.

#### Scenario: Final del índice
- **WHEN** se llega al final de `/blog/`
- **THEN** tras la última tarjeta hay una caja con el botón «Hablemos →», que lleva a `/#hablemos`
