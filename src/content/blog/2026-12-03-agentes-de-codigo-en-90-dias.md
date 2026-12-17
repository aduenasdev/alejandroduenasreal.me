---
titulo: Cómo metería agentes de código en un equipo en 90 días
descripcion: "Un plan por fases para que un equipo trabaje con agentes de código sin perder el control: línea de partida, piloto, barreras comunes y datos."
fecha: 2026-12-03
slug: agentes-de-codigo-en-90-dias
tipo: guia
serie: Agentes en producción
portada: ../../assets/blog/agentes-de-codigo-en-90-dias.webp
portadaAlt: "Ilustración isométrica: un pedestal con una regla y un gráfico de barras precede a tres terrazas escalonadas, cada una mayor que la anterior; en la primera, unas pocas personas y un robot trabajan tras una valla, y en la última, varios grupos de personas y robots dentro de un recinto amplio."
etiquetas: [agentes, adopción, equipos, métricas, plan]
cierre: "¿Estás haciendo algo parecido en tu equipo y quieres contrastarlo?"
borrador: false
---

Se pueden adoptar agentes de código comprando licencias para todo el equipo y esperando a
ver qué pasa. El riesgo es que, al cabo de unos meses, cada persona los use a su manera, nadie sepa si han ayudado y la
primera incidencia seria decida por todos. Hay otra forma: tratarlo como cualquier cambio importante en un equipo, por
fases y con un criterio para pasar de una a otra.

Esto es un plan, no un resultado. Parte la uso ya en esta web: reglas escritas, especificación, PR, CI y mi aprobación
antes de publicar, y lo enseño en [Cómo se hace](/como-se-hace/). El resto es lo que pondría en un equipo, y los
criterios para pasar de fase son míos: cada equipo debería fijar los suyos antes de empezar.

## Por qué hace falta un plan

Según el [resumen de DORA 2025](https://blog.google/technology/developers/dora-report-2025/), el 90 % de los
profesionales del desarrollo de software ya usa IA, y un 30 % confía en ella poco (23 %) o nada (7 %). El uso ya está
ahí. Lo que no llega con las licencias son las reglas, la revisión y los datos para decidir.

## Las fases

| Fase | Qué se hace | Qué tiene que cumplirse para pasar |
|---|---|---|
| Antes del día 1 · Línea de partida | Elegir el repositorio y medir su último trimestre | Las métricas están calculadas y el equipo conoce las señales de parada |
| Días 1-30 · Piloto | Dos o tres voluntarios, un repositorio de riesgo bajo y las barreras básicas puestas | Cero fusiones sin revisión de una persona y cada excepción, apuntada |
| Días 31-60 · Barreras comunes | Lo que funcionó pasa al repositorio y a la CI, para personas y agentes | Cada barrera se ha probado a propósito y ha bloqueado lo que debía |
| Días 61-90 · Ampliación | Uno o dos equipos más, con las mismas barreras, y una decisión con datos | Las reversiones y los fallos no superan los de la línea de partida |

### Antes del día 1: saber de dónde se parte

- **Un repositorio de riesgo bajo.** Herramientas internas o documentación antes que pagos o datos de clientes.
- **Su último trimestre, medido:** tiempo hasta fusionar, tiempo de revisión, PR revertidos en los 30 días siguientes y
  fallos en producción. Cada repositorio se compara consigo mismo: uno de herramientas internas y uno de pagos no se
  parecen en nada.
- **Las señales de parada, acordadas.** Es más fácil decidirlas antes de que pase algo.

### Días 1-30: un piloto pequeño y voluntario

- **Voluntarios, no obligados.**
- **Reglas escritas el primer día.** Un `AGENTS.md` con cómo se trabaja en ese repositorio, y permisos claros: leer el
  código, libre; modificar, con aprobación; secretos y producción, nunca.
- **Las barreras que no pueden esperar.** El agente trabaja en un entorno aislado, sin credenciales reales, y los
  secretos se comprueban fuera de él, antes de que lleguen al repositorio.
- **Todo entra por PR** y lo revisa una persona. Nada de cambios directos desde el terminal de alguien.

### Días 31-60: de lo que funcionó a lo que es de todos

- **Instrucciones compartidas.** Las indicaciones que funcionaron en el piloto pasan al repositorio, para que no
  dependan de quién las escribió.
- **Comprobaciones que fallan cerradas.** Secretos, formato y pruebas corren igual para personas y agentes. Si una
  comprobación no puede ejecutarse, la acción se bloquea.
- **Barreras probadas.** Se intenta colar un secreto falso o un cambio sin revisar en un repositorio de prueba. Una
  barrera que nunca ha bloqueado nada todavía no se sabe si funciona.
- **Conexiones a otros sistemas con permiso por herramienta.** Primero solo lectura; la escritura, con confirmación.

### Días 61-90: ampliar y decidir con datos

- **Más equipos, las mismas barreras.** Nada de reglas especiales para el equipo que tiene prisa. Cada repositorio nuevo
  mide antes su propia línea de partida.
- **Las métricas, en conjunto y nunca persona a persona:**
  - tiempo hasta fusionar y fallos en producción, frente a la línea de partida;
  - PR revertidos en los 30 días siguientes; los más recientes se cuentan cuando cumplan el plazo;
  - tiempo de revisión por PR, junto a su tamaño;
  - coste por PR: licencias, consumo y horas de revisión.
- **Una decisión explícita al día 90:** seguir, ajustar o parar. Las tres son válidas si salen de los datos.

No uso «PR aceptados sin pedir cambios» como objetivo: la forma más fácil de mejorarlo es dejar de leer.

## Cuándo pararía antes del día 90

- **Un secreto real** llega al repositorio o sale del entorno del agente.
- **Un cambio sin revisar** llega a `main`.
- **Un agente actúa en producción** o alcanza datos a los que no debía llegar.

Parar no es abandonar: se corrige la barrera que falló, se prueba y se retoma la fase.

## Lo que no haría

1. **Licencias para todos el primer día.** Multiplica los usos sin multiplicar el aprendizaje.
2. **Medir a las personas por cuánto usan el agente.** Se mide el trabajo que entra, no quién lo escribió.
3. **Dar credenciales de producción a un agente** para ir más rápido.
4. **Quitar la revisión porque «el agente lo hace bien».** Que un agente diga que ha terminado no es una comprobación;
   lo cuento con datos en [Quién para a un agente](/blog/quien-para-a-un-agente/).

El fondo es el mismo que en [Las mismas barreras para personas y agentes](/blog/mismas-barreras-personas-y-agentes/):
un agente entra en el equipo como entraría una persona nueva, con reglas, permisos acotados y alguien que revisa.
