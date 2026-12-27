## MODIFIED Requirements

### Requirement: Titular
El H1 de la portada SHALL ser «Llevo agentes de IA a producción con la calidad, el coste y los datos bajo control.», y la
imagen para compartir MUST decir lo mismo. El párrafo de entrada MUST NOT repetir el titular. MUST NOT presentar el
liderazgo de equipos como el puesto actual: el liderazgo se cuenta en pasado (Team Leader de Viajando).

#### Scenario: Titular
- **WHEN** se abre `/` a 1440×900
- **THEN** el H1 completo se ve sin hacer scroll

### Requirement: Disponibilidad y fechas como en el CV
La píldora de la foto SHALL decir lo mismo que el estado de la portada («Abierto a liderazgo técnico e IA aplicada») y
MUST NOT decir «Disponible». El capítulo de 2022 SHALL llamarse como en el CV («Desarrollador Full Stack y Consultor de
IA», Freelance) y acabar en ene 2024.

#### Scenario: Píldora y capítulo 2022
- **WHEN** se abre `/`
- **THEN** la página no contiene «Disponible», la píldora de la foto dice «Abierto a liderazgo técnico e IA aplicada» y el capítulo de 2022 dice «Desarrollador Full Stack y Consultor de IA» y «mar 2022 → ene 2024»

### Requirement: Hoy, antes y lo que busca, como en LinkedIn y el CV
La web SHALL dar el puesto actual como en el CV y en LinkedIn («Machine Learning Developer» en Pangeanic, que
también hace de arquitecto de IA y de software) y el liderazgo como experiencia pasada. Lo que busca SHALL ir en el
estado de la portada, nunca como si fuera su puesto. «Sénior» MAY describir la experiencia, no el puesto. MUST NOT
aparecer «Developer Machine Learning».

#### Scenario: Puesto y búsqueda
- **WHEN** se abre `/`
- **THEN** el capítulo de 2026 dice «Machine Learning Developer», el último bloque de la trayectoria dice «Las tres capas, a la vez» y la página no contiene «Developer Machine Learning» ni «Lidero equipos»
