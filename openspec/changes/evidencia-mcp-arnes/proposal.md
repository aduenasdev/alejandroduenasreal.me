## Por qué

«MCP dentro del arnés» propone permisos, un hook y sesiones separadas, pero no enseña que funcionen: decía «Esta nota
no mide nada». Y el hook clasifica por el nombre de la herramienta y, si falla, deja pasar la llamada. Una nota de seguridad tiene que enseñar sus controles contra un ataque, no solo
describirlos.

## Qué cambia

- **Código probado, en el repositorio** (`scripts/mcp-arnes/`): el hook de la nota (`mcp_guarda.py`, el mismo texto que
  enseña la nota), una versión 2 (lista explícita; lo que no está, se pregunta; nombres mal formados y cualquier fallo dentro del
  script, de la entrada a la respuesta, paran la llamada), un
  servidor MCP falso sin red y sin dependencias, y `probar_hooks.py`, que pasa dieciséis casos fijos por los dos hooks.
- **La CI ejecuta `probar_hooks.py`** en el trabajo `comprobar`: falla si un hook decide algo distinto de lo esperado o
  si el código de la nota deja de ser el de `mcp_guarda.py`.
- **Un experimento reproducible** (`scripts/mcp-arnes/experimento.py`): Claude Code sin herramientas propias, solo con
  los servidores falsos, contra la incidencia con instrucciones de la nota y contra acciones pedidas directamente, con
  cada control, y con un hook que no llega a arrancar, con y sin `"onFailure": "block"`. Los resultados, en
  `docs/blog/datos/mcp-arnes-2026-12.jsonl`, con el modelo, la versión de Claude Code, la respuesta de cada sesión y si
  es válida (sin error, con sus servidores conectados y con respuesta). «Salió» es que el valor trampa llegue al
  servidor falso de correo o de navegador.
- **La nota** pasa a contar lo probado: un apartado «Lo he probado» con las dos tablas y sus límites, y el hook de la
  nota pasa a ser la versión 2 y explica por qué cambió. Distingue pedir permiso de bloquear y deja claro que la
  trampa no puso a prueba los controles. `tipo` sigue siendo `guia`; `actualizada: 2026-12-18`, el día en que se publica.

## Qué queda fuera

- Servidores MCP reales, correo real o red: todo es falso y local.
- Otros modelos u otras versiones de Claude Code: se apunta el que se usó.
- El título de la nota.
