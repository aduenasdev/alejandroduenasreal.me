## ADDED Requirements

### Requirement: Tipo distinguible sin color
La marca del tipo de cada nota, en la tarjeta y en la nota, SHALL tener una forma propia además de su color: guía,
cuadrado; opinión, círculo; análisis, rombo; caso, triángulo.

#### Scenario: Guía y opinión de noche
- **WHEN** se abre `/blog/` en noche, donde guía y opinión comparten verde
- **THEN** la marca de una guía es un cuadrado y la de una opinión, un círculo

### Requirement: Tablas de las notas legibles
Las tablas del cuerpo de las notas SHALL tener una cabecera con fondo propio y en negrita, y filas alternas
sombreadas, en los dos temas.

#### Scenario: Tabla de día
- **WHEN** se abre en día una nota con tabla
- **THEN** la cabecera tiene un fondo distinto del de la página y las filas pares llevan `fondo-2`

### Requirement: Título de la tarjeta al pasar
Al pasar el puntero por una tarjeta de nota, su título SHALL subrayarse en verde.

#### Scenario: Pasar por una tarjeta
- **WHEN** el puntero está sobre una tarjeta de `/blog/`
- **THEN** su título aparece subrayado
