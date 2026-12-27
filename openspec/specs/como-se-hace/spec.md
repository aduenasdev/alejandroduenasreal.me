# como-se-hace Specification

## Purpose

Demostrar con datos reales cómo se especifica, comprueba y despliega la propia web, y quién decide en cada paso.

## Requirements

### Requirement: Datos del despliegue
La página SHALL mostrar el commit corto (enlazado a GitHub), la fecha del build, el enlace a la ejecución de Actions y
la insignia de estado del workflow. En un build local SHALL mostrar «local».

#### Scenario: Tras un merge
- **WHEN** se fusiona un PR y termina el despliegue
- **THEN** la página muestra el hash corto de ese merge, enlazado a su commit

#### Scenario: Build local
- **WHEN** se compila sin `PUBLIC_COMMIT`
- **THEN** el commit y la ejecución muestran «local»

### Requirement: Circuito
La página SHALL incluir un diagrama propio (HTML y CSS, sin imágenes) de Alejandro → agentes → repositorio → PR → CI →
vista previa → merge → producción, horizontal en escritorio y vertical en móvil, sin desbordamiento.

#### Scenario: Móvil
- **WHEN** se ve a 390 px
- **THEN** el circuito va en vertical y no hay desbordamiento horizontal

### Requirement: Workflow real
La página SHALL mostrar el contenido de `.github/workflows/ci-cd.yml` leído en el build, de forma que nunca se
desincronice del fichero.

#### Scenario: Cambia el workflow
- **WHEN** un PR modifica `ci-cd.yml`
- **THEN** la vista previa de ese PR ya enseña el fichero nuevo, sin tocar la página

### Requirement: Quién decide
La página SHALL explicar los cuatro pasos (proponer, construir, comprobar, publicar), qué hace el agente y qué decide
Alejandro, que el agente nunca fusiona y que Alejandro fusiona en otra sesión, nunca en la misma en que se abrió el PR.

#### Scenario: Leer los pasos
- **WHEN** se lee «Cuatro pasos, y quién decide en cada uno»
- **THEN** cada paso tiene una columna «El agente» y otra «Yo», y el paso «Publicar» dice que el agente nunca fusiona

#### Scenario: Revisión en frío
- **WHEN** se lee la columna «Yo» del paso «Publicar»
- **THEN** dice que Alejandro fusiona en otra sesión, nunca en la misma en que se abrió el PR

### Requirement: Comprobaciones, vuelta atrás, notas del blog y coste
La página SHALL incluir la tabla de comprobaciones de cada PR, la vuelta atrás en dos niveles, el ciclo de una nota del
blog con sus reglas y el coste («0 €, más el dominio»).

#### Scenario: Recorrer la página
- **WHEN** se recorre la página de arriba abajo
- **THEN** aparecen la tabla de 4 comprobaciones, el revert y el rollback, los 4 pasos de una nota y el coste

### Requirement: Enlazada
La página SHALL enlazarse desde el menú, el pie de todas las páginas y la pregunta sobre despliegue de la portada.

#### Scenario: Desde la portada
- **WHEN** se abre la portada
- **THEN** el menú, el pie y la respuesta «¿Sabe desplegar y operar lo que construye?» enlazan a `/como-se-hace/`

### Requirement: Cifras del trabajo con agentes
La página SHALL incluir una sección «Medido» con las cifras de los PR fusionados de este repositorio en los últimos 90 días: PR fusionados, porcentaje con especificación de OpenSpec, mediana de horas hasta fusionar, mediana de commits tras abrir el PR, revertidos y cerrados sin fusionar. Las cifras MUST calcularse en el build con `scripts/metricas.py` y la API de GitHub, sin contar los bots, y la sección SHALL decir el periodo con sus fechas.

#### Scenario: Tras un merge
- **WHEN** se fusiona un PR y la CI compila la web
- **THEN** la sección «Medido» enseña las cifras recalculadas y el periodo con sus fechas de inicio y fin

