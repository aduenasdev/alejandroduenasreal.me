## ADDED Requirements

### Requirement: Llamada a mitad de página
«Cómo se hace» SHALL ofrecer, después de «Medido», un enlace a «Hablemos» con una frase sobre el circuito. MUST NOT
prometer un plazo de respuesta.

#### Scenario: Leer hasta «Medido»
- **WHEN** se llega al final de «Medido»
- **THEN** el bloque siguiente enlaza a `/#hablemos` y no dice ningún plazo en horas o días

### Requirement: Glosario
«Cómo se hace» SHALL tener un glosario, enlazado desde su introducción, con al menos agente de código, OpenSpec, PR,
fusionar, CI, vista previa, vuelta atrás y DORA. Lo que diga de un tercero MUST coincidir con su fuente enlazada.

#### Scenario: Desde la introducción
- **WHEN** se pulsa «glosario» en la introducción
- **THEN** la página baja a la sección «Glosario», con los ocho términos
