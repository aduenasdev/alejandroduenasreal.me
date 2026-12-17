## ADDED Requirements

### Requirement: Capítulos atenuados legibles
En escritorio, los capítulos de la trayectoria que no están en el centro MAY atenuarse, pero su texto MUST seguir
cumpliendo WCAG AA en los dos temas.

#### Scenario: Capítulo lejos del centro
- **WHEN** se ve la trayectoria a 1440 px con JavaScript, en noche o en día
- **THEN** los capítulos que no están en el centro tienen opacidad 0,8 o más, y el texto de su cuerpo llega al menos a 4,5:1

### Requirement: Página actual en los dos menús
El menú de escritorio y el compacto (móvil y tableta) SHALL marcar la página actual con `aria-current="page"`.

#### Scenario: En «Cómo se hace» a 390 px
- **WHEN** se abre `/como-se-hace/` a 390 px
- **THEN** el enlace «Cómo se hace» del menú compacto lleva `aria-current="page"`
