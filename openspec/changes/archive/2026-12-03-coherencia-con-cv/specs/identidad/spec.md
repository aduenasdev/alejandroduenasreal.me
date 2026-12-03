## MODIFIED Requirements

### Requirement: Empleador y cifras como en el CV
La web SHALL nombrar a Pangeanic en los puestos desde marzo de 2024 y MUST NOT nombrar sus productos, webs ni
clientes. Las cifras de la portada MUST coincidir con el CV de LinkedIn en español («12 años», 45 M de
pasajeros al año, «6 equipos y más de 15 personas» en Viajando). La web MUST NOT decir Kubernetes, ni asociar
AWS Bedrock o pgvector a Pangeanic, ni Kafka o RabbitMQ en otro puesto que no sea Viajando (la lista de conocimientos sí los lleva, como el CV), ni «conforme a HIPAA».

#### Scenario: Cifras
- **WHEN** se abre `/`
- **THEN** aparece «12 años» y no «más de 10 años», y el capítulo de Team Leader, la tarjeta de Viajando y la respuesta «¿Ha liderado equipos?» dicen «6 equipos y más de 15 personas»

#### Scenario: Sin afirmaciones retiradas del CV
- **WHEN** se busca en `dist/index.html`
- **THEN** no aparecen «Kubernetes», «de Java a Python», «plataforma interna» ni «conforme a HIPAA», y la tarjeta de Pangeanic no lleva «AWS Bedrock» ni «pgvector»
