## Por qué

El capítulo de 2022 de la trayectoria menciona «un SaaS sobre WordPress para una constructora de EE. UU.». No está
en el CV en español (`cv-es.html`). Para ese periodo, el CV solo tiene dos proyectos:

- **Global Enterprise & Solutions** (Panamá, mar 2022 → oct 2023): logística para la Zona Libre de Colón, con API en
  Java/Spring Boot, servicios en Node.js y Python, frontend en Next.js, AWS con Terraform, Docker y CI/CD, y preventa
  técnica;
- **TravelAsist** (México, oct 2023 → ene 2024): SaaS turístico con más de 86.000 hoteles, en PHP/Symfony y Vue.js.

El cambio ya estaba en el PR #38, que dejó de fusionarse limpio sobre `main` y se cerró. Se rehace aquí, encima de la
serie de la auditoría.

## Qué cambia

En `src/data/perfil.ts`, el capítulo de 2022:

- `donde`: «Freelance a tiempo parcial, en paralelo · México y Panamá». Sin EE. UU.: el cliente de EE. UU. de ese
  periodo era el del SaaS sobre WordPress. FTChart, también de EE. UU., tiene su propio capítulo desde 2025.
- `texto`: «Logística para la Zona Libre de Colón (Spring Boot, Node.js, Python y Next.js; AWS con Terraform, Docker y
  CI/CD) y un SaaS de viajes con más de 86.000 hoteles (PHP/Symfony y Vue.js). Preventa técnica: propuesta de
  arquitectura, estimación y PoC.»

El puesto y las fechas no cambian.

## Qué queda fuera

El resto de lo que traía el #38: las cifras aparte en las tarjetas, el orden de la segunda cinta y los cambios en «La
ficha técnica de un ingeniero». No se rehace.
