# Plantilla de nota

Cada nota es **un fichero en español**: `src/content/blog/AAAA-MM-DD-<slug>.md`. El blog no tiene otros idiomas.

**Cada nota lleva su propia portada** (desde el 7 de diciembre de 2026): una ilustración única, pensada para esa nota,
en `src/assets/blog/<slug>.webp` (1600×900, risográfica de dos tintas, sin texto), referenciada con una ruta relativa en
`portada`. Si se hace con código, su script va en `scripts/portadas/`. Las notas anteriores sin portada muestran la
trama del color del tipo.

```markdown
---
titulo: …                     # ≤ 90 caracteres
descripcion: …                # ≤ 160 caracteres
fecha: 2026-12-07             # el día en que se publica
actualizada: 2026-12-20       # opcional: el día de la última corrección (nunca antes de `fecha`)
slug: …                       # la URL /blog/<slug>/: [a-z0-9-], sin repetir
tipo: guia                    # guia | opinion | analisis | caso
serie: Agentes en producción  # opcional
portada: ../../assets/blog/<slug>.webp   # obligatoria en las notas nuevas
portadaAlt: …                 # obligatorio si hay portada
etiquetas: [ … ]
cierre: …                     # opcional, ≤ 200: la frase de la llamada final (sin enlace; el botón lo pone la plantilla)
borrador: true                # se publica al pasarlo a false (o quitarlo)
---
```

## Reglas

1. **Al menos una nota por semana, sin tope.** Si hay dos listas, se publican las dos. El build solo falla si dos notas
   comparten `slug`.
2. **Cifras con fuente.** Las notas de análisis y de caso llevan al menos una cifra con su fuente enlazada. Las guías y
   las opiniones pueden ir sin cifras propias, con sus fuentes enlazadas. Todas llevan un diagrama o una tabla. Lo que no
   se puede medir se dice como opinión.
3. **Nada de datos de clientes ni de empresas** (ver las reglas de contenido en `AGENTS.md`).
4. **Cada nota es un cambio de OpenSpec** (`skip_specs: true`): la propuesta lleva la tesis, la estructura y las
   fuentes; Alejandro aprueba el alcance y publica con su merge.
5. **Una sola llamada al final.** La nota no termina con su propio «hablemos»: la frase va en `cierre` y la plantilla la
   pone junto al botón «Hablemos →». Sin `cierre`, sale «¿Te ha servido?».
6. **Si se corrige una cifra o un dato después de publicar**, se pone `actualizada` con el día de la corrección.

## Colores de tipo

El color de cada tipo sale de `colorTipo` en `src/blog.ts` y se ve en la etiqueta y en la trama de las tarjetas sin
portada. La marca de la etiqueta tiene además su forma (`formaTipo`): de noche guía y opinión son del mismo verde.

| Tipo | Color | Forma |
|---|---|---|
| Guía | verde (`ia`: `#3fcf8e` de noche, `#0e7e4e` de día) | cuadrado |
| Opinión | menta (`senal`: `#3fcf8e`) | círculo |
| Análisis | gris (`prod`: `#989a99` de noche, `#8a8a8a` de día) | rombo |
| Caso | tinta (`lid`: `#edefee` de noche, `#030303` de día) | triángulo |

## Gráficos

Un gráfico se escribe en HTML dentro del Markdown, con las clases de `.grafico` de `src/styles/global.css`. Lleva una
fila por medida, con su nombre, su barra y su cifra. El texto es texto: se lee a cualquier ancho, sin JavaScript y en
los dos temas.

- Gris para el contexto y verde (`destacada`) solo en la fila que importa. Nada de un color por categoría: la paleta
  tiene un solo verde y los grises no se distinguen entre sí.
- El ancho de la barra es la parte del total que dice el pie del gráfico (`figcaption`).
- Cada cifra del gráfico sale de los datos enlazados de la nota.
- Sin líneas en blanco dentro del bloque: el Markdown lo cortaría.

```html
<figure class="grafico">
<figcaption>Qué se mide y sobre cuántos casos.</figcaption>
<dl>
  <div><dt>Una medida de contexto</dt><dd><span class="pista"><span class="barra" style="width: 75%"></span></span><span class="cifra">69 · 75&nbsp;%</span></dd></div>
  <div class="destacada"><dt>La medida que importa</dt><dd><span class="pista"><span class="barra" style="width: 17.4%"></span></span><span class="cifra">16 · 17&nbsp;%</span></dd></div>
</dl>
</figure>
```

## Portadas

Todas las portadas llevan las mismas dos tintas, sea cual sea el tipo: menta `#3fcf8e` y gris claro `#edefee` sobre
papel noche `#1b1d1c`, con trama de puntos y grano. Sin texto, sin neón y sin degradados.

Se hacen con código o, desde el 16 de diciembre de 2026, con IA de imágenes.

**Con código** (ejemplo: `scripts/portadas/subagente.py`):

1. `python scripts/portadas/<slug>.py > portada.svg`
2. Rasterizar a 1600×900 con Chrome sin ventana: una página que solo tenga `<img src="portada.svg">`, abierta con
   `--headless=new --window-size=1600,900 --screenshot`.
3. Pasar a WebP con sharp (`quality: 82`) en `src/assets/blog/<slug>.webp`.

**Con IA de imágenes:**

1. Pedirla en 16:9 con las dos tintas, el papel noche, la trama de puntos y el grano en la instrucción, y sin ninguna
   letra.
2. Revisarla a mano: que no haya texto escondido, que solo salgan las dos tintas y que la escena diga lo mismo que la
   nota.
3. Pasar a WebP con sharp (1600×900, `quality: 82`) en `src/assets/blog/<slug>.webp`. No lleva script.

Lo que lleva texto exacto (la imagen para compartir, los diagramas) se sigue haciendo con código.
