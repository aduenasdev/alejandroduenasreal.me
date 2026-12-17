## ADDED Requirements

### Requirement: Datos estructurados de la página
«Cómo se hace» SHALL llevar JSON-LD `WebPage` con nombre, descripción, URL, idioma `es-ES` y autor.

#### Scenario: Validar el JSON-LD
- **WHEN** se lee el JSON-LD de `/como-se-hace/`
- **THEN** es JSON válido de tipo `WebPage` con `author` de tipo `Person`

### Requirement: El workflow avisa de que se desplaza
El bloque con `ci-cd.yml` SHALL decir en su cabecera cuántas líneas tiene y mostrar una sombra en el borde por donde
queda contenido, sin JavaScript.

#### Scenario: Bloque al principio
- **WHEN** se abre `/como-se-hace/` y el bloque está sin desplazar
- **THEN** su cabecera dice «· N líneas» y el borde inferior lleva sombra
