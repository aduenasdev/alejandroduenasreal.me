## MODIFIED Requirements

### Requirement: Gráficos de las notas
Un gráfico de una nota SHALL ser HTML y CSS dentro de la nota, con una fila por medida: su nombre, su barra y su cifra
escrita. MUST leerse sin JavaScript y en los dos temas, y SHALL usar el gris de contexto para todas las filas salvo la
que importa, en verde. Sus cifras MUST coincidir con los datos enlazados de la nota. Sus barras MUST estar quietas: cada
una empieza donde empieza su nombre y mide su porcentaje de la pista, sin heredar animaciones de otras partes de la web.

#### Scenario: Quién para a un agente
- **WHEN** se abre `/blog/quien-para-a-un-agente/`
- **THEN** el gráfico tiene cinco filas cuyas cifras suman 1.184, y solo «El agente la da por terminada» va en verde

#### Scenario: Sin JavaScript
- **WHEN** se abre `/blog/un-arreglo-dice-que-arregla/` con JavaScript desactivado
- **THEN** se ven las cuatro filas del gráfico con sus cifras: 92, 69, 20 y 16

#### Scenario: Barras quietas
- **WHEN** se mide la posición de las barras de un gráfico y se vuelve a medir 20 segundos después
- **THEN** no se han movido, y cada barra empieza en el mismo borde que el nombre de su fila

## ADDED Requirements

### Requirement: Bloques de texto que caben
Un bloque marcado como `text` en una nota (una ficha, un mensaje) SHALL partir sus líneas al ancho de la columna, sin
desplazamiento horizontal, en móvil y en escritorio. Los bloques de código de un lenguaje MAY seguir desplazándose.

#### Scenario: La ficha de nivel 1 del semáforo
- **WHEN** se abre `/blog/semaforo-de-especificacion/` a 390 px y a 1440 px
- **THEN** el bloque de la ficha no tiene desplazamiento horizontal y se leen sus cuatro reglas CUANDO y ENTONCES enteras
