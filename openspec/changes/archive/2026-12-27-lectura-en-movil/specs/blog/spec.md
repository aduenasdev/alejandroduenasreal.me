## MODIFIED Requirements

### Requirement: Tablas de las notas legibles
Las tablas del cuerpo de las notas SHALL tener una cabecera con fondo propio y en negrita, y filas alternas
sombreadas, en los dos temas. Una tabla que no quepa en la columna SHALL desplazarse dentro de su caja, que MUST poder
recibir el foco del teclado y llevar un nombre accesible.

#### Scenario: Tabla de día
- **WHEN** se abre en día una nota con tabla
- **THEN** la cabecera tiene un fondo distinto del de la página y las filas pares van sombreadas

#### Scenario: Con teclado
- **WHEN** se llega con Tab a una tabla más ancha que la pantalla y se pulsa la flecha derecha
- **THEN** la tabla se desplaza y la página no

## ADDED Requirements

### Requirement: Aviso de contenido a los lados
Una tabla o un bloque de código de una nota que no quepa en la columna SHALL mostrar una sombra en el borde por donde
queda contenido, sin JavaScript y en los dos temas. Al llegar al final, la sombra de ese borde MUST desaparecer.

#### Scenario: Código sin desplazar
- **WHEN** se abre `/blog/mcp-dentro-del-arnes/` a 390 px
- **THEN** los bloques de código que no caben llevan sombra en el borde derecho y no en el izquierdo

#### Scenario: Tabla que cabe
- **WHEN** se abre a 1440 px una nota con una tabla que cabe
- **THEN** la tabla no lleva sombra en ningún borde
