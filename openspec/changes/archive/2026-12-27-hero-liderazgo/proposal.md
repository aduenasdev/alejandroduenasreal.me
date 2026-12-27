## Por qué

En un móvil de 360×740 o 390×844, el botón de contacto de la portada quedaba por debajo de la primera pantalla. El
párrafo repetía el titular, y no se leía ni desde dónde trabajo ni a qué tipo de puesto estoy abierto. Además, las specs
`portada` e `identidad` pedían dos titulares distintos, y una exigía en la trayectoria un texto que ya no está.

## Qué cambia

- **Titular:** «Llevo agentes de IA a producción con la calidad, el coste y los datos bajo control.»
- **Entrada:** dos frases, con la experiencia («12 años», full-stack) y el liderazgo en pasado (6 equipos, más de 15
  personas, 45 M de pasajeros al año).
- **Encima del titular:** nombre, «Valencia · remoto o híbrido» y «Abierto a liderazgo técnico e IA aplicada».
- **Botones:** «Escríbeme» (a `/#hablemos`, donde se puede escribir o copiar el correo) y «Ver mi trabajo».
- **Márgenes** de la portada más ajustados en móvil.
- La ubicación y el estado nuevos llegan también a la tarjeta de la foto, la pregunta «¿Dónde y cómo puede trabajar?»,
  la descripción para buscadores, el JSON-LD (`addressLocality`) y `public/og.png`.
- `AGENTS.md` y `openspec/config.yaml`: la ubicación pasa a ser «Valencia · remoto o híbrido».

## Decisiones

- El puesto actual sigue siendo el del CV en la trayectoria y en el JSON-LD. «Sénior» describe la experiencia.
- El retrato ilustrado se queda.
- Sin plazos de respuesta.

## Qué queda fuera

- El menú en móvil, las tablas de las notas y el índice del blog.
- Descargar un CV desde la web.
