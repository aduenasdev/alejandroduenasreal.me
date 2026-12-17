## Por qué

La auditoría del 16-12-2026 vio que la imagen para compartir (`public/og.png`) se lee mal donde más se ve, en la
miniatura de LinkedIn o de un mensaje: las cintas giradas se cortan por los bordes («WS Bedrock», «Coste por p…»), la
cinta verde tapa «LLMOps» en la blanca, el texto pequeño («Remoto o híbrido») no se lee a unos 500 px de ancho y pesa
209 KB, con una caché de 4 horas.

## Qué cambia

- `scripts/og.html`: composición nueva, hecha con código. Lleva el nombre completo; la píldora «Abierto a
  conversaciones · LLMOps y plataforma»; el titular de la portada, igual que el H1, en cuatro líneas de 50 px; el
  monograma más grande; cuatro etiquetas en línea («Agentes en producción», «LLMOps», «Evaluación», «MCP») y el dominio.
  No hay nada girado ni cortado por los bordes, y ningún texto baja de 21 px.
- `scripts/og-comprimir.mjs`: pasa la captura de Chrome a PNG de paleta con sharp. `public/og.png` pasa de 209 KB a
  61 KB.
- `public/_headers`: `og.png` con caché de un año (`immutable`). Se puede porque su URL lleva `?v=` con el hash del
  contenido.

## Qué queda fuera

- Poner el retrato en la imagen: espera a la foto real que va a mandar Alejandro. Hasta entonces, el monograma.
- Imágenes para compartir de cada nota (las de las notas con portada ya están en `plantilla-de-nota`).
- Refrescar la miniatura en LinkedIn: tras desplegar, se pasa la web por el Post Inspector (procedimiento en `ops`).
