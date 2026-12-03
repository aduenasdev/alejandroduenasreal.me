## ADDED Requirements

### Requirement: Cifras de las tarjetas de trabajo aparte
Cada tarjeta de «Trabajo» que tenga cifras SHALL enseñarlas aparte del texto, como una lista de cifra y texto corto,
y el texto de la tarjeta MUST NOT repetirlas. Las cifras MUST estar en el CV. En móvil la lista MUST NOT desbordar.

#### Scenario: Tarjeta de Pangeanic
- **WHEN** se abre `/` y se llega a «Trabajo»
- **THEN** la tarjeta 01 enseña 86 %, 69 %, «18 → 99 %» y «27 días» como cifras aparte, y su texto no las repite

#### Scenario: Móvil
- **WHEN** se abre `/` a 390 px
- **THEN** las cifras de las tarjetas caben sin desbordamiento horizontal
