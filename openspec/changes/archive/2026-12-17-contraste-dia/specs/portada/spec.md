## ADDED Requirements

### Requirement: Trama sin tapar el texto
Los círculos de trama decorativos de «Hablemos» (portada) y de «Por qué lo cuento» («Cómo se hace») MUST NOT tocar
el texto de su bloque en ningún ancho.

#### Scenario: Móvil y tableta
- **WHEN** se abre `/` o `/como-se-hace/` a 390, 768, 1024, 1280 o 1440 px
- **THEN** el círculo de trama queda fuera de las líneas de la etiqueta, el titular y el texto de su bloque
