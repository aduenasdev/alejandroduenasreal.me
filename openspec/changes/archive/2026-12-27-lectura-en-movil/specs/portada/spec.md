## REMOVED Requirements

### Requirement: Menú compacto en una línea
**Reason**: en móvil escondía «Notas» y «Cómo se hace» fuera de la pantalla.
**Migration**: lo sustituye «Menú compacto entero»: sin desplazamiento, el enlace con foco siempre se ve.

## ADDED Requirements

### Requirement: Menú compacto entero
En móvil y tableta, el menú compacto SHALL enseñar todos sus enlaces a la vez, sin desplazamiento horizontal. Si no caben
en una línea, SHALL ocupar dos como mucho. Cada enlace MUST medir al menos 24 px de alto.

#### Scenario: Móvil
- **WHEN** se abre `/blog/` a 360 px o a 390 px
- **THEN** se ven enteros los seis enlaces, también «Notas» y «Cómo se hace», en dos líneas como mucho

#### Scenario: Tableta
- **WHEN** se abre `/blog/` a 768 px
- **THEN** los seis enlaces caben en una línea
