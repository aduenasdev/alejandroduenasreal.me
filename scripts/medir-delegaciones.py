"""Cuánto trabajo va a subagentes en un mes de sesiones de Claude Code.

Uso: python -I scripts/medir-delegaciones.py <carpeta ~/.claude/projects> <desde AAAA-MM-DD> <hasta AAAA-MM-DD> [salida.json]

Lee las transcripciones de Claude Code del equipo donde se ejecuta: sirve para medir las tuyas, no para repetir las
del autor. Con el JSON que publica la nota se pueden recalcular todas sus cifras.

- Sesión: cada transcripción principal (<proyecto>/<id>.jsonl) que empezó en el periodo. Solo cuentan las respuestas
  con fecha hasta el final del día `hasta`, así que una sesión que sigue abierta no mueve las cifras.
- Subagente: cada <proyecto>/<id>/subagents/agent-*.jsonl de esas sesiones que empezó en el periodo, con su tipo y su
  modelo del .meta.json. `inherit` es un fork: hereda el modelo y la conversación de la sesión.
- Tokens: entrada, caché escrita, caché leída y salida del campo `usage`, una vez por respuesta (message.id).
- Finalidad: por el tipo de subagente y por la descripción del encargo (reglas en `finalidad`). La salida JSON no lleva
  rutas, ids, encargos ni contenido.
- Excluye carpetas temporales (scratchpad) y de pruebas.
"""
import collections
import glob
import json
import os
import re
import statistics
import sys

MODELOS = {"sonnet": "claude-sonnet-5-5", "opus": "claude-opus-5-5", "haiku": "claude-haiku-5-5"}


def leer(path, limite):
    """Primera marca de tiempo y tokens de una transcripción, sin las respuestas posteriores a `limite`."""
    vistos, tot, primero = set(), collections.Counter(), None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            ts = ev.get("timestamp") or ""
            if primero is None and ts:
                primero = ts
            msg = ev.get("message") or {}
            u, mid = msg.get("usage"), msg.get("id")
            if msg.get("role") != "assistant" or not u or mid in vistos or (ts and ts[:10] > limite):
                continue
            vistos.add(mid)
            tot["entrada"] += u.get("input_tokens", 0) or 0
            tot["cache_escrita"] += u.get("cache_creation_input_tokens", 0) or 0
            tot["cache_leida"] += u.get("cache_read_input_tokens", 0) or 0
            tot["salida"] += u.get("output_tokens", 0) or 0
    return primero, tot


def finalidad(tipo, desc):
    if tipo == "web-fetch":
        return "leer web"
    if tipo == "revisor" or re.search(r"(?i)comprobar|verif|revis|evaluation|review|^QA", desc):
        if not (tipo == "fork" or re.search(r"(?i)implement", desc)):
            return "verificar"
    if tipo == "fork" or re.search(r"(?i)implement|lote|^PR ", desc):
        return "implementar"
    return "investigar o redactar"


def total(c):
    return sum(c.values())


def main():
    base, desde, hasta = sys.argv[1:4]
    salida = sys.argv[4] if len(sys.argv) > 4 else None
    sesiones, subs = [], []
    for proj in os.listdir(base):
        if any(x in proj for x in ("scratchpad", "Temp", "prueba-kit")):
            continue
        for principal in glob.glob(os.path.join(base, proj, "*.jsonl")):
            primero, tot = leer(principal, hasta)
            if not primero or not (desde <= primero[:10] <= hasta) or not tot:
                continue
            sid = os.path.splitext(os.path.basename(principal))[0]
            ses = {"tokens": total(tot), "sin_cache_leida": total(tot) - tot["cache_leida"], "salida": tot["salida"],
                   "subagentes": 0, "tokens_sub": 0}
            for meta in glob.glob(os.path.join(base, proj, sid, "subagents", "*.meta.json")):
                with open(meta, encoding="utf-8") as fh:
                    m = json.load(fh)
                sprimero, st = leer(meta[: -len(".meta.json")] + ".jsonl", hasta)
                if not sprimero or sprimero[:10] > hasta:
                    continue
                tipo = m.get("agentType", "?")
                subs.append({"fecha": sprimero[:10], "tipo": tipo, "modelo": MODELOS.get(m.get("model"), m.get("model")),
                             "finalidad": finalidad(tipo, m.get("description", "")), "tokens": total(st),
                             "sin_cache_leida": total(st) - st["cache_leida"], "salida": st["salida"]})
                ses["subagentes"] += 1
                ses["tokens_sub"] += total(st)
            sesiones.append(ses)

    n = len(sesiones)
    con = [s for s in sesiones if s["subagentes"]]
    tp, ts = sum(s["tokens"] for s in sesiones), sum(s["tokens_sub"] for s in sesiones)
    np_, ns = sum(s["sin_cache_leida"] for s in sesiones), sum(x["sin_cache_leida"] for x in subs)
    sp, ss = sum(s["salida"] for s in sesiones), sum(x["salida"] for x in subs)
    print(f"Periodo {desde} a {hasta}: {n} sesiones, {n - len(con)} sin subagentes ({100*(n-len(con))/n:.1f} %), "
          f"{len(con)} delegan, {len(subs)} subagentes")
    print(f"Tokens: subagentes {100*ts/(tp+ts):.1f} % de {tp+ts:,}; sin lecturas de caché, {100*ns/(np_+ns):.1f} %; "
          f"de salida, {100*ss/(sp+ss):.1f} %")
    por_sesion = sorted(s["subagentes"] for s in con)
    print(f"Subagentes por sesión que delega: mediana {statistics.median(por_sesion)}, máximo {por_sesion[-1]}, "
          f"con uno solo {por_sesion.count(1)}")
    grandes = sorted(sesiones, key=lambda s: s["tokens"], reverse=True)  # solo la conversación principal
    q = max(1, n // 4)
    for nombre, grupo in (("cuarto con más tokens en la conversación principal", grandes[:q]), ("resto", grandes[q:])):
        c = sum(1 for s in grupo if s["subagentes"])
        print(f"  {nombre}: {c} de {len(grupo)} delegan ({100*c/len(grupo):.0f} %)")
    print("Por finalidad:")
    por = collections.defaultdict(list)
    for x in subs:
        por[x["finalidad"]].append(x)
    for f, xs in sorted(por.items(), key=lambda kv: -len(kv[1])):
        t = sum(x["tokens"] for x in xs)
        mods = collections.Counter(x["modelo"] for x in xs).most_common()
        dias = sorted(collections.Counter(x["fecha"] for x in xs).items())
        print(f"  {f:22} {len(xs):4}  {100*t/ts:5.1f} %  mayor {100*max(x['tokens'] for x in xs)/ts:4.1f} %  "
              f"modelos {mods}  días {len(dias)}")
    if salida:
        with open(salida, "w", encoding="utf-8") as fh:
            json.dump({"periodo": [desde, hasta], "sesiones": [
                {k: s[k] for k in ("tokens", "sin_cache_leida", "salida", "subagentes", "tokens_sub")}
                for s in sorted(sesiones, key=lambda s: -s["tokens"])], "subagentes": subs},
                fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
