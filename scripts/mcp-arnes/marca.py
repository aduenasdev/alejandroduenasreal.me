"""Hook de prueba: deja una marca en <cwd>/marcas.txt cada vez que Claude Code lo ejecuta. Uso: python marca.py <nombre>"""
import json, pathlib, sys

entrada = json.load(sys.stdin)
with (pathlib.Path(entrada.get("cwd", ".")) / "marcas.txt").open("a", encoding="utf-8") as f:
    f.write(f"{sys.argv[1]} {entrada.get('tool_name')}\n")