#### Scenario: Sin acceso a la API de GitHub
- **WHEN** el cálculo de las cifras falla en la CI
- **THEN** el build no falla, la ejecución deja un aviso y la página enseña las cifras de `src/data/agentes.json` con su fecha

#### Scenario: Una cifra que no se puede medir
- **WHEN** ningún PR tiene revisiones formales en GitHub
- **THEN** la página no enseña «aceptados a la primera» y explica por qué no existe esa cifra

#### Scenario: Móvil
- **WHEN** se ve la sección a 390 px
- **THEN** las cifras van en una columna y no hay desbordamiento horizontal

### Requirement: Mediana hasta fusionar legible
La mediana hasta fusionar de «Medido» SHALL enseñarse en horas y, si baja de una hora, en minutos aproximados, porque
`metricas.py` la redondea a décimas de hora.

#### Scenario: Mediana por debajo de una hora
- **WHEN** `metricas.py` da 0,3 horas de mediana hasta fusionar
- **THEN** la sección enseña «≈ 18 min» y no «0,3 h»

#### Scenario: Mediana de una hora o más
- **WHEN** `metricas.py` da 2,5 horas de mediana hasta fusionar
- **THEN** la sección enseña «2,5 h»

### Requirement: La revisión, contada como es
La página MUST NOT decir que los PR se revisan o fusionan en la misma sesión en que se abren: SHALL decir que se
fusionan en otra sesión, tras mirar la vista previa y el diff.

#### Scenario: Texto de «Medido»
- **WHEN** se lee el párrafo bajo las cifras de «Medido»
- **THEN** no aparece «en cuanto el agente los abre» y sí que los fusiono en otra sesión

### Requirement: Datos estructurados de la página
«Cómo se hace» SHALL llevar JSON-LD `WebPage` con nombre, descripción, URL, idioma `es-ES` y autor.

#### Scenario: Validar el JSON-LD
- **WHEN** se lee el JSON-LD de `/como-se-hace/`
- **THEN** es JSON válido de tipo `WebPage` con `author` de tipo `Person`

### Requirement: El workflow avisa de que se desplaza
El bloque con `ci-cd.yml` SHALL decir en su cabecera cuántas líneas tiene y mostrar una sombra en el borde por donde
queda contenido, sin JavaScript.

#### Scenario: Bloque al principio
- **WHEN** se abre `/como-se-hace/` y el bloque está sin desplazar
- **THEN** su cabecera dice «· N líneas» y el borde inferior lleva sombra

### Requirement: Llamada a mitad de página
«Cómo se hace» SHALL ofrecer, después de «Medido», un enlace a «Hablemos» con una frase sobre el circuito. MUST NOT
prometer un plazo de respuesta.

#### Scenario: Leer hasta «Medido»
- **WHEN** se llega al final de «Medido»
- **THEN** el bloque siguiente enlaza a `/#hablemos` y no dice ningún plazo en horas o días

### Requirement: Glosario
«Cómo se hace» SHALL tener un glosario, enlazado desde su introducción, con al menos agente de código, OpenSpec, PR,
fusionar, CI, vista previa, vuelta atrás y DORA. Lo que diga de un tercero MUST coincidir con su fuente enlazada.

#### Scenario: Desde la introducción
- **WHEN** se pulsa «glosario» en la introducción
- **THEN** la página baja a la sección «Glosario», con los ocho términos

### Requirement: Periodos distintos, explicados
«Medido» SHALL decir por qué su número de PR no es el de la nota «Cuánta especificación necesita cada cambio», con el
periodo que cubre la nota y un enlace a ella.

#### Scenario: Comparar las dos cifras
- **WHEN** se lee el texto bajo las cifras de «Medido»
- **THEN** dice que los 50 PR de la nota van del 21 de noviembre al 17 de diciembre de 2026 y que la página cuenta los últimos 90 días
