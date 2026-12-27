"""Portada de «¿Uno o varios agentes?»: risografía isométrica de dos tintas, hecha con código.

Una plataforma grande con una persona en su mesa (la conversación principal) y tres pequeñas a las que salen encargos y de
las que vuelve un informe: leer (pilas de papel), verificar (un arco de control) e implementar (bloques a medio montar).
Uso: python scripts/portadas/uno-o-varios.py > portada.svg
Se rasteriza a 1600×900 con Chrome sin ventana y se pasa a WebP (ver docs/blog/PLANTILLA.md).
"""
import math

W, H = 1600, 900
PAPEL, VERDE, GRIS = '#1b1d1c', '#3fcf8e', '#edefee'
S = 36
OX, OY = 800, 450
C, SN = math.cos(math.radians(30)), math.sin(math.radians(30))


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
    base = dict(fill=PAPEL)
    return poly(l, **base) + poly(r, **base) + poly(l, **izq) + poly(r, **der) + poly(t, **arriba)


def figura(x, y, z, s, color):
    cx, cy = p(x, y, z)
    return (f'<rect x="{cx - 13 * s:.1f}" y="{cy - 48 * s:.1f}" width="{26 * s:.1f}" height="{48 * s:.1f}" rx="{13 * s:.1f}" fill="{color}" stroke="{PAPEL}" stroke-width="4"/>'
            f'<circle cx="{cx:.1f}" cy="{cy - 62 * s:.1f}" r="{12 * s:.1f}" fill="{color}" stroke="{PAPEL}" stroke-width="4"/>')


def hoja(cx, cy, giro):
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({giro})">'
            f'<rect x="-31" y="-22" width="62" height="44" fill="{PAPEL}"/>'
            f'<polygon points="-26,-17 26,-17 26,17 -26,17" fill="{GRIS}"/>'
            f'<polygon points="10,-17 26,-17 26,-1" fill="{VERDE}"/>'
            f'<line x1="-16" y1="-4" x2="12" y2="-4" stroke="{PAPEL}" stroke-width="3.5"/>'
            f'<line x1="-16" y1="6" x2="4" y2="6" stroke="{PAPEL}" stroke-width="3.5"/></g>')


lleno, claro = dict(fill=VERDE), dict(fill=GRIS)
trama, gris_t = dict(fill='url(#trama-verde)'), dict(fill='url(#trama-gris)')
linea = dict(fill=PAPEL, stroke=GRIS, stroke_width='2.5')
PAPELES = dict(arriba=claro, izq=gris_t, der=dict(fill=PAPEL, stroke=GRIS, stroke_width='2'))
BLOQUE = dict(arriba=lleno, izq=trama, der=gris_t)
out = []

# Suelo de puntos
for i in range(-34, 35):
    for j in range(-34, 35):
        x, y = p(i, j)
        if 0 < x < W and 0 < y < H:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{GRIS}" opacity=".12"/>')


def ida_y_vuelta(a, b, comba, t_hoja, giro):
    """Camino de puntos entre dos plataformas, con el informe que vuelve por él."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + comba
    t = t_hoja
    hx = (1 - t) ** 2 * a[0] + 2 * t * (1 - t) * mx + t * t * b[0]
    hy = (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * my + t * t * b[1]
    return (f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{mx:.1f},{my:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{VERDE}" '
            f'stroke-width="7" stroke-linecap="round" stroke-dasharray="0 19"/>' + hoja(hx, hy, giro))


# La conversación principal: plataforma grande, mesa y persona
GX, GY = -11, 0
principal = [caja(GX, GY - 1, 0, 9, 9, .8, claro, gris_t, linea),
             caja(GX + 1.2, GY + .3, .8, 1.5, 1.5, 1.5, **PAPELES), caja(GX + 1.2, GY + 2.2, .8, 1.5, 1.5, .9, **PAPELES),
             figura(GX + 3.4, GY + 3.0, .8, 1.5, VERDE),
             caja(GX + 4.6, GY + 1.6, .8, 2.2, 3.8, 1.3, lleno, trama, dict(fill=PAPEL, stroke=VERDE, stroke_width='2.5')),
             caja(GX + 5.2, GY + 2.3, 2.1, .25, 2.2, 1.3, claro, claro, gris_t)]


def plataforma(x, y):
    return caja(x, y, 0, 4.6, 4.6, .45, dict(fill=PAPEL, stroke=GRIS, stroke_width='3'), gris_t, linea)


# Leer: pilas de papel
LX, LY = -1.5, -13
leer = [plataforma(LX, LY)]
for dx, dy, n in ((.5, .5, 9), (2.0, .4, 6), (.5, 2.1, 5)):
    leer += [caja(LX + dx, LY + dy, .45 + k * .24, 1.2, 1.2, .2, **PAPELES) for k in range(n)]
leer.append(figura(LX + 3.2, LY + 3.0, .45, .95, VERDE))

# Verificar: un arco de control con una pieza que pasa por debajo
VX, VY = 6.5, -9.5
verificar = [plataforma(VX, VY), caja(VX + 1.9, VY + .5, .45, .5, .5, 2.9, **BLOQUE),
             caja(VX + 1.6, VY + 1.75, .45, 1.1, 1.1, 1.1, claro, gris_t, PAPELES['der']),
             caja(VX + 1.9, VY + 3.6, .45, .5, .5, 2.9, **BLOQUE), caja(VX + 1.9, VY + .5, 3.35, .5, 3.6, .5, **BLOQUE),
             figura(VX + 3.8, VY + 3.0, .45, .95, VERDE)]

# Implementar: bloques a medio montar
IX, IY = 7.5, 1.0
implementar = [plataforma(IX, IY)]
for bx in range(3):
    for by in range(3):
        for bz in range((3, 2, 1)[bx] if by < 2 else (2, 1, 0)[bx]):
            e = BLOQUE if (bx + by + bz) % 2 else dict(arriba=claro, izq=gris_t, der=PAPELES['der'])
            implementar.append(caja(IX + .4 + bx, IY + .4 + by, .45 + bz, 1, 1, 1, **e))
implementar.append(figura(IX + 3.7, IY + 3.6, .45, .95, VERDE))

salida = p(GX + 9.3, GY + 3.5, .4)
caminos = [ida_y_vuelta(p(GX + 8, GY - 1.4, .4), p(LX - .3, LY + 3.2, .2), -60, .5, -14),
           ida_y_vuelta(salida, p(VX - .4, VY + 3.2, .2), 0, .52, -6),
           ida_y_vuelta(p(GX + 8.6, GY + 7, .3), p(IX - .4, IY + 3.4, .2), 50, .5, 8)]
escena = '\n'.join(out + caminos + leer + verificar + principal + implementar)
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
<g filter="url(#grano)">{escena}</g>
</svg>''')
