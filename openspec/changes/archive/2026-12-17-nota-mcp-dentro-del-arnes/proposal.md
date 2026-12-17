## Por qué

Los equipos que conectan servidores MCP a sus agentes preguntan qué controles los cubren. Las cuatro notas anteriores de
la serie «Agentes en producción» son mediciones con la misma forma; esta es una guía: parte de lo que busca el lector y
dice qué pondría, lo que cuesta y lo que no arregla. Además, cumple en parte la promesa de «Hola, soy Alejandro» de
escribir sobre defensas frente a la inyección de instrucciones por MCP.

## Qué cambia

Nueva nota en español `src/content/blog/2026-12-23-mcp-dentro-del-arnes.md` (`tipo: guia`, fecha `2026-12-23`,
`borrador: false`), con su portada (`src/assets/blog/mcp-dentro-del-arnes.webp`, hecha con IA de imágenes):

- **Tesis:** un servidor MCP saca al agente del arnés que mira al repositorio. Lo que se pone depende de lo que se
  busque, y cada capa tiene un coste y un límite.
- **Estructura:**
  1. Una escena: el agente lee una incidencia que le pide subir el `.env` a un enlace.
  2. *El problema*: la trifecta letal de Simon Willison y dos complicaciones (cada capa con su sintaxis; las
     anotaciones de una herramienta no son una garantía).
  3. *Según lo que busques*, cinco apartados con la voz del lector («Quiero que lea, pero que no actúe»…), cada uno con
     *Lo que pondría*, *Lo que cuesta* y *Lo que no arregla*. Lleva la configuración de permisos y un hook `PreToolUse`
     de ejemplo, probado.
  4. *Para decidir* (tabla) y *Por dónde empezaría mañana*.
- **Sin cifras propias.** Las fuentes son la documentación oficial de Claude Code (hooks, permisos, MCP, configuración
  gestionada y modos de permisos), la especificación de MCP del 28-07-2026 y el artículo de Simon Willison de junio de
  2025. Enlaza a tres notas de la serie.

Además, `docs/blog/PLANTILLA.md`:

- admite portadas hechas con IA de imágenes, con las mismas reglas que las de código (dos tintas, papel noche, trama y
  grano, sin texto) y una revisión a mano antes de subirlas. Lo que lleva texto exacto se sigue haciendo con código;
- deja que las guías y las opiniones vayan sin cifras propias, con sus fuentes enlazadas. Las notas de análisis y de
  caso siguen llevando al menos una cifra con fuente, y todas un diagrama o una tabla.

## Qué queda fuera

- Medir las llamadas MCP de mis sesiones: el script y los datos se quedan fuera del repositorio por si sirven para otra
  nota.
- Nombres de clientes, de proyectos privados o de su código. FTChart se nombra con lo que ya dice la portada.
- Cambios en la configuración de la web o en otras notas. Enlazar esta nota desde «Hola, soy Alejandro» va en otro
  cambio, cuando esté publicada.
