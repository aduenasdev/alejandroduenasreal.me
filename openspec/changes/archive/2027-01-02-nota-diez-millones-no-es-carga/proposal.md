## Por qué

«Tiene que aguantar 10 millones de usuarios» llega a menudo como requisito y no dice casi nada de la carga. Con esa cifra
se añaden cachés, colas y réplicas antes de saber qué fallo arreglan.

## Qué cambia

Nueva nota en español `src/content/blog/2027-01-05-diez-millones-no-es-carga.md` (`tipo: guia`, fecha `2027-01-05`):

- **Tesis:** el número de usuarios no es una métrica de carga; cada pieza de arquitectura se justifica por un fallo
  medido.
- **Estructura:** tres sistemas inventados con sus supuestos; dos casos reales; qué preguntar antes de dibujar; por qué
  todo va bien hasta que deja de ir; tabla de piezas por fallo; la dependencia que tarda 30 segundos; qué pedir en la
  revisión; límites.
- **Cifras:** los tres sistemas son ejemplos y la nota lo dice. Las externas llevan su fuente enlazada: Stack Overflow
  (2016), el libro de SRE de Google, PostgreSQL, Amazon y Tomcat. Los 45 millones de pasajeros al año ya están en la
  portada de la web.
- **Portada** hecha con código: `scripts/portadas/diez-millones.py`.

## Qué queda fuera

- Umbrales universales de usuarios o de peticiones para cada pieza.
- Mediciones de sistemas propios, y nombres de clientes o de proyectos privados.
- Cambios en la plantilla o en otras notas.
