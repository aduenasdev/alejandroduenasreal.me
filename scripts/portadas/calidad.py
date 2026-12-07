"""Portada de «La calidad no la pone el bucle»: risografía isométrica de dos tintas, hecha con código.

El bucle del agente en el centro; alrededor, tres murallas (las capas del arnés) con una puerta cada una, y el trabajo
saliendo por ellas. Uso: python scripts/portadas/calidad.py > portada.svg
Se rasteriza a 1600×900 con Chrome sin ventana y se pasa a WebP (ver docs/blog/PLANTILLA.md).
"""
import math, random

W, H = 1600, 900
PAPEL, VERDE, GRIS = '#1b1d1c', '#3fcf8e', '#edefee'
S = 36
OX, OY = 800, 430
C, SN = math.cos(math.radians(30)), math.sin(math.radians(30))
random.seed(11)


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
out = []

# Suelo de puntos
for i in range(-16, 17):
    for j in range(-16, 17):
        x, y = p(i, j)
        if 0 < x < W and 0 < y < H:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{GRIS}" opacity=".12"/>')


def muralla(r, alto, estilo, puerta):
    """Cuadrado de lado 2r alrededor del centro, hecho de bloques; deja un hueco de dos bloques en el lado de delante."""
    bloques = []
    for k in range(-r, r):
        bloques += [(k, -r), (r - 1, k), (k, r - 1), (-r, k)]
    piezas = []
    for (x, y) in sorted(set(bloques), key=lambda b: (b[0] + b[1], b[0])):
        if y == r - 1 and puerta <= x < puerta + 2:
            continue
        piezas.append(caja(x, y, 0, 1, 1, alto, **estilo))
    return piezas


# Las tres capas, de fuera adentro, dibujadas de atrás adelante dentro de cada una
capas = [
    (8, 0.7, dict(arriba=dict(fill=GRIS), izq=gris_t, der=dict(fill=PAPEL, stroke=GRIS, stroke_width='2')), 2),
    (6, 1.1, dict(arriba=lleno, izq=trama, der=gris_t), -1),
    (4, 1.5, dict(arriba=dict(fill=GRIS), izq=trama, der=lleno), 1),
]
# El bucle: un anillo de puntos en el suelo, en el centro
anillo = []
for k in range(36):
    a = 2 * math.pi * k / 36
    x, y = p(1.9 * math.cos(a), 1.9 * math.sin(a))
    anillo.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 if k % 3 else 8}" fill="{VERDE}"/>')
# Flecha del sentido del bucle
fa, fb = p(1.9 * math.cos(0.4), 1.9 * math.sin(0.4)), p(1.9 * math.cos(0.9), 1.9 * math.sin(0.9))


def figura(x, y, escala, color):
    cx, cy = p(x, y)
    s = escala
    return (f'<rect x="{cx - 13 * s:.1f}" y="{cy - 62 * s:.1f}" width="{26 * s:.1f}" height="{46 * s:.1f}" rx="{13 * s:.1f}" fill="{color}" stroke="{PAPEL}" stroke-width="4"/>'
            f'<circle cx="{cx:.1f}" cy="{cy - 76 * s:.1f}" r="{12 * s:.1f}" fill="{color}" stroke="{PAPEL}" stroke-width="4"/>')


def hoja(x, y, z, giro):
    cx, cy = p(x, y, z)
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({giro})">'
            f'<polygon points="-26,-17 26,-17 26,17 -26,17" fill="{GRIS}"/>'
            f'<polygon points="10,-17 26,-17 26,-1" fill="{VERDE}"/>'
            f'<line x1="-16" y1="-4" x2="12" y2="-4" stroke="{PAPEL}" stroke-width="3.5"/>'
            f'<line x1="-16" y1="6" x2="4" y2="6" stroke="{PAPEL}" stroke-width="3.5"/></g>')


# Orden de pintado: capas de atrás (mitad trasera) antes que el centro y la mitad delantera después
for r, alto, estilo, puerta in capas:
    piezas = muralla(r, alto, estilo, puerta)
    out.append(''.join(piezas[: len(piezas) // 2]))
out += anillo
out.append(f'<line x1="{fa[0]:.1f}" y1="{fa[1]:.1f}" x2="{fb[0]:.1f}" y2="{fb[1]:.1f}" stroke="{GRIS}" stroke-width="5" stroke-linecap="round"/>')
out.append(figura(-0.6, -0.4, 1.0, GRIS))
out.append(hoja(0.6, 0.6, 1.1, -10))
for r, alto, estilo, puerta in reversed(capas):
    piezas = muralla(r, alto, estilo, puerta)
    out.append(''.join(piezas[len(piezas) // 2:]))

# El camino del trabajo hacia fuera, por las tres puertas
pts = [p(0.8, 1.2, 0.3), p(1.9, 4.2, 0.3), p(0.0, 6.2, 0.3), p(2.9, 8.4, 0.3), p(5.5, 11.0, 0.3)]
d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
out.append(f'<path d="{d}" fill="none" stroke="{VERDE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="0 20"/>')
out.append(hoja(5.6, 11.2, 0.6, 8))

escena = '\n'.join(out)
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
