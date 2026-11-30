## Por qué

Una nota de análisis con datos propios sobre quién cierra cada tarea cuando se trabaja con un agente de código: el
propio agente, una regla o la persona. Sigue la serie «Agentes en producción».

## Qué cambia

- Nota nueva `src/content/blog/2026-11-30-quien-para-a-un-agente.md` (`tipo: analisis`, `borrador: false`).
  - **Tesis:** el agente da por terminadas casi nueve de cada diez tareas (1.030 de 1.184), así que su «hecho» no puede
    ser la última palabra.
  - **Estructura:** apertura · Qué medí · Quién cierra la tarea · Qué hace el agente cuando algo falla · Lo que hago con
    esto · Límites de estos datos.
  - **Fuentes:** datos propios y la documentación oficial de
    [permisos](https://code.claude.com/docs/en/permissions) y [hooks](https://code.claude.com/docs/en/hooks) de Claude
    Code y de [protección de push](https://docs.github.com/es/code-security/concepts/secret-security/push-protection) de
    GitHub.
- Datos propios comprobables: `scripts/medir-paradas.py` y `docs/blog/datos/paradas-2026-11.json` (67 filas, una por
  sesión, del 28-10 al 28-11-2026; solo recuentos).

## Qué queda fuera

- Si el resultado de cada tarea era correcto: la nota lo da como no medido.
- Portada ilustrada: la tarjeta usa la trama del tipo.
