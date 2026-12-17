## MODIFIED Requirements

### Requirement: Contenido publicable
La portada MUST NOT nombrar los productos, las webs ni los clientes del empleador actual, ni inventar puestos ni poner
una ciudad. El nombre del empleador sí se dice, como pide `identidad`. Solo FTChart, Vaquify y el proyecto propio
soberquant pueden nombrarse y enlazarse.

#### Scenario: Revisión del contenido
- **WHEN** Alejandro revisa la vista previa de un PR
- **THEN** la portada no nombra productos, webs ni clientes del empleador actual, no enlaza más proyectos que FTChart, Vaquify y soberquant, y el puesto actual es el del CV
