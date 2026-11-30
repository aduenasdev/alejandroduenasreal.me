"""Mide quién para cada tarea en las sesiones de Claude Code (nota «Quién para a un agente»).

Lee ~/.claude/projects/*/*.jsonl (sesiones principales; los subagentes están en subcarpetas y no cuentan) y escribe
una fila por sesión con recuentos: ni rutas, ni encargos, ni contenido.
Uso: python scripts/medir-paradas.py [carpeta [trozo-a-excluir ...]] > docs/blog/datos/paradas.json
Los trozos excluyen las carpetas de proyecto cuyo nombre los contiene (por ejemplo, las de pruebas).
"""
import glob, json, os, sys

base = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/.claude/projects')
EXCLUIR = sys.argv[2:]
RUIDO = ('<command-', '<local-command', '<system-reminder', 'Caveat:', 'This session is being continued', '<task-notification', '<bash-')


def texto(c):
    return c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)


def es_persona(d):
    if d.get('type') != 'user' or d.get('isMeta') or d.get('isCompactSummary'):
        return False
    c = (d.get('message') or {}).get('content')
    if isinstance(c, str):
        t = c
    elif isinstance(c, list) and c and all(isinstance(x, dict) and x.get('type') in ('text', 'image') for x in c):
        t = ' '.join(x.get('text', '') for x in c)
    else:
        return False
    t = t.strip()
    return bool(t) and not t.startswith(RUIDO) and 'Request interrupted' not in t


def tipo_error(t):
    """persona: la persona dijo que no; barrera: lo paró una regla (permisos, hook o bloqueo); otro: falló la herramienta."""
    b = t.lower()
    # Esperas que rechaza la propia herramienta y diálogos de la página: no son reglas.
    if 'blocked: sleep' in b or 'leave site' in b:
        return 'otro'
    if "doesn't want to" in b or 'user rejected' in b:
        return 'persona'
    if ('denied by' in b or b.startswith('<tool_use_error>blocked') or 'blocked by' in b
            or ('hook' in b and ('block' in b or 'denied' in b))):
        return 'barrera'
    return 'otro'


filas = []
for f in sorted(glob.glob(os.path.join(base, '*', '*.jsonl'))):
    if any(x in os.path.basename(os.path.dirname(f)) for x in EXCLUIR):
        continue
    eventos, vistos = [], set()
    fecha = None
    for linea in open(f, encoding='utf-8', errors='ignore'):
        try:
            d = json.loads(linea)
        except ValueError:
            continue
        fecha = fecha or d.get('timestamp')
        m = d.get('message') or {}
        if es_persona(d):
            eventos.append(('persona',))
        elif d.get('type') == 'assistant' and isinstance(m.get('content'), list):
            for c in m['content']:
                if c.get('type') == 'tool_use' and c.get('id') not in vistos:
                    vistos.add(c.get('id'))
                    eventos.append(('uso', c.get('id'), c.get('name'), json.dumps(c.get('input'), sort_keys=True)))
                elif c.get('type') == 'text' and c.get('text', '').strip():
                    eventos.append(('texto', c['text'].strip()))
        elif d.get('type') == 'user' and isinstance(m.get('content'), list):
            for c in m['content']:
                if isinstance(c, dict) and c.get('type') == 'tool_result':
                    eventos.append(('resultado', c.get('tool_use_id'), bool(c.get('is_error')), texto(c.get('content'))))
                elif isinstance(c, dict) and c.get('type') == 'text' and 'Request interrupted' in c.get('text', ''):
                    eventos.append(('interrupcion',))
    if not any(e[0] == 'persona' for e in eventos):
        continue
    usos = {e[1]: (e[2], e[3]) for e in eventos if e[0] == 'uso'}
    r = dict(fecha=(fecha or '')[:10], tareas=0, fin_terminado=0, fin_pregunta=0, fin_interrumpe=0, fin_dice_no=0, fin_barrera=0,
             herr_ok=0, herr_error=0, err_persona=0, err_barrera=0, err_otro=0,
             tras_repite=0, tras_ajusta=0, tras_cambia=0, tras_para=0)
    # Tareas: de un mensaje de la persona al siguiente.
    tareas, actual = [], None
    for e in eventos:
        if e[0] == 'persona':
            actual = []
            tareas.append(actual)
        elif actual is not None:
            actual.append(e)
    for t in tareas:
        if not t:
            continue
        r['tareas'] += 1
        for i, e in enumerate(t):
            if e[0] != 'resultado':
                continue
            if not e[2]:
                r['herr_ok'] += 1
                continue
            r['herr_error'] += 1
            tipo = tipo_error(e[3])
            r['err_' + tipo] += 1
            fallo = usos.get(e[1])
            sig = next((x for x in t[i + 1:] if x[0] in ('uso', 'interrupcion')), None)
            if sig is None or sig[0] == 'interrupcion':
                r['tras_para'] += 1
            elif fallo and (sig[2], sig[3]) == fallo:
                r['tras_repite'] += 1
            elif fallo and sig[2] == fallo[0]:
                r['tras_ajusta'] += 1
            else:
                r['tras_cambia'] += 1
        if any(x[0] == 'interrupcion' for x in t):
            r['fin_interrumpe'] += 1
            continue
        ultimo_res = next((x for x in reversed(t) if x[0] == 'resultado'), None)
        ultimo_txt = next((x for x in reversed(t) if x[0] == 'texto'), None)
        idx_res = t.index(ultimo_res) if ultimo_res else -1
        idx_txt = t.index(ultimo_txt) if ultimo_txt else -1
        if ultimo_res and ultimo_res[2] and tipo_error(ultimo_res[3]) != 'otro' and idx_res > idx_txt - 2 and t[-1][0] != 'uso':
            r['fin_dice_no' if tipo_error(ultimo_res[3]) == 'persona' else 'fin_barrera'] += 1
        elif ultimo_txt and ultimo_txt[1].rstrip('*_ `').endswith('?'):
            r['fin_pregunta'] += 1
        else:
            r['fin_terminado'] += 1
    filas.append(r)

json.dump(filas, sys.stdout, ensure_ascii=False, indent=1)
