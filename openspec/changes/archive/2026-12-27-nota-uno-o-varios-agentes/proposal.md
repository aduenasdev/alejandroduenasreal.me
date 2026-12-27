## Por qué

Muchos equipos dudan entre un solo agente y varios con papeles repartidos. La guía de Anthropic de octubre de 2026
propone juntarlos salvo en casos concretos. Un mes de sesiones propias de Claude Code permite ver cuánto se delega de
verdad y para qué.

## Qué cambia

Nueva nota en español `src/content/blog/2026-12-29-uno-o-varios-agentes.md` (`tipo: analisis`, serie «Agentes en
producción», fecha `2026-12-29`):

- **Tesis:** por defecto, un agente; delegar compensa en casos concretos. 66 de 97 sesiones no lanzaron ningún subagente.
- **Estructura:** lo que ya se sabía; qué medí; lo que salió (gráfico y tabla por finalidad); para qué delegué y qué
  dice la guía; cómo lo decido ahora; límites de estos datos.
- **Cifras propias**, medidas el 21 de diciembre con `scripts/medir-delegaciones.py` y guardadas en
  `docs/blog/datos/delegaciones-2026-12.json`, sin rutas, encargos ni contenido. Fuentes externas: dos artículos de
  Anthropic y un estudio en arXiv.
- **Portada** hecha con código: `scripts/portadas/uno-o-varios.py`.

## Qué queda fuera

- Decir si delegar salió mejor: no se repitió ninguna tarea con y sin subagentes.
- Calcular el coste en euros.
- Nombres de clientes o de proyectos privados.
- Cambios en la plantilla o en otras notas.
