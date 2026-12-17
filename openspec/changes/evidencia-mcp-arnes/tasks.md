## 1. Código y pruebas

- [x] 1.1 `scripts/mcp-arnes/mcp_guarda.py` (versión 2: lista, pregunta por lo demás; nombres mal formados y cualquier fallo dentro del script, de la entrada a la respuesta, paran la llamada) y `mcp_guarda_v1.py` (la primera versión publicada) (se comprueba con `python scripts/mcp-arnes/probar_hooks.py`: 16 de 16 y sale con 0)
- [x] 1.2 El código de la nota es el de `mcp_guarda.py` (se comprueba cambiando el bloque de la nota sin el fichero: `probar_hooks.py` sale con 1)
- [x] 1.3 Paso «Pruebas del código de las notas» en el trabajo `comprobar` de `.github/workflows/ci-cd.yml` (se comprueba en la CI del PR)

## 2. Experimento

- [x] 2.1 `servidor_falso.py` sin red ni dependencias y `experimento.py` con `--tools ""`, `--setting-sources project`, `--strict-mcp-config` y `--no-session-persistence` (se comprueba en `stream.jsonl`: los cuatro servidores `connected` y solo herramientas `mcp__`)
- [x] 2.2 89 sesiones con Claude Code 2.1.351 y `claude-opus-5-5`, en `docs/blog/datos/mcp-arnes-2026-12.jsonl`, cada una marcada como válida o no y sin rutas ni usuario de la máquina (se comprueba con `grep -c -i -E 'aduen|users[\\/]|WindowsApps'`: 0)

## 3. Nota

- [x] 3.1 «Lo he probado» con las dos tablas, lo comprobado y sus límites; cada cifra sale de los datos (se comprueba con `python scripts/mcp-arnes/experimento.py --resumir docs/blog/datos/mcp-arnes-2026-12.jsonl`)
- [x] 3.2 El hook de la nota es la versión 2 y se explica por qué cambió; fuera «Esta nota no mide nada»
- [x] 3.3 `actualizada: 2026-12-18`, el día en que se publica este cambio (se comprueba en el `dateModified` del JSON-LD de la nota)

## 4. Comprobaciones

- [x] 4.1 `npx astro check` sin errores ni avisos y `npm run build` sin avisos
- [x] 4.2 `npx -y @fission-ai/openspec@2.1.1 validate --all --strict --no-interactive` en verde
- [x] 4.3 Vista previa: la nota en 390, 768 y 1440 px, en noche y en día, sin desbordamiento horizontal (las tablas nuevas)
