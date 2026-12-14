"""Portada de «Un arreglo tiene que decir qué arregla»: risografía isométrica de dos tintas, hecha con código.

Una rejilla de PR en el suelo. Unos pocos son arreglos (verdes). Cada arreglo lleva una marca y un hilo verde hasta el
único PR que arregla, que lleva la misma marca (la cuenta buena). Alrededor, hilos grises de puntos hacia los vecinos que
solo comparten ficheros (la cuenta fácil). Uso: python scripts/portadas/arreglos.py > portada.svg
Se rasteriza a 1600×900 con Chrome sin ventana y se pasa a WebP (ver docs/blog/PLANTILLA.md).
"""
import math, random

W, H = 1600, 900
PAPEL, VERDE, GRIS = '#1b1d1c', '#3fcf8e', '#edefee'
S = 38
OX, OY = 800, 470
C, SN = math.cos(math.radians(30)), math.sin(math.radians(30))
random.seed(14)


def p(x, y, z=0):
    return (OX + (x - y) * C * S, OY + (x + y) * SN * S - z * S)


def poly(pts, **a):
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<polygon points="{d}" {attrs}/>'


def caja(x, y, z, dx, dy, dz, arriba, izq, der):
    t = [p(x, y, z + dz), p(x + dx, y, z + dz), p(x + dx, y + dy, z + dz), p(x, y + dy, z + dz)]
    l = [p(x, y + dy, z), p(x + dx, y + dy, z), p(x + dx, y + dy, z + dz), p(x, y + dy, z + dz)]
    r = [p(x + dx, y, z), p(x + dx, y + dy, z), p(x + dx, y + dy, z + dz), p(x + dx, y, z + dz)]
    return poly(l, **izq) + poly(r, **der) + poly(t, **arriba)


lleno, trama, gris_t = dict(fill=VERDE), dict(fill='url(#trama-verde)'), dict(fill='url(#trama-gris)')
PR = dict(arriba=dict(fill=GRIS), izq=gris_t, der=dict(fill=PAPEL, stroke=GRIS, stroke_width='2'))
ARREGLO = dict(arriba=lleno, izq=trama, der=gris_t)

# Rejilla de PR: (columna, fila) → posición en el suelo
COLS, FILAS, PASO, LADO, ALTO = 7, 7, 2.6, 1.6, 0.35
def pos(c, f):
    return (c * PASO - COLS * PASO / 2, f * PASO - FILAS * PASO / 2)

arreglos = {(5, 1): (3, 0), (1, 4): (2, 2), (4, 5): (6, 4), (2, 6): (0, 5)}   # arreglo → el PR que arregla
nombrados = set(arreglos.values())

out = []
# Suelo de puntos
for i in range(-14, 15):
    for j in range(-14, 15):
        x, y = p(i, j)
        if 0 < x < W and 0 < y < H:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{GRIS}" opacity=".12"/>')


def centro(c, f, z):
    x, y = pos(c, f)
    return p(x + LADO / 2, y + LADO / 2, z)


# Hilos grises de la cuenta fácil: cada arreglo, hacia vecinos que solo comparten ficheros
falsos = []
for (c, f) in arreglos:
    vecinos = [(c + dc, f + df) for dc in (-1, 0, 1) for df in (-1, 0, 1)
               if (dc or df) and 0 <= c + dc < COLS and 0 <= f + df < FILAS and (c + dc, f + df) not in arreglos]
    for v in random.sample(vecinos, min(4, len(vecinos))):
        a, b = centro(c, f, ALTO), centro(*v, ALTO)
        falsos.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{GRIS}" '
                      f'stroke-width="5" stroke-linecap="round" stroke-dasharray="0 13" opacity=".9"/>')

# Las losas, de atrás adelante
losas = []
for c, f in sorted(((c, f) for c in range(COLS) for f in range(FILAS)), key=lambda t: (t[0] + t[1], t[0])):
    x, y = pos(c, f)
    es_arreglo = (c, f) in arreglos
    losas.append(caja(x, y, 0, LADO, LADO, ALTO + (0.25 if es_arreglo else 0), **(ARREGLO if es_arreglo else PR)))
    if es_arreglo or (c, f) in nombrados:
        # La marca: la misma muesca en el arreglo y en el PR que nombra
        z = ALTO + (0.25 if es_arreglo else 0)
        m = [p(x + 0.25, y + 0.25, z), p(x + 0.75, y + 0.25, z), p(x + 0.75, y + 0.75, z), p(x + 0.25, y + 0.75, z)]
        losas.append(poly(m, fill=PAPEL if es_arreglo else VERDE))

# Hilos verdes de la cuenta buena: un arco por arreglo, hasta el PR que nombra
buenos = []
for (c, f), (tc, tf) in arreglos.items():
    a, b = centro(c, f, ALTO + 0.25), centro(tc, tf, ALTO)
    mx, my = (a[0] + b[0]) / 2, min(a[1], b[1]) - 120
    buenos.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{mx:.1f},{my:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" '
                  f'stroke="{VERDE}" stroke-width="6" stroke-linecap="round"/>')
    buenos.append(f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="9" fill="{VERDE}" stroke="{PAPEL}" stroke-width="3"/>')

escena = '\n'.join(out + losas + falsos + buenos)
print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <pattern id="trama-verde" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
    <circle cx="4.5" cy="4.5" r="2.6" fill="{VERDE}"/></pattern>
  <pattern id="trama-gris" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)">
    <circle cx="4" cy="4" r="1.9" fill="{GRIS}"/></pattern>
  <filter id="grano" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="r"/>
    <feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.3 1.5" result="m"/>
    <feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="{PAPEL}"/>
<g filter="url(#grano)" opacity=".35" transform="translate(5 3)">{escena}</g>
<g filter="url(#grano)">{escena}</g>
</svg>''')
