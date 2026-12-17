# .claude/hooks/mcp_guarda.py: registra cada llamada MCP, deja pasar las de la lista y pregunta por las demás.
# Si algo falla dentro del script, de la entrada a la respuesta, para la llamada.
import datetime, json, os, pathlib, sys

PERMITIDAS = {  # herramienta a herramienta, con su servidor: el hook no las para; los permisos siguen mandando
    "mcp__incidencias__get_ticket",
    "mcp__incidencias__search_tickets",
    "mcp__incidencias__create_comment",
}

try:
    entrada = json.load(sys.stdin)
    herramienta = entrada["tool_name"]  # mcp__<servidor>__<herramienta>
    prefijo, servidor, nombre = herramienta.split("__", 2)
    if prefijo != "mcp" or not servidor or not nombre:
        raise ValueError(f"nombre de herramienta inesperado: {herramienta!r}")

    carpeta = pathlib.Path(entrada.get("cwd", ".")) / ".claude" / "registro-mcp"
    carpeta.mkdir(parents=True, exist_ok=True)
    with (carpeta / f"{datetime.date.today()}.jsonl").open("a", encoding="utf-8") as f:
        linea = {"hora": datetime.datetime.now().isoformat(timespec="seconds"),
                 "sesion": entrada.get("session_id"), "servidor": servidor, "herramienta": nombre}
        f.write(json.dumps(linea, ensure_ascii=False) + "\n")

    if herramienta not in PERMITIDAS:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": f"{herramienta} no está en la lista: la decide una persona.",
        }}), flush=True)  # en ASCII: se lee igual con cualquier codificación de la consola
except Exception as error:  # falla en cerrado: un error dentro del script para la llamada
    try:
        print(f"El hook no pudo evaluar la llamada ({type(error).__name__}): la paro.", file=sys.stderr, flush=True)
    finally:
        os._exit(2)  # sale con 2 aunque falle el aviso: sin el cierre normal, que podría cambiar el código
