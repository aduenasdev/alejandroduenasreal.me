## ADDED Requirements

### Requirement: Gráficos de las notas
Un gráfico de una nota SHALL ser HTML y CSS dentro de la nota, con una fila por medida: su nombre, su barra y su cifra
escrita. MUST leerse sin JavaScript y en los dos temas, y SHALL usar el gris de contexto para todas las filas salvo la
que importa, en verde. Sus cifras MUST coincidir con los datos enlazados de la nota.

#### Scenario: Quién para a un agente
- **WHEN** se abre `/blog/quien-para-a-un-agente/`
- **THEN** el gráfico tiene cinco filas cuyas cifras suman 1.184, y solo «El agente la da por terminada» va en verde

#### Scenario: Sin JavaScript
- **WHEN** se abre `/blog/un-arreglo-dice-que-arregla/` con JavaScript desactivado
- **THEN** se ven las cuatro filas del gráfico con sus cifras: 92, 69, 20 y 16
