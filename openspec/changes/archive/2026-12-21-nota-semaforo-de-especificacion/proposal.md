## Por qué

Con agentes, la pregunta de un equipo ya no es si escribir una especificación antes de programar, sino cuánta. Esta web
se hace con agentes y OpenSpec, así que sus propios PR sirven para medirlo: qué cambios necesitaban especificación,
cuáles la llevaron de más y dónde una regla automática se equivoca.

## Qué cambia

Nueva nota en español `src/content/blog/2026-12-21-semaforo-de-especificacion.md` (`tipo: analisis`, serie «Agentes en
producción», fecha `2026-12-21`, `borrador: true` hasta que lleve su portada):

- **Tesis:** un semáforo de cuatro niveles (de la descripción normal del PR al diseño aprobado antes de programar),
  decidido por los ficheros que toca cada cambio, pasado por los 50 PR fusionados de un mes de esta web.
- **Estructura:** el semáforo; qué medí; lo que salió (niveles, cambio propio de OpenSpec y tabla cruzada); dónde
  falló la regla; lo que cambiaría; lo que hace el tech lead aquí; límites de estos datos.
- **Cifras propias**, reproducibles con `scripts/medir-semaforo.py` (autónomo, lee los PR con `gh`) y guardadas en
  `docs/blog/datos/semaforo-web-2026-12.json`. Fuentes externas: Birgitta Böckeler en martinfowler.com, el Technology
  Radar de Thoughtworks y el repositorio de OpenSpec.

## Qué queda fuera

- La portada y su `portadaAlt`: las hace el autor con IA de imágenes y las añade en esta misma rama antes de quitar
  `borrador`.
- Nombres de clientes, de proyectos privados o de su código.
- Cambios en la configuración de la web, en la plantilla o en otras notas.
