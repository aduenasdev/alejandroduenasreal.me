## Por qué

Cuatro notas publicadas del blog seguían sin ilustración de portada («Hola, soy Alejandro», «La ficha técnica de un
ingeniero», «Las mismas barreras para personas y agentes» y «Cómo metería agentes de código en un equipo en 90 días»):
sus tarjetas en `/blog/` mostraban la trama genérica del tipo y al compartirlas salía `og.png` en lugar de una imagen
propia.

## Qué cambia

Cuatro ilustraciones isométricas en risografía de dos tintas (`#3fcf8e` y `#edefee`) sobre papel noche (`#1b1d1c`), con
trama de puntos y grano, sin texto y sin metadatos, generadas con Gemini (Nano Banana):

- **`src/assets/blog/hola-soy-alejandro.webp`** (1344×756, 91 KB): un camino de puntos verdes sale de una estación con
  un autobús y un tren, sube por tres plataformas escalonadas y llega a un escritorio con lámpara, cuaderno abierto y
  una pila de hojas en blanco.
- **`src/assets/blog/ficha-tecnica-de-un-ingeniero.webp`** (1344×756, 100 KB): sobre una mesa, una hoja técnica hecha
  solo de bloques, barras y una curva junto a un componente electrónico de tres patas, con hilos de puntos que unen sus
  bloques con un servidor, una lupa y un archivador.
- **`src/assets/blog/mismas-barreras-personas-y-agentes.webp`** (1344×756, 126 KB): una persona y un robot avanzan por
  dos carriles paralelos y pasan por los mismos controles (libro abierto ante un pórtico, torniquete, caja fuerte, mesa
  con lupa y arco verde) antes de juntarse en un solo carril.
- **`src/assets/blog/agentes-de-codigo-en-90-dias.webp`** (1344×756, 125 KB): un pedestal con regla y gráfico de barras
  precede a tres terrazas escalonadas con banderín verde, donde equipos de personas y robots crecen dentro de un recinto
  vallado.
- **Las cuatro notas** añaden `portada` y `portadaAlt` en su frontmatter, sin cambiar el cuerpo ni `actualizada`.

## Decisiones

- **Las portadas se quedan en 1344×756, sin ampliar a 1600×900**, igual que `quien-para-a-un-agente.webp` (#55).
  Ampliarlas no añade detalle, y 1344 px de ancho cubren las tarjetas (400 y 800 px), la cabecera de la nota (760 px) y
  la imagen para compartir (1200×630).
- **Revisión a tamaño real, en cuatro recortes ampliados ×2 y en el recorte 1200×630 de `og:image`**: cero caracteres o
  pseudoletras, más del 73 % de papel noche en las cuatro, esquina superior izquierda despejada y ningún elemento
  cortado en los bordes.

## Qué queda fuera

- **Retocar las cuatro portadas que ya existían** en `src/assets/blog/`.
- **Cambiar el texto, las fechas o `actualizada`** de las notas.

## Dependencia

Que las portadas sin texto puedan hacerse con IA de imágenes lo recoge `docs/blog/PLANTILLA.md` desde el #43. Este PR
va apilado sobre el #56 y se fusiona después del #43 y del #56.
