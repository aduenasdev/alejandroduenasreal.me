"""Aplica un semáforo de especificación a los PR fusionados de un repositorio de GitHub.

Uso: python -I scripts/medir-semaforo.py [owner/repo] [salida.json] [hasta AAAA-MM-DD]
     Sin argumentos repite el estudio de la nota: aduenasdev/alejandroduenasreal.me, PR fusionados hasta el
     2026-12-17, y escribe docs/blog/datos/semaforo-web-2026-12.json. Con otro repositorio, sin fecha tope salvo que se
     dé, y solo escribe el JSON si se le pasa la ruta.

Necesita `gh` con sesión en GitHub; solo usa la biblioteca estándar de Python.

Qué hace con cada PR fusionado (sin bots):
- Calcula el **nivel mínimo** con la política por defecto de abajo, a partir de los ficheros y las líneas del diff:
  0 sin especificación · 1 ficha en el PR · 2 cambio de OpenSpec · 3 además diseño y aprobación previa.
- Mira qué hizo de verdad con OpenSpec (y cuenta las líneas añadidas en los `specs/` de su propio cambio):
  - «con specs»: crea su propio cambio (un `proposal.md` nuevo) y trae requisitos y escenarios (`specs/`);
  - «sin specs»: crea su propio cambio, pero sin `specs/` (`skip_specs`);
  - «ninguno»: no crea un cambio propio (renombrar al archivar o corregir uno anterior no cuenta).
- Salta los PR que solo archivan cambios ya fusionados (antes del PR #23, el archivo iba en un PR aparte).
- Mide los PR apilados por su diff propio (ver APILADOS).
"""

from __future__ import annotations

import collections
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_DEL_ESTUDIO = "aduenasdev/alejandroduenasreal.me"
SALIDA_DEL_ESTUDIO = "docs/blog/datos/semaforo-web-2026-12.json"
HASTA_DEL_ESTUDIO = "2026-12-17"

POLITICA = {
    "rojo": [
        "**/migrations/**", "**/migration/**", "**/db/migrate/**", "**/alembic/**", "**/flyway/**", "**/liquibase/**",
        "**/*.sql", "**/auth/**", "**/security/**", "**/seguridad/**", "**/payments/**", "**/pagos/**", "**/billing/**",
        "**/infra/**", "**/terraform/**", "**/*.tf", "**/k8s/**", "**/helm/**",
        ".github/workflows/**", ".claude/**", ".githooks/**", "especificaciones/politica.json",
    ],
    "sin_especificacion": [
        "**/*.md", "docs/**", "**/*.txt", "**/*.lock", "**/package-lock.json", "**/pnpm-lock.yaml", "**/yarn.lock",
        "openspec/**", "especificaciones/**",
    ],
    "amarillo_lineas": 300,
    "amarillo_ficheros": 10,
    "verde_lineas": 20,
}
FICHERO_DE_PRUEBA = re.compile(
    r"(^|/)(tests?|__tests__|spec|specs)/|(^|/)src/test/|(^|/)test_[^/]+\.py$|_test\.(py|go)$|\.(test|spec)\.[cm]?[jt]sx?$|Tests?\.(java|kt)$",
    re.IGNORECASE,
)
# El PR #7 se abrió contra main desde la punta de una pila de ramas (#1 a #6) y se fusionó el primero: GitHub le
# atribuye el diff de toda la pila. Se mide su diff propio, desde la punta del #6.
APILADOS = {(REPO_DEL_ESTUDIO, 7): "f815d9d"}
SOLO_ARCHIVO = re.compile(r"(?i)^specs vigentes|^chore\(openspec\): archivar")


def coincide(ruta: str, patrones: list[str]) -> bool:
    return any(fnmatch.fnmatch(ruta, p) or (p.startswith("**/") and fnmatch.fnmatch(ruta, p[3:])) for p in patrones)


def nivel_minimo(cambios: list[tuple[str, int]]) -> tuple[int, str]:
    """``cambios``: (ruta, líneas añadidas más borradas) de cada fichero. Devuelve el nivel y el motivo."""
    rojos = [r for r, _ in cambios if coincide(r, POLITICA["rojo"])]
    if rojos:
        return 3, "toca la zona roja: " + ", ".join(rojos[:3])
    codigo = [(r, n) for r, n in cambios
              if not coincide(r, POLITICA["sin_especificacion"]) and not FICHERO_DE_PRUEBA.search(r)]
    lineas = sum(n for _, n in codigo)
    if lineas > POLITICA["amarillo_lineas"] or len(codigo) > POLITICA["amarillo_ficheros"]:
        return 2, f"{lineas} líneas de código en {len(codigo)} ficheros"
    if lineas > POLITICA["verde_lineas"]:
        return 1, f"{lineas} líneas de código"
    return 0, "cambio pequeño o solo documentación y dependencias"


