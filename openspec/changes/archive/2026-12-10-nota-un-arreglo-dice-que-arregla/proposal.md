## Por qué

Publicar una nota con datos propios sobre cómo medir la calidad del trabajo de un equipo de agentes: cuántos PR
fusionados hubo que arreglar después. Es lo que preguntan los responsables técnicos que meten agentes en sus equipos, y
completa la serie «Agentes en producción» con una medida desde GitHub, no desde las sesiones.

## Qué cambia

Nueva nota en español `src/content/blog/2026-12-14-un-arreglo-dice-que-arregla.md`
(`tipo: analisis`, fecha `2026-12-14`, `borrador: false`), con su script, sus datos y su portada (`scripts/portadas/arreglos.py` → `src/assets/blog/un-arreglo-dice-que-arregla.webp`):

- **Tesis:** la cuenta que sale sola de GitHub (un arreglo que toca los mismos ficheros) mide lo caliente que está un
  fichero, no la calidad; la cuenta que vale exige que el arreglo nombre al PR que arregla, y hay que leerla.
- **Estructura:**
  1. Apertura y el flujo de trabajo, en corto.
  2. *Qué medí* (periodo, repositorios sin nombrar, las dos cuentas, script y datos).
  3. *Lo que salió* (tabla) y tres hallazgos: la cuenta fácil se infla, la buena solo funciona donde el flujo deja
     rastro, y quién encontró los fallos (enlaza «Las mismas barreras para personas y agentes»).
  4. *Lo que cambio con esto* y *Límites de estos datos*.
  5. Cierre hacia `/#hablemos`.
- **Cifras:** las calcula `scripts/medir-arreglos.py` sobre los PR de agentes fusionados del 1-oct al 2-dic de 2026 en
  cinco repositorios; los recuentos y la lectura a mano están en `docs/blog/datos/arreglos-2026-12.json`.
- **Fuentes:** el script y los datos de este repositorio.

## Qué queda fuera

- Nombres de repositorios, títulos de PR, rutas o contenido: solo recuentos.
- Nombres de clientes, de proyectos privados o de su código.
- Los PR de otras personas: no se cuentan.
