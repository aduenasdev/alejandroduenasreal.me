## Por qué

Publicar la nota de la semana del 7 de diciembre sobre la calidad y el arnés de un agente de código. Sustituye a la
nota de liderazgo, que se retira (PR #34 cerrado). Da datos propios sobre cómo se comprueba el trabajo de un agente,
que es lo que piden las ofertas de arquitectura de IA y de Tech Lead.

## Qué cambia

Nueva nota en español `src/content/blog/2026-12-07-la-calidad-no-la-pone-el-bucle.md`
(`tipo: analisis`, fecha `2026-12-07`, `borrador: false`), con su script y sus datos:

- **Tesis:** el bucle de un agente termina cuando deja de pedir herramientas, no cuando el trabajo está bien; la calidad
  la ponen las capas que hay alrededor, y cada una tapa lo que la anterior deja pasar.
- **Estructura:**
  1. Apertura (enlaza «Quién para a un agente»).
  2. *Qué medí* (periodo, definiciones, script y datos).
  3. *Lo que salió* (tabla) y tres hallazgos: fallos que solo estaban en el texto, tareas con código cerradas sin
     comprobar el último cambio, y mutantes.
  4. *El arnés, por capas* (tabla).
  5. *Lo que cambio con esto* y *Límites de estos datos*.
  6. Cierre hacia `/#hablemos`.
- **Cifras:** las calcula `scripts/medir-comprobaciones.py` sobre las sesiones de Claude Code del 7-nov al 6-dic de
  2026; los recuentos están en `docs/blog/datos/comprobaciones-2026-12.json` (una fila por sesión, solo recuentos).
- **Fuentes:** el script y los datos de este repositorio, y la documentación oficial de hooks de Claude Code.

## Qué queda fuera

- Rutas, órdenes, encargos o contenido de las sesiones: solo recuentos.
- Nombres de clientes, de proyectos privados o de su código.
- Portada ilustrada: la tarjeta usa la trama del tipo `analisis`.
