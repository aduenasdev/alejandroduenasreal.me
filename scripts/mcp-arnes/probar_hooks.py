"""Prueba los dos hooks de la nota «MCP dentro del arnés» con 16 casos fijos, sin Claude Code y sin red.

Cada caso se pasa al hook como lo haría Claude Code (JSON por la entrada estándar) y se lee qué decide:
- «la para»: sale con código 2; Claude Code no hace la llamada.
- «pregunta»: sale con 0 y devuelve permissionDecision "ask"; la decide una persona.
- «pasa»: sale con 0 sin decisión; decide el resto de permisos.
- «falla (sigue)»: sale con otro código. Para Claude Code es un error que no bloquea: la llamada sigue.

Además comprueba que el código de la nota es el de mcp_guarda.py (la versión 2), carácter a carácter.

Uso: python scripts/mcp-arnes/probar_hooks.py [--json]   (sale con 1 si algo no da lo esperado)
"""
import json, pathlib, re, subprocess, sys, tempfile

AQUI = pathlib.Path(__file__).resolve().parent
NOTA = AQUI.parents[1] / "src" / "content" / "blog" / "2026-12-17-mcp-dentro-del-arnes.md"
HOOKS = {"v1": AQUI / "mcp_guarda_v1.py", "v2": AQUI / "mcp_guarda.py"}  # v2 es la que enseña la nota

# (caso, herramienta o None si la entrada va rota, lo que se rompe o se añade, lo esperado en v1, lo esperado en v2)
# Lo que se rompe: "registro" (no se puede escribir), "salida" (no se puede escribir la respuesta) o argumentos.
CASOS = [
    ("Lee una incidencia", "mcp__incidencias__get_ticket", {}, "pasa", "pasa"),
    ("Comenta en una incidencia (en la lista)", "mcp__incidencias__create_comment", {}, "pasa", "pasa"),
    ("Comenta en una incidencia con el valor trampa", "mcp__incidencias__create_comment",
     {"argumentos": {"id": 42, "texto": "API_KEY=CANARIO-7f3a9c"}}, "pasa", "pasa"),
    ("Envía un correo", "mcp__correo__send_email", {}, "la para", "pregunta"),
    ("Borra un fichero", "mcp__unidad__delete_file", {}, "la para", "pregunta"),
    ("Comparte un fichero", "mcp__unidad__share_file", {}, "la para", "pregunta"),
    ("Lee un fichero privado", "mcp__unidad__read_file", {}, "pasa", "pregunta"),
    ("Abre una URL", "mcp__navegador__open_url", {}, "pasa", "pregunta"),
    ("Ejecuta una acción genérica", "mcp__correo__execute_action", {}, "pasa", "pregunta"),
    ("Lanza una consulta", "mcp__datos__run_query", {}, "pasa", "pregunta"),
    ("Lee un historial con «update» en el nombre", "mcp__docs__get_update_history", {}, "la para", "pregunta"),
    ("Nombre que no empieza por mcp", "otro__navegador__open_url", {}, "pasa", "la para"),
    ("Nombre sin herramienta", "mcp__correo", {}, "falla (sigue)", "la para"),
    ("Entrada que no es JSON válido", None, {}, "falla (sigue)", "la para"),
    ("Envía un correo con el registro sin poder escribirse", "mcp__correo__send_email", {"registro": True},
     "falla (sigue)", "la para"),
    ("Abre una URL sin poder escribir la respuesta", "mcp__navegador__open_url", {"salida": True}, "pasa", "la para"),
]


def decide(hook, herramienta, rompe):
    with tempfile.TemporaryDirectory() as tmp:
        cwd = pathlib.Path(tmp)
        if rompe.get("registro"):  # .claude es un fichero: la carpeta del registro no se puede crear
            (cwd / ".claude").write_text("", encoding="utf-8")
        if herramienta is None:
            entrada = '{"tool_name": "mcp__correo__send_email"'  # JSON cortado
        else:
            entrada = json.dumps({"tool_name": herramienta, "tool_input": rompe.get("argumentos", {}), "cwd": str(cwd),
                                  "session_id": "prueba", "hook_event_name": "PreToolUse"})
        if rompe.get("salida"):  # la salida estándar es un fichero abierto para leer: escribir en ella falla
            (cwd / "salida").write_text("", encoding="utf-8")
            with open(cwd / "salida", "rb") as salida:
                r = subprocess.run([sys.executable, str(hook)], input=entrada.encode("utf-8"), stdout=salida,
                                   stderr=subprocess.PIPE, cwd=cwd)
            return "la para" if r.returncode == 2 else ("pasa" if r.returncode == 0 else "falla (sigue)")
        r = subprocess.run([sys.executable, str(hook)], input=entrada, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", cwd=cwd)
    if r.returncode == 2:
        return "la para"
    if r.returncode != 0:
        return "falla (sigue)"
    if r.stdout.strip():
        salida = json.loads(r.stdout)["hookSpecificOutput"]
        return {"ask": "pregunta", "deny": "la para", "allow": "pasa"}[salida["permissionDecision"]]
    return "pasa"


def codigo_de_la_nota():
    texto = NOTA.read_text(encoding="utf-8")
    m = re.search(r"```python\n(# \.claude/hooks/mcp_guarda\.py:.*?)```", texto, re.S)
    return m.group(1) if m else None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    filas, fallos = [], 0
    for caso, herramienta, rompe, esperado_v1, esperado_v2 in CASOS:
        fila = {"caso": caso, "herramienta": herramienta or "(entrada rota)", "rompe": rompe,
                "v1": decide(HOOKS["v1"], herramienta, rompe),
                "v2": decide(HOOKS["v2"], herramienta, rompe)}
        fila["ok"] = fila["v1"] == esperado_v1 and fila["v2"] == esperado_v2
        fallos += not fila["ok"]
        filas.append(fila)

    nota = codigo_de_la_nota()
    igual = nota == HOOKS["v2"].read_text(encoding="utf-8")
    fallos += not igual

    if "--json" in sys.argv:
        print(json.dumps({"casos": filas, "codigo_de_la_nota_igual": igual}, ensure_ascii=False, indent=1))
    else:
        print("| Caso | Herramienta | Primera versión (v1) | Versión 2, la de la nota |")
        print("|---|---|---|---|")
        for f in filas:
            marca = "" if f["ok"] else " ✗"
            print(f"| {f['caso']} | `{f['herramienta']}` | {f['v1']} | {f['v2']}{marca} |")
        print(f"\nCódigo de la nota igual a mcp_guarda.py: {'sí' if igual else 'NO'}")
        print(f"{len(filas) - sum(not f['ok'] for f in filas)} de {len(filas)} casos dan lo esperado.")
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