def gh(*args: str):
    return json.loads(subprocess.run(["gh", *args], capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def ficheros_del_pr(repo: str, numero: int, cabeza: str) -> list[dict]:
    base = APILADOS.get((repo, numero))
    if base:
        return gh("api", f"repos/{repo}/compare/{base}...{cabeza}")["files"]
    todos, pagina = [], 1
    while True:
        lote = gh("api", f"repos/{repo}/pulls/{numero}/files?per_page=100&page={pagina}")
        todos += lote
        if len(lote) < 100:
            return todos
        pagina += 1


def openspec_propio(ficheros: list[dict]) -> tuple[str, int]:
    """Qué hizo el PR con OpenSpec y cuántas líneas de requisitos y escenarios (``specs/`` de su propio cambio) trajo."""
    nuevos = [f for f in ficheros if f["status"] == "added" and f["filename"].startswith("openspec/changes/")]
    carpetas = {f["filename"].removesuffix("/proposal.md") for f in nuevos if f["filename"].endswith("/proposal.md")}
    if not carpetas:
        return "ninguno", 0
    specs = [f for f in nuevos if any(f["filename"].startswith(c + "/specs/") for c in carpetas)]
    return ("con specs" if specs else "sin specs"), sum(f["additions"] for f in specs)


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    repo = sys.argv[1] if len(sys.argv) > 1 else REPO_DEL_ESTUDIO
    del_estudio = repo == REPO_DEL_ESTUDIO
    salida = sys.argv[2] if len(sys.argv) > 2 else (SALIDA_DEL_ESTUDIO if del_estudio else None)
    hasta = sys.argv[3] if len(sys.argv) > 3 else (HASTA_DEL_ESTUDIO if del_estudio else None)
    prs = gh("pr", "list", "-R", repo, "--state", "merged", "--limit", "500",
             "--json", "number,title,author,mergedAt,headRefOid")
    filas = []
    for pr in sorted(prs, key=lambda p: p["number"]):
        if pr["author"].get("is_bot") or "dependabot" in pr["author"]["login"] or SOLO_ARCHIVO.search(pr["title"]):
            continue
        if hasta and pr["mergedAt"][:10] > hasta:
            continue
        ficheros = ficheros_del_pr(repo, pr["number"], pr["headRefOid"])
        cambios = [(f["filename"], f["additions"] + f["deletions"]) for f in ficheros]
        nivel, motivo = nivel_minimo(cambios)
        openspec, lineas_specs = openspec_propio(ficheros)
        filas.append({"pr": pr["number"], "fusionado": pr["mergedAt"][:10], "nivel": nivel, "motivo": motivo,
                      "openspec": openspec, "lineas_specs": lineas_specs, "lineas": sum(n for _, n in cambios),
                      "ficheros": len(cambios)})

    if not filas:
        print(f"{repo}: 0 PR de cambios")
        return
    print(f"{repo}: {len(filas)} PR de cambios, del {filas[0]['fusionado']} al {filas[-1]['fusionado']}")
    print("Nivel mínimo:", dict(sorted(collections.Counter(f["nivel"] for f in filas).items())))
    print("OpenSpec propio:", dict(collections.Counter(f["openspec"] for f in filas)))
    for (n, o), k in sorted(collections.Counter((f["nivel"], f["openspec"]) for f in filas).items()):
        print(f"  nivel {n}  {o:10} {k}")
    de_mas = [f for f in filas if f["nivel"] <= 1 and f["openspec"] == "con specs"]
    print(f"Nivel 0 o 1 con specs: {len(de_mas)} PR, {sum(f['lineas_specs'] for f in de_mas)} líneas de requisitos y escenarios")
    for f in filas:
        if f["nivel"] >= 2 or f["openspec"] == "ninguno":
            print(f"  #{f['pr']}: nivel {f['nivel']}, {f['openspec']}, {f['motivo']}")
    if salida:
        Path(salida).parent.mkdir(parents=True, exist_ok=True)
        with open(salida, "w", encoding="utf-8") as fh:
            json.dump(filas, fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
