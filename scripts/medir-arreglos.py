"""Cuántos PR fusionados necesitaron un arreglo poco después, por tamaño, especificación y autor.

Uso:
    python medir-arreglos.py --repos ORG/REPO [ORG/REPO ...] [--cache DIR] [--salida resultado.json]
                              [--agentes-autor LOGIN,...] [--agentes-rama claude/,copilot/,...] [--agentes-firma]
                              [--dias 7] [--desde AAAA-MM-DD] [--hasta AAAA-MM-DD] [--detalle detalle.csv]
                    [--descartar ORG/REPO#N,...]

Qué cuenta:
- «Arreglo confirmado»: el PR de arreglo nombra al original: su número (#123), su ticket (ABC-123) o el número de
  su especificación en el ámbito del título (feat(0124f) -> fix(0124f)). Es la cifra fiable; la de abajo es el techo.
- Un PR fusionado está «arreglado después» si, en los N días siguientes a fusionarse (7 por defecto), se fusiona
  otro PR del mismo repositorio que es un arreglo (título o rama empieza por fix/hotfix/revert, o habla de
  arreglar o corregir) y toca al menos uno de sus ficheros de código.
- «Ficheros de código»: todo menos documentación, especificaciones, lockfiles e imágenes.
- «Con especificación»: el PR toca openspec/, specs/ o especificaciones/ (ajústalo en RUTAS_SPEC).
- «Con pruebas»: el PR toca algún fichero de pruebas.
- «Commits tras abrir»: commits con fecha de autor posterior a la apertura del PR (rondas de corrección).
- Los bots (dependabot, renovate…) no cuentan.

Quién es agente (si no se da ninguna regla, todo cuenta como «personas»):
- --agentes-autor: PR abiertos por esas cuentas (p. ej. la cuenta con la que trabaja el agente).
- --agentes-rama: PR cuya rama empieza por esos prefijos.
- --agentes-firma: PR con algún commit firmado «Co-authored-by: Claude/Copilot/Codex/Cursor…».

Necesita `gh` con sesión iniciada y permiso de lectura en los repositorios. Solo biblioteca estándar.
La salida solo lleva recuentos: sin títulos, sin rutas y sin contenido (salvo el CSV de --detalle, que es local).
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

QUERY = """
query($owner:String!,$name:String!,$cursor:String){
  repository(owner:$owner,name:$name){
    pullRequests(first:30, after:$cursor, states:[MERGED,CLOSED], orderBy:{field:CREATED_AT,direction:ASC}){
      pageInfo{hasNextPage endCursor}
      nodes{
        number title body headRefName state createdAt mergedAt closedAt
        author{login}
        files(first:100){totalCount nodes{path additions deletions}}
        commits(first:100){totalCount nodes{commit{authoredDate message}}}
      }
    }
  }
}
"""

NO_CODIGO = re.compile(
    r"(\.(md|mdx|txt|rst|png|jpe?g|webp|gif|svg|ico|pdf|lock)$)"
    r"|(^|/)(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|poetry\.lock|uv\.lock|Cargo\.lock|go\.sum)$"
    r"|(^|/)(docs?|openspec|specs?|especificaciones)/"
    r"|(^|/)CHANGELOG",
    re.IGNORECASE,
)
RUTAS_SPEC = re.compile(r"(^|/)(openspec|specs?|especificaciones)/", re.IGNORECASE)
PRUEBAS = re.compile(
    r"(^|/)(tests?|__tests__|e2e|spec)/|(^|/)src/test/|(^|/)test_[^/]+\.py$|_test\.(py|go)$"
    r"|\.(test|spec)\.[cm]?[jt]sx?$|Tests?\.(java|kt|cs)$",
    re.IGNORECASE,
)
ES_ARREGLO = re.compile(r"^\s*(fix|hotfix|bugfix|revert)\b|\barregl|\bcorrig|\bcorrecci", re.IGNORECASE)
RAMA_ARREGLO = re.compile(r"^(fix|hotfix|bugfix|revert)[-/]", re.IGNORECASE)
FIRMA = re.compile(r"co-authored-by:.*\b(claude|copilot|codex|cursor|devin|aider)\b", re.IGNORECASE)
BOTS = re.compile(r"(\[bot\]$|^app/|dependabot|renovate)", re.IGNORECASE)
TICKET = re.compile(r"\b[A-Z][A-Z0-9]+-\d+\b")            # claves de Jira y parecidas: ABC-123
AMBITO = re.compile(r"^\s*\w+\(([^)]*\d[^)]*)\)")          # feat(0124f): ...  -> 0124f
PUNTO = re.compile(r"\(punto (\d+)\)", re.IGNORECASE)        # ... (punto 15)
TRAMOS = [(1, 50, "1-50"), (51, 200, "51-200"), (201, 500, "201-500"), (501, 10**9, ">500")]


def fecha(texto: str | None) -> datetime | None:
    return datetime.fromisoformat(texto.replace("Z", "+00:00")) if texto else None


def bajar(repo: str, cache: Path) -> list[dict]:
    fichero = cache / (repo.replace("/", "__") + ".json")
    if fichero.exists():
        return json.loads(fichero.read_text(encoding="utf-8"))
    owner, name = repo.split("/")
    prs, cursor = [], None
    while True:
        args = ["gh", "api", "graphql", "-f", f"query={QUERY}", "-F", f"owner={owner}", "-F", f"name={name}"]
        if cursor:
            args += ["-F", f"cursor={cursor}"]
        out = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
        if out.returncode != 0:
            raise SystemExit(f"{repo}: {out.stderr[:500]}")
        datos = json.loads(out.stdout)["data"]["repository"]["pullRequests"]
        prs += datos["nodes"]
        if not datos["pageInfo"]["hasNextPage"]:
            break
        cursor = datos["pageInfo"]["endCursor"]
    cache.mkdir(parents=True, exist_ok=True)
    fichero.write_text(json.dumps(prs, ensure_ascii=False), encoding="utf-8")
    return prs


def preparar(repo: str, crudo: dict, args) -> dict | None:
    autor = (crudo.get("author") or {}).get("login") or "?"
    if BOTS.search(autor):
        return None
    ficheros = crudo["files"]["nodes"]
    codigo = [f for f in ficheros if not NO_CODIGO.search(f["path"])]
    creado = fecha(crudo["createdAt"])
    commits = [c["commit"] for c in crudo["commits"]["nodes"]]
    agente = False
    if args.agentes_autor and autor.lower() in args.agentes_autor:
        agente = True
    if args.agentes_rama and crudo["headRefName"].lower().startswith(tuple(args.agentes_rama)):
        agente = True
    if args.agentes_firma and any(FIRMA.search(c.get("message") or "") for c in commits):
        agente = True
    return {
        "repo": repo,
        "numero": crudo["number"],
        "titulo": crudo["title"],
        "rama": crudo["headRefName"],
        "autor": autor,
        "quien": "agentes" if agente else "personas",
        "creado": creado,
        "fusionado": fecha(crudo.get("mergedAt")),
        "cerrado": fecha(crudo.get("closedAt")),
        "ficheros_codigo": {f["path"] for f in codigo},
        "lineas_codigo": sum(f["additions"] + f["deletions"] for f in codigo),
        "truncado": crudo["files"]["totalCount"] > len(ficheros),
        "con_spec": any(RUTAS_SPEC.search(f["path"]) for f in ficheros),
        "con_pruebas": any(PRUEBAS.search(f["path"]) for f in ficheros),
        "commits_tras_abrir": sum(1 for c in commits if fecha(c["authoredDate"]) > creado),
        "ids": ids_de(crudo),
        "texto": f"{crudo['title']}\n{crudo.get('body') or ''}\n{crudo['headRefName']}",
        "es_arreglo": bool(ES_ARREGLO.search(crudo["title"]) or RAMA_ARREGLO.search(crudo["headRefName"])),
    }


def ids_de(crudo: dict) -> set[str]:
    """Lo que identifica al PR en otro PR que lo arregle: su número, su ticket o el número de su especificación."""
    titulo, rama = crudo["title"], crudo["headRefName"]
    ids = {f"#{crudo['number']}"}
    ids |= set(TICKET.findall(f"{titulo} {rama}"))
    ambito = AMBITO.search(titulo)
    if ambito:
        ids |= {x.strip() for x in ambito.group(1).split(",") if re.search(r"\d", x)}
    ids |= {f"punto {n}" for n in PUNTO.findall(titulo)}
    return ids


def nombra(texto: str, ident: str) -> bool:
    if ident.startswith("#"):
        return re.search(re.escape(ident) + r"\b", texto) is not None
    return re.search(r"(?<![\w-])" + re.escape(ident) + r"(?![\w-])", texto, re.IGNORECASE) is not None


def tramo(lineas: int) -> str:
    for minimo, maximo, nombre in TRAMOS:
        if minimo <= lineas <= maximo:
            return nombre
    return "sin código"


def marcar_arreglados(prs: list[dict], dias: int) -> None:
    fusionados = sorted((p for p in prs if p["fusionado"]), key=lambda p: p["fusionado"])
    for p in fusionados:
        p["arreglado_por"] = None
        p["confirmado_por"] = None
        if not p["ficheros_codigo"]:
            continue
        limite = p["fusionado"] + timedelta(days=dias)
        for q in fusionados:
            if q is p or q["repo"] != p["repo"] or not q["es_arreglo"]:
                continue
            if not (p["fusionado"] < q["fusionado"] <= limite):
                continue
            if p["arreglado_por"] is None and p["ficheros_codigo"] & q["ficheros_codigo"]:
                p["arreglado_por"] = q
            if p["confirmado_por"] is None and any(nombra(q["texto"], i) for i in p["ids"]):
                p["confirmado_por"] = q


def pct(parte: int, total: int) -> float | None:
    return round(100 * parte / total, 1) if total else None


def resumen(grupo: list[dict]) -> dict:
    con_codigo = [p for p in grupo if p["ficheros_codigo"]]
    arreglados = [p for p in con_codigo if p["arreglado_por"]]
    confirmados = [p for p in con_codigo if p["confirmado_por"]]
    con_id = [p for p in con_codigo if len(p["ids"]) > 1]
    return {
        "fusionados": len(grupo),
        "con_codigo": len(con_codigo),
        "arreglados_despues": len(arreglados),
        "porcentaje_arreglados": pct(len(arreglados), len(con_codigo)),
        "con_identificador": len(con_id),
        "porcentaje_con_identificador": pct(len(con_id), len(con_codigo)),
        "arreglos_confirmados": len(confirmados),
        "porcentaje_confirmados": pct(len(confirmados), len(con_codigo)),
        "porcentaje_confirmados_entre_los_que_tienen_identificador": pct(
            sum(1 for p in con_id if p["confirmado_por"]), len(con_id)),
        "lineas_codigo_mediana": statistics.median([p["lineas_codigo"] for p in con_codigo]) if con_codigo else None,
        "commits_tras_abrir_mediana": statistics.median([p["commits_tras_abrir"] for p in grupo]) if grupo else None,
        "horas_hasta_fusionar_mediana": round(statistics.median(
            [(p["fusionado"] - p["creado"]).total_seconds() / 3600 for p in grupo]), 1) if grupo else None,
        "porcentaje_con_spec": pct(sum(p["con_spec"] for p in grupo), len(grupo)),
        "porcentaje_con_pruebas": pct(sum(p["con_pruebas"] for p in con_codigo), len(con_codigo)),
    }


def tabla(grupo: list[dict], clave) -> dict:
    salida = {}
    for p in grupo:
        if p["ficheros_codigo"]:
            salida.setdefault(clave(p), []).append(p)
    return {k: {"con_codigo": len(v),
                "arreglados_despues": sum(1 for p in v if p["arreglado_por"]),
                "porcentaje": pct(sum(1 for p in v if p["arreglado_por"]), len(v)),
                "confirmados": sum(1 for p in v if p["confirmado_por"]),
                "porcentaje_confirmados": pct(sum(1 for p in v if p["confirmado_por"]), len(v)),
                "con_identificador": sum(1 for p in v if len(p["ids"]) > 1)}
            for k, v in sorted(salida.items())}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repos", nargs="+", required=True)
    ap.add_argument("--cache", type=Path, default=Path("cache-prs"))
    ap.add_argument("--salida", type=Path)
    ap.add_argument("--detalle", type=Path, help="CSV local con un PR por fila (lleva títulos: no publicarlo)")
    ap.add_argument("--agentes-autor", type=lambda s: {x.strip().lower() for x in s.split(",") if x.strip()}, default=set())
    ap.add_argument("--agentes-rama", type=lambda s: [x.strip().lower() for x in s.split(",") if x.strip()], default=[])
    ap.add_argument("--agentes-firma", action="store_true")
    ap.add_argument("--descartar", type=lambda s: {x.strip() for x in s.split(",") if x.strip()}, default=set(),
                    help="PR originales cuyo arreglo confirmado resultó no serlo al leerlo: ORG/REPO#N,...")
    ap.add_argument("--dias", type=int, default=7)
    ap.add_argument("--desde", type=lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc))
    ap.add_argument("--hasta", type=lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc))
    args = ap.parse_args()

    prs = []
    for repo in args.repos:
        prs += [p for p in (preparar(repo, c, args) for c in bajar(repo, args.cache)) if p]
    marcar_arreglados(prs, args.dias)
    descartados = 0
    for p in prs:
        if p.get("confirmado_por") and f"{p['repo']}#{p['numero']}" in args.descartar:
            p["confirmado_por"] = None
            descartados += 1

    hasta = args.hasta or datetime.now(timezone.utc) - timedelta(days=args.dias)
    dentro = [p for p in prs if p["fusionado"] and (not args.desde or p["fusionado"] >= args.desde)
              and p["fusionado"] <= hasta]
    rechazados = [p for p in prs if not p["fusionado"] and p["cerrado"]
                  and (not args.desde or p["cerrado"] >= args.desde) and p["cerrado"] <= hasta]

    resultado = {
        "repos": len(args.repos),
        "ventana": {"desde": min(p["fusionado"] for p in dentro).date().isoformat() if dentro else None,
                    "hasta": hasta.date().isoformat(), "dias_para_el_arreglo": args.dias},
        "cerrados_sin_fusionar": {q: sum(1 for p in rechazados if p["quien"] == q) for q in ("agentes", "personas")},
        "truncados_a_100_ficheros": sum(p["truncado"] for p in dentro),
        "confirmados_descartados_a_mano": descartados,
    }
    for quien in ("agentes", "personas"):
        grupo = [p for p in dentro if p["quien"] == quien]
        if not grupo:
            continue
        resultado[quien] = {
            **resumen(grupo),
            "por_tamano": tabla(grupo, lambda p: tramo(p["lineas_codigo"])),
            "por_especificacion": tabla(grupo, lambda p: "con spec" if p["con_spec"] else "sin spec"),
            "por_pruebas": tabla(grupo, lambda p: "con pruebas" if p["con_pruebas"] else "sin pruebas"),
            "por_commits_tras_abrir": tabla(grupo, lambda p: "0" if p["commits_tras_abrir"] == 0
                                            else "1-2" if p["commits_tras_abrir"] <= 2 else "3+"),
            "por_repo": tabla(grupo, lambda p: f"repo {args.repos.index(p['repo']) + 1}"),
        }

    texto = json.dumps(resultado, ensure_ascii=False, indent=2)
    print(texto)
    if args.salida:
        args.salida.write_text(texto + "\n", encoding="utf-8")
    if args.detalle:
        with args.detalle.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["repo", "pr", "quien", "lineas_codigo", "spec", "pruebas", "commits_tras_abrir",
                        "es_arreglo", "ids", "arreglado_por", "confirmado_por", "titulo", "titulo_arreglo", "titulo_confirmado"])
            for p in sorted(dentro, key=lambda p: (p["repo"], p["numero"])):
                q, c = p["arreglado_por"], p["confirmado_por"]
                w.writerow([p["repo"], p["numero"], p["quien"], p["lineas_codigo"], p["con_spec"], p["con_pruebas"],
                            p["commits_tras_abrir"], p["es_arreglo"], " ".join(sorted(p["ids"])),
                            q["numero"] if q else "", c["numero"] if c else "", p["titulo"],
                            q["titulo"] if q else "", c["titulo"] if c else ""])


if __name__ == "__main__":
    sys.exit(main())
