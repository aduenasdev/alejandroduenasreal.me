## Por qué

El texto de «Medido» decía que la mediana de horas hasta fusionar bajaría sola cuando salieran de la ventana de 90 días
los PR antiguos fusionados en minutos. Los PR recientes también se fusionan en minutos, así que quien contraste las
cifras con GitHub vería que el texto no encaja. La nota «Las mismas barreras…» decía lo mismo.

## Qué cambia

- `src/pages/como-se-hace.astro`: el párrafo bajo las cifras explica por qué la mediana es baja (cambios pequeños,
  revisados en la vista previa y el diff en cuanto se abren) y que lo que impide fusionar algo roto es la CI.
- `src/content/blog/2026-11-24-mismas-barreras-personas-y-agentes.md`: fuera la frase de que la mediana tardará en
  notarlo.

## Qué queda fuera

- Las cifras y `scripts/metricas.py`: no cambian.
- La regla de fusionar fuera de la sesión del agente: sigue igual.
