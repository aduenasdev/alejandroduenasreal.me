## Por qué

La auditoría del 16-12-2026, comprobada contra los datos de `docs/blog/datos/`, encontró imprecisiones en notas
publicadas y notas que no enlazan a ninguna otra. Las cifras eran correctas; lo que fallaba era cómo se contaban.

## Qué cambia

Solo texto de las notas publicadas:

- **«Un arreglo tiene que decir qué arregla»:** la descripción dice que el 75 % y el 17 % salen del repositorio con
  número en cada PR (92). En los límites, que la muestra de 30 parejas no guardó semilla ni la lista y no se puede
  repetir exacta. No se dice de qué grupo salieron, porque ni la nota ni los datos lo guardan.
- **«Lo que vuelve de un subagente»:** la columna dice «mediana de las proporciones»; «20 veces menos» pasa a «un informe
  al menos 20 veces más pequeño que su contexto máximo»; y se explica que 1.880 frente a 118.500 (unos 63 a 1) son dos
  medianas por separado, mientras que el 68 a 1 es la mediana de las proporciones.
- **«La calidad no la pone el bucle»:** «la otra mitad» pasa a «la otra cara», y en «Qué medí» se dice que solo 159 de
  las 1.501 tareas (10,6 %) cambiaron código. Un límite nuevo: solo cuentan las sesiones principales (lo dice
  `scripts/medir-comprobaciones.py`).
- **«Cómo metería agentes de código en un equipo en 90 días»:** «umbrales» pasa a «criterios para pasar de fase», porque
  la nota no da números.
- **«Hola, soy Alejandro»:** la lista de próximas notas se presenta sin fecha, enlaza la de 90 días (ya publicada) y
  marca las otras cuatro como pendientes. FTChart, enlazado.
- **«Las mismas barreras para personas y agentes»:** fuera «Lo cuento con detalle en otra nota» (esa nota no existe), y la
  cifra de SmartBear dice lo que dice su página: por encima de 500 líneas por hora, la revisión encuentra muchos menos
  fallos por línea. La página no da año.
- **Enlaces internos:** cada nota recibe al menos un enlace desde el cuerpo de otra.

## Qué queda fuera

- Cambiar cifras o volver a medir.
- Fechas de actualización y llamada final (van en `plantilla-de-nota`).
- Enlazar la guía MCP desde «Hola» (cuando esté publicada).
