"""Portada de «10 millones de usuarios no es una métrica de carga»: risografía isométrica de dos tintas, hecha con código.

Una multitud gris, quieta, ocupa casi toda la escena (los registrados). Solo unas pocas figuras, en verde, van por un
camino de puntos hacia el único servidor (la carga).
Uso: python scripts/portadas/diez-millones.py > portada.svg
Se rasteriza a 1600×900 con Chrome sin ventana y se pasa a WebP (ver docs/blog/PLANTILLA.md).
"""
import math
import random

W, H = 1600, 900
PAPEL, VERDE, GRIS = '#1b1d1c', '#3fcf8e', '#edefee'
C, SN = math.cos(math.radians(30)), math.sin(math.radians(30))
random.seed(10)


def iso(x, y, z=0, ox=1230, oy=400, s=58):
    return ox + (x - y) * C * s, oy + (x + y) * SN * s - z * s


def poly(pts, fill, borde=None, ancho=3):
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    linea = f' stroke="{borde}" stroke-width="{ancho}" stroke-linejoin="round"' if borde else ''
    return f'<polygon points="{d}" fill="{fill}"{linea}/>'


def caja(x, y, z, dx, dy, dz, arriba, izq, der, borde):
    t = [iso(x, y, z + dz), iso(x + dx, y, z + dz), iso(x + dx, y + dy, z + dz), iso(x, y + dy, z + dz)]
    i = [iso(x, y + dy, z), iso(x + dx, y + dy, z), iso(x + dx, y + dy, z + dz), iso(x, y + dy, z + dz)]
    d = [iso(x + dx, y, z), iso(x + dx, y + dy, z), iso(x + dx, y + dy, z + dz), iso(x + dx, y, z + dz)]
    return poly(i, PAPEL) + poly(i, izq) + poly(d, PAPEL, borde) + (poly(d, der) if der else '') + poly(t, arriba)


def figura(cx, base, alto, color, trama):
    """La figura del blog: cápsula y cabeza."""
    r, cab, cuerpo = alto * .185, alto * .165, alto * .63
    y = base - cuerpo
    forma = f'x="{cx - r:.1f}" y="{y:.1f}" width="{2 * r:.1f}" height="{cuerpo:.1f}" rx="{r:.1f}"'
    cabeza = f'cx="{cx:.1f}" cy="{y - cab * .82:.1f}" r="{cab:.1f}"'
    return (f'<rect {forma} fill="{PAPEL}" stroke="{PAPEL}" stroke-width="5"/><rect {forma} fill="{trama}"/>'
            f'<circle {cabeza} fill="{color}" stroke="{PAPEL}" stroke-width="2.5"/>')


# El servidor: una plataforma y tres bandejas
servidor = [caja(-2.1, -2.1, -.5, 4.2, 4.2, .5, GRIS, 'url(#gris)', None, GRIS)]
for k in range(3):
    z = k * 1.35
    servidor.append(caja(-1.3, -1.3, z, 2.6, 2.6, 1.15, VERDE, 'url(#verde)', None, VERDE))
    for j in range(3):
        a, b = -.95 + j * .5, z + .45
        servidor.append(poly([iso(a, 1.3, b), iso(a + .3, 1.3, b), iso(a + .3, 1.3, b + .3), iso(a, 1.3, b + .3)], PAPEL))

# El camino: recto sobre el suelo isométrico, de la multitud a la plataforma
def suelo_iso(x, y):
    return iso(x, y, -.5)


A, B = suelo_iso(0, 13.2), suelo_iso(0, 2.5)
camino = (f'<path d="M{A[0]:.1f},{A[1]:.1f} L{B[0]:.1f},{B[1]:.1f}" stroke="{VERDE}" stroke-width="10" '
          'stroke-linecap="round" stroke-dasharray="0 23"/>')
activos = [(*suelo_iso(0, y), 112, True) for y in (4.2, 7.2, 10.2)]

# La multitud: una cuadrícula isométrica que deja libres el camino y el servidor
quietos = []
for i in range(-14, 10):
    for j in range(-6, 24):
        gx, gy = i * 1.12, j * 1.12
        if abs(gx) < 1.5 or gy < 3.4 + abs(gx) * .12:
            continue
        x, y = suelo_iso(gx + random.uniform(-.1, .1), gy + random.uniform(-.1, .1))
        if -40 < x < W + 40 and 130 < y < H + 90:
            quietos.append((x, y, 78, False))

gente = ''.join(figura(x, y, a, VERDE if v else GRIS, VERDE if v else 'url(#gris)')
                for x, y, a, v in sorted(quietos + activos, key=lambda p: p[1]))
suelo = ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{GRIS}" opacity=".14"/>'
                for y in range(10, H, 36) for x in range(10 + (y // 36 % 2) * 31, W, 62))

print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <pattern id="verde" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
    <circle cx="6" cy="6" r="3.5" fill="{VERDE}"/></pattern>
  <pattern id="gris" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)">
    <circle cx="4" cy="4" r="2.1" fill="{GRIS}"/></pattern>
  <filter id="grano" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="3" result="r"/>
    <feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -.28 1.08" result="m"/>
    <feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="{PAPEL}"/>
<g filter="url(#grano)">{suelo}{camino}{''.join(servidor)}{gente}</g>
</svg>''')
