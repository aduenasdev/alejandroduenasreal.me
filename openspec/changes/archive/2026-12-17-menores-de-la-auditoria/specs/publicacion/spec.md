## ADDED Requirements

### Requirement: Sin CORS abierto
Las respuestas del sitio MUST NOT llevar `Access-Control-Allow-Origin` y SHALL llevar
`Cross-Origin-Opener-Policy: same-origin`.

#### Scenario: Se pide la portada
- **WHEN** se pide `/` en la vista previa de un PR o en producción
- **THEN** la respuesta no lleva `Access-Control-Allow-Origin` y lleva `Cross-Origin-Opener-Policy: same-origin`

### Requirement: Enlaces externos cada semana
Un workflow programado SHALL comprobar cada semana los enlaces externos del sitio compilado, sin bloquear ningún PR.
Si alguno está roto, el run MUST fallar y decir cuál.

#### Scenario: Un enlace externo se rompe
- **WHEN** una página enlazada deja de existir
- **THEN** el siguiente run de `enlaces-externos` sale en rojo con ese enlace en el resumen, y los PR siguen pudiendo fusionarse
