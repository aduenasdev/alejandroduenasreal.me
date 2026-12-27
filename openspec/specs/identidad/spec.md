# identidad Specification

## Purpose

Qué paleta, qué contacto y qué datos personales y laborales enseña la web.

## Requirements

### Requirement: Paleta de un solo verde
La web SHALL usar en los dos temas una tinta casi negra o casi blanca, una gama de grises y un único verde de señal.
MUST NOT quedar amarillo en la interfaz, el icono ni la imagen para compartir. Todo el texto MUST cumplir WCAG AA.

#### Scenario: Sin amarillo
- **WHEN** se busca `ffc72c` en `src/`, `public/favicon.svg` y `scripts/og.html`
- **THEN** no aparece

### Requirement: Contacto solo por correo
La portada SHALL ofrecer el correo (enlace y botón de copiar) como única vía de contacto propia. MUST NOT ofrecer un
CV para descargar ni un botón que imprima la página.

#### Scenario: Sin botón de CV
- **WHEN** se abre `/`
- **THEN** no hay ningún botón ni enlace «CV»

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

### Requirement: Titular
El H1 de la portada SHALL ser «Llevo agentes de IA a producción con la calidad, el coste y los datos bajo control.», y la
imagen para compartir MUST decir lo mismo. El párrafo de entrada MUST NOT repetir el titular. MUST NOT presentar el
liderazgo de equipos como el puesto actual: el liderazgo se cuenta en pasado (Team Leader de Viajando).

#### Scenario: Titular
- **WHEN** se abre `/` a 1440×900
- **THEN** el H1 completo se ve sin hacer scroll

### Requirement: Crédito del diseño fuera del pie
El crédito de la composición SHALL ir en «Cómo se hace» y en el README, con autor, enlace a la obra, licencia
CC BY 4.0 y los cambios hechos. El pie de las páginas MUST NOT llevarlo.

#### Scenario: Crédito
- **WHEN** se abre `/como-se-hace/`
- **THEN** al final aparece el crédito con el enlace a la obra y a la licencia, y el pie de `/` no lo lleva

### Requirement: Trayectoria con FTChart
La trayectoria SHALL tener 7 capítulos en orden cronológico por fecha de inicio, con FTChart como capítulo propio
(«Consultor de IA y desarrollador full-stack», jun 2025 → jun 2026) entre los dos de Pangeanic, más «Las tres capas, a la vez». Sin JavaScript
MUST verse los 8 bloques.

#### Scenario: Etiqueta y orden
- **WHEN** se abre `/` a 1440×900
- **THEN** la etiqueta dice «Capítulo 01 / 08» y los capítulos empiezan en 2009, 2014, 2021, 2022, 2024, 2025 y 2026

### Requirement: Datos del despliegue sin Actions
Mientras un build no salga de una ejecución de GitHub Actions, «Cómo se hace» SHALL decirlo con texto («Ninguna:
desplegado a mano» y «Sin ejecuciones todavía») y MUST NOT mostrar la insignia del workflow.

#### Scenario: Despliegue a mano
- **WHEN** se compila sin `PUBLIC_RUN_URL`
- **THEN** la página no tiene ninguna imagen rota y no enlaza a `badge.svg`

### Requirement: Disponibilidad y fechas como en el CV
La píldora de la foto SHALL decir lo mismo que el estado de la portada («Abierto a liderazgo técnico e IA aplicada») y
MUST NOT decir «Disponible». El capítulo de 2022 SHALL llamarse como en el CV («Desarrollador Full Stack y Consultor de
IA», Freelance) y acabar en ene 2024.

#### Scenario: Píldora y capítulo 2022
- **WHEN** se abre `/`
- **THEN** la página no contiene «Disponible», la píldora de la foto dice «Abierto a liderazgo técnico e IA aplicada» y el capítulo de 2022 dice «Desarrollador Full Stack y Consultor de IA» y «mar 2022 → ene 2024»

### Requirement: Hoy, antes y lo que busca, como en LinkedIn y el CV
La web SHALL dar el puesto actual como en el CV y en LinkedIn («Machine Learning Developer» en Pangeanic, que
también hace de arquitecto de IA y de software) y el liderazgo como experiencia pasada. Lo que busca SHALL ir en el
estado de la portada, nunca como si fuera su puesto. «Sénior» MAY describir la experiencia, no el puesto. MUST NOT
aparecer «Developer Machine Learning».

#### Scenario: Puesto y búsqueda
- **WHEN** se abre `/`
- **THEN** el capítulo de 2026 dice «Machine Learning Developer», el último bloque de la trayectoria dice «Las tres capas, a la vez» y la página no contiene «Developer Machine Learning» ni «Lidero equipos»

### Requirement: Imagen para compartir con versión
La URL de `og:image` y la `image` del JSON-LD SHALL llevar una versión que dependa del contenido de `public/og.png`,
para que las redes vuelvan a descargarla cuando cambie. Con la misma imagen, la URL MUST ser la misma en cada build.

#### Scenario: Versión por contenido
- **WHEN** se compila la web
- **THEN** `og:image` es `https://alejandroduenasreal.me/og.png?v=` seguido de los 8 primeros caracteres hexadecimales del SHA-256 de `public/og.png`, y la `image` del JSON-LD es la misma URL

### Requirement: Iconos para los buscadores
Todas las páginas SHALL declarar el icono «AD» en ICO (con 48 px), en SVG y en PNG cuadrado de 192 px. `/favicon.ico`
MUST responder 200, para los rastreadores que lo buscan ahí por defecto.

#### Scenario: Iconos declarados y servidos
- **WHEN** se abre `/`
- **THEN** el `<head>` lleva `rel="icon"` hacia `/favicon.ico`, `/favicon.svg` y `/favicon-192.png`, y las tres URL responden 200

### Requirement: Imagen para compartir legible en miniatura
`public/og.png` SHALL medir 1200×630, pesar menos de 100 KB y generarse con código desde `scripts/og.html`. Ningún
texto MUST quedar cortado por los bordes ni tapado por otro elemento, y ninguno SHALL medir menos de 20 px en la
plantilla. Como su URL lleva la versión del contenido, SHALL servirse con caché de un año.

#### Scenario: Peso y tamaño
- **WHEN** se lee `public/og.png`
- **THEN** mide 1200×630 y pesa menos de 100 KB

#### Scenario: Nada cortado
- **WHEN** se mira `public/og.png`
- **THEN** el nombre, la píldora, el titular completo, las cuatro etiquetas y el dominio se ven enteros, sin solaparse

#### Scenario: Caché
- **WHEN** se pide `/og.png` en producción
- **THEN** la respuesta lleva `Cache-Control: public, max-age=31536000, immutable`

### Requirement: Formas de color con contraste
Las tintas de capa `prod`, `lid` e `ia`, que se usan en barras y formas, MUST llegar al menos a 3:1 sobre `fondo`,
`fondo-2` y `tarjeta` en los dos temas.

#### Scenario: Gris de día
- **WHEN** la página está en día
- **THEN** `--prod` es `#8a8a8a`, a 3,16:1 sobre `fondo-2` (`#f4f5f4`)
