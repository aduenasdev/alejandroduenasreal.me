## Por qué

- **Retrato.** El de la portada era una imagen fotorrealista con una oficina de fondo, mientras su texto alternativo
  dice «Retrato ilustrado».
- **Portada de «Quién para a un agente».** Es la única nota de análisis sin portada: su tarjeta y su imagen para
  compartir salían con la trama genérica.

Alejandro generó las dos con Nano Banana y las dio por buenas el 17-12-2026.

## Qué cambia

- **`src/assets/retrato.webp`**: retrato ilustrado en risografía de dos tintas, sobre papel menta claro (`#ecf7ef`,
  casi el fondo de la ventana redonda). 1024×1024, 134 KB, sin metadatos. Recortado en la ventana redonda a 320 px
  cabe entero. El texto alternativo («Retrato ilustrado de…») ya era el correcto.
- **`src/assets/blog/quien-para-a-un-agente.webp`**: ilustración isométrica de dos tintas sobre papel noche, con trama
  y grano, como las demás portadas.
  - Cuenta la nota sin texto: un brazo robótico sella casi todas las cajas; unas pocas se desvían antes a una persona
    (las preguntas) y una se detiene en una barrera (las reglas).
  - 1344×756, 152 KB, sin metadatos.
- **La nota** lleva `portada` y `portadaAlt`.

## Decisiones

- **La portada no se amplía a 1600×900.** Ampliarla no añade detalle. 1344 px de ancho bastan para la tarjeta, la
  nota (760 px) y la imagen para compartir (1200×630). La variante de 1520 px de la nota no se genera, porque Astro no
  amplía.
- **Imágenes revisadas a mano**, a tamaño real y ampliadas: sin letras escondidas y con las tintas de la web (papel
  `#202221` y gris `#efefed` en la portada).

## Qué queda fuera

- **Retratos distintos de noche y de día.** Uno solo sirve para los dos temas.
- **Portadas de las otras notas sin imagen** («Hola», «La ficha técnica», «Las mismas barreras» y «90 días»).

## Dependencia

Que las portadas puedan hacerse con IA lo dice `docs/blog/PLANTILLA.md` desde el #43. Este PR se fusiona después del
#43.
