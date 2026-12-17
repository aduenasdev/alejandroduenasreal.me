## ADDED Requirements

### Requirement: Mediana hasta fusionar legible
La mediana hasta fusionar de «Medido» SHALL enseñarse en horas y, si baja de una hora, en minutos aproximados, porque
`metricas.py` la redondea a décimas de hora.

#### Scenario: Mediana por debajo de una hora
- **WHEN** `metricas.py` da 0,3 horas de mediana hasta fusionar
- **THEN** la sección enseña «≈ 18 min» y no «0,3 h»

#### Scenario: Mediana de una hora o más
- **WHEN** `metricas.py` da 2,5 horas de mediana hasta fusionar
- **THEN** la sección enseña «2,5 h»

### Requirement: La revisión, contada como es
La página MUST NOT decir que los PR se revisan o fusionan en la misma sesión en que se abren: SHALL decir que se
fusionan en otra sesión, tras mirar la vista previa y el diff.

#### Scenario: Texto de «Medido»
- **WHEN** se lee el párrafo bajo las cifras de «Medido»
- **THEN** no aparece «en cuanto el agente los abre» y sí que los fusiono en otra sesión
