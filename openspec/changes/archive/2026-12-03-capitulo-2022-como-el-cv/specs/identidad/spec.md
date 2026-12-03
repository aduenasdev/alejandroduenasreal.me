## MODIFIED Requirements

### Requirement: Disponibilidad y fechas como en el CV
La píldora de la foto SHALL decir lo mismo que el estado de la portada («Abierto a conversaciones») y MUST NOT
decir «Disponible». El capítulo de 2022 SHALL llamarse como en el CV («Desarrollador Full Stack y Consultor de IA»,
Freelance) y acabar en ene 2024.

#### Scenario: Píldora y capítulo 2022
- **WHEN** se abre `/`
- **THEN** la página no contiene «Disponible», la píldora de la foto dice «Abierto a conversaciones» y el capítulo de 2022 dice «Desarrollador Full Stack y Consultor de IA» y «mar 2022 → ene 2024»
