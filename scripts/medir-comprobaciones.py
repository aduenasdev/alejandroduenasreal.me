"""Mide qué comprueba el arnés en las sesiones de Claude Code (nota «La calidad no la pone el bucle»).

Lee ~/.claude/projects/*/*.jsonl (sesiones principales; los subagentes están en subcarpetas y no cuentan) y escribe
una fila por sesión con recuentos: ni rutas, ni encargos, ni órdenes, ni contenido.

Una «comprobación» es una orden de terminal que ejecuta tests, lint, tipos, build o validación (lista en COMPRUEBA).
Falla si la herramienta la marca como error (código de salida distinto de cero) o si su salida dice «salida: N» con N≠0
(la forma `orden > log; echo "salida: $?"`). Una «tarea» es cada mensaje de la persona y lo que hace el agente hasta el
siguiente; «con cambios» si en ella el agente edita o escribe un fichero.

Uso: python scripts/medir-comprobaciones.py DESDE HASTA [carpeta [trozo-a-excluir ...]] > docs/blog/datos/comprobaciones.json
"""
import glob, json, os, re, sys

DESDE, HASTA = sys.argv[1], sys.argv[2]
base = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser('~/.claude/projects')
EXCLUIR = sys.argv[4:]
RUIDO = ('<command-', '<local-command', '<system-reminder', 'Caveat:', 'This session is being continued', '<task-notification', '<bash-')
TERMINAL = ('Bash', 'PowerShell')
EDITA = ('Edit', 'Write', 'MultiEdit', 'NotebookEdit')
COMPRUEBA = re.compile(
    r'\b(npm (run )?(test|check|lint|build|typecheck)|npm run test:\w+|npx (tsc|eslint|vitest|jest|playwright|astro check)'
    r'|astro check|node --test|pytest|python -m (pytest|unittest)|ruff|mypy|mvn\S* (test|verify|package)'
    r'|gradlew? (test|build|check)|dotnet (test|build)|cargo (test|build|check|clippy)|go (test|vet|build)'
    r'|openspec\S* validate|flutter (test|analyze))\b')
SALIDA = re.compile(r'salida: ?(-?\d+)')
# Filtro detrás de la orden: el código de salida que se ve es el del filtro, no el de la comprobación
FILTRO = re.compile(r'(?<!\|)\|(?!\|)\s*(tail|head|grep|Select-Object|Select-String|findstr|sed|awk)\b')
# Formas de conservar el código de salida aunque haya filtro
GUARDA = re.compile(r'PIPESTATUS|pipefail|salida|LASTEXITCODE|\$\?|exit=', re.I)
# Mutante: se guarda una copia del fichero (.bak), se rompe a propósito y se pasan los tests para ver que fallan
MUTANTE = re.compile(r'\.bak\b')
# Ficheros de código (los cambios en Markdown, JSON de textos o notas no piden tests)
CODIGO = re.compile(r'\.(ts|tsx|js|mjs|cjs|jsx|py|java|kt|cs|go|rs|astro|vue|svelte|css|sql|ps1|sh)$', re.I)
FALLO_TEXTO = re.compile(r'(# fail [1-9]|\b[1-9]\d* (failed|failing)\b|error TS\d|npm ERR!|npm error|✖ \d+ problems? \([1-9]|ELIFECYCLE|Command failed)')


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


def es_barrera(t):
    b = t.lower()
    return ('denied by' in b or b.startswith('<tool_use_error>blocked') or 'blocked by' in b
            or ('hook' in b and ('block' in b or 'denied' in b)))


