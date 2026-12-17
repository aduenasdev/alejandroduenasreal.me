# .claude/hooks/mcp_guarda.py: registra cada llamada MCP y para las que escriben, salvo las de la lista.
import datetime, json, pathlib, re, sys

entrada = json.load(sys.stdin)
herramienta = entrada["tool_name"]  # mcp__<servidor>__<herramienta>
_, servidor, nombre = herramienta.split("__", 2)

carpeta = pathlib.Path(entrada.get("cwd", ".")) / ".claude" / "registro-mcp"
carpeta.mkdir(parents=True, exist_ok=True)
with (carpeta / f"{datetime.date.today()}.jsonl").open("a", encoding="utf-8") as f:
    linea = {"hora": datetime.datetime.now().isoformat(timespec="seconds"),
             "sesion": entrada.get("session_id"), "servidor": servidor, "herramienta": nombre}
    f.write(json.dumps(linea, ensure_ascii=False) + "\n")

ESCRIBE = re.compile(r"send|delete|share|publish|upload|create|update|write", re.I)
PERMITIDAS = {"mcp__incidencias__create_comment"}  # las que escriben y sí dejo pasar

if ESCRIBE.search(nombre) and herramienta not in PERMITIDAS:
    print(f"{herramienta} escribe fuera del repositorio: no la hago sin una persona.", file=sys.stderr)
    sys.exit(2)
