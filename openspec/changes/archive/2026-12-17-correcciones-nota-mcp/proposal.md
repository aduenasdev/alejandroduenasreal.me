## Por qué

La nota «MCP dentro del arnés» se publicó el 17-12-2026 (PR #43), pero llevaba `fecha: 2026-12-23`: la web y sus datos
estructurados (`datePublished`) dicen que se publicó seis días después de que se pudiera leer. Y nombra FTChart en
presente («los guardrails van en esa línea»), cuando en la trayectoria de la portada es un trabajo que terminó en junio
de 2026.

## Qué cambia

Solo la nota `src/content/blog/2026-12-17-mcp-dentro-del-arnes.md`:

- **Fecha real:** `fecha: 2026-12-17`, y el fichero pasa de `2026-12-23-…` a `2026-12-17-…`. El `slug` no cambia, así
  que la URL `/blog/mcp-dentro-del-arnes/` sigue igual.
- **Fuera el párrafo de FTChart** del apartado «Que una página no le dé órdenes». La nota queda en texto genérico.

## Qué queda fuera

- La evidencia técnica de la nota (pruebas del hook y experimento reproducible): va en otro cambio.
- El título de la nota.
- Las demás notas: «Hola, soy Alejandro» ya habla de FTChart en pasado.