filas = []
for f in sorted(glob.glob(os.path.join(base, '*', '*.jsonl'))):
    if any(x in os.path.basename(os.path.dirname(f)) for x in EXCLUIR):
        continue
    eventos, vistos, fecha = [], set(), None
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
                    i = c.get('input') or {}
                    orden = i.get('command', '') if c.get('name') in TERMINAL else (i.get('file_path') or i.get('notebook_path') or '')
                    eventos.append(('uso', c.get('id'), c.get('name'), orden))
        elif d.get('type') == 'user' and isinstance(m.get('content'), list):
            for c in m['content']:
                if isinstance(c, dict) and c.get('type') == 'tool_result':
                    eventos.append(('resultado', c.get('tool_use_id'), bool(c.get('is_error')), texto(c.get('content'))))
    fecha = (fecha or '')[:10]
    if not (DESDE <= fecha <= HASTA) or not any(e[0] == 'persona' for e in eventos):
        continue
    usos = {e[1]: (e[2], e[3]) for e in eventos if e[0] == 'uso'}
    r = dict(fecha=fecha, tareas=0, tareas_con_cambios=0, con_cambios_comprobadas=0, con_cambios_sin_comprobar=0,
             comprobaciones=0, comprobaciones_fallidas=0, tareas_con_fallo=0, fallo_luego_en_verde=0,
             fallo_sin_verde_al_cerrar=0, ediciones=0, bloqueos_de_regla=0,
             con_filtro=0, con_filtro_sin_guarda=0, fallo_solo_en_texto=0, mutantes=0,
             tareas_con_codigo=0, codigo_comprobado=0, codigo_sin_comprobar=0)

    def cerrar(t):
        if not t['activa']:
            return
        r['tareas'] += 1
        if t['edita']:
            r['tareas_con_cambios'] += 1
            # ¿Hubo una comprobación después del último cambio?
            if t['ultima_comp'] is not None and t['ultima_comp'] > t['ultima_edicion']:
                r['con_cambios_comprobadas'] += 1
            else:
                r['con_cambios_sin_comprobar'] += 1
        if t['codigo']:
            r['tareas_con_codigo'] += 1
            if t['ultima_comp'] is not None and t['ultima_comp'] > t['ultimo_codigo']:
                r['codigo_comprobado'] += 1
            else:
                r['codigo_sin_comprobar'] += 1
        if t['fallos']:
            r['tareas_con_fallo'] += 1
            if t['ultimo_resultado'] == 'verde':
                r['fallo_luego_en_verde'] += 1
            else:
                r['fallo_sin_verde_al_cerrar'] += 1

    def nueva():
        return dict(activa=False, edita=False, ultima_edicion=-1, codigo=False, ultimo_codigo=-1, ultima_comp=None, fallos=0, ultimo_resultado=None)

    t, paso = nueva(), 0
    for e in eventos:
        paso += 1
        if e[0] == 'persona':
            cerrar(t)
            t = nueva()
            t['activa'] = True
        elif e[0] == 'resultado' and e[1] in usos:
            nombre, orden = usos[e[1]]
            err, salida = e[2], e[3]
            if err and es_barrera(salida):
                r['bloqueos_de_regla'] += 1
                continue
            if nombre in EDITA and not err:
                r['ediciones'] += 1
                t['edita'], t['ultima_edicion'] = True, paso
                if CODIGO.search(orden):
                    t['codigo'], t['ultimo_codigo'] = True, paso
            elif nombre in TERMINAL and COMPRUEBA.search(orden):
                s = SALIDA.findall(salida)
                falla = err or (bool(s) and s[-1] != '0')
                r['comprobaciones'] += 1
                if MUTANTE.search(orden):
                    r['mutantes'] += 1
                    continue           # el fallo de un mutante es el resultado buscado, no un fallo
                if FILTRO.search(orden):
                    r['con_filtro'] += 1
                    if not GUARDA.search(orden):
                        r['con_filtro_sin_guarda'] += 1
                        if not falla and FALLO_TEXTO.search(salida):
                            r['fallo_solo_en_texto'] += 1
                t['ultima_comp'] = paso
                if falla:
                    r['comprobaciones_fallidas'] += 1
                    t['fallos'] += 1
                    t['ultimo_resultado'] = 'rojo'
                else:
                    t['ultimo_resultado'] = 'verde'
    cerrar(t)
    filas.append(r)

json.dump(dict(desde=DESDE, hasta=HASTA, sesiones=filas), sys.stdout, ensure_ascii=False, indent=1)
