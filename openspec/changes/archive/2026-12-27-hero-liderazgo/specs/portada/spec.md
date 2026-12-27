## MODIFIED Requirements

### Requirement: Presentación inmediata
La portada SHALL mostrar, sin hacer scroll en móvil, tableta y escritorio: el nombre, la ubicación («Valencia · remoto o
híbrido»), el estado («Abierto a liderazgo técnico e IA aplicada»), el H1 que fija `identidad`, el párrafo de entrada y
los botones «Escríbeme» y «Ver mi trabajo». En escritorio SHALL verse también la tarjeta de la foto.

#### Scenario: Escritorio
- **WHEN** se abre a 1440×900
- **THEN** se ven todos esos elementos sin hacer scroll

#### Scenario: Móvil pequeño
- **WHEN** se abre a 360×740 o a 390×844
- **THEN** los botones «Escríbeme» y «Ver mi trabajo» se ven enteros sin hacer scroll

### Requirement: Contenido publicable
La portada MUST NOT nombrar los productos, las webs ni los clientes del empleador actual, ni inventar puestos ni dar
una dirección: la ubicación es la ciudad, Valencia. El nombre del empleador sí se dice, como pide `identidad`. Solo
FTChart, Vaquify y el proyecto propio soberquant pueden nombrarse y enlazarse.

#### Scenario: Revisión del contenido
- **WHEN** Alejandro revisa la vista previa de un PR
- **THEN** la portada no nombra productos, webs ni clientes del empleador actual, no enlaza más proyectos que FTChart, Vaquify y soberquant, y el puesto actual es el del CV

### Requirement: Datos estructurados
La portada SHALL llevar JSON-LD `Person` con nombre, `jobTitle`, URL, imagen, ciudad y país (`Valencia`, `ES`), `sameAs`
(LinkedIn y GitHub) y `knowsAbout`.

#### Scenario: Validar el JSON-LD
- **WHEN** se lee el `<script type="application/ld+json">` de la portada
- **THEN** es JSON válido de tipo `Person` y `address` solo tiene `addressLocality: "Valencia"` y `addressCountry: "ES"`
