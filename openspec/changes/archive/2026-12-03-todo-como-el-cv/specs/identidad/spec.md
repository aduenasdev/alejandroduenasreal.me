## ADDED Requirements

### Requirement: Nada que no esté en el CV
La trayectoria, las tarjetas y las notas MUST NOT contar proyectos, clientes ni cifras que no estén en el CV de
LinkedIn en español. La segunda cinta MUST NOT empezar por AWS Bedrock ni por Azure OpenAI.

#### Scenario: Capítulo de 2022
- **WHEN** se busca en `dist/index.html`
- **THEN** no aparece «WordPress» y el capítulo de 2022 dice «Clientes de México y Panamá»

#### Scenario: La nota de la ficha técnica
- **WHEN** se abre `/blog/ficha-tecnica-de-un-ingeniero/`
- **THEN** dice que las cifras declaradas son las del CV y no dice que las cifras de empresas queden fuera
