"""Portada de «¿Uno o varios agentes?»: risografía isométrica de dos tintas, hecha con código.

Un agente grande en su mesa, rodeado del trabajo que hace él solo, ocupa unos dos tercios de la escena: es lo que pasa casi
siempre. A la derecha, unidos por caminos de puntos cortos, tres encargos pequeños: leer (un libro abierto), verificar (una
lupa con su marca) e implementar (una ventana de código y sus bloques).
En la tarjeta de /blog/ la etiqueta de la serie tapa la esquina superior izquierda: la cabeza del agente
queda por debajo de y = 230.
Uso: python scripts/portadas/uno-o-varios.py > portada.svg
Se rasteriza a 1600×900 con Chrome sin ventana y se pasa a WebP (ver docs/blog/PLANTILLA.md).
"""
import math

W, H = 1600, 900
PAPEL, VERDE, GRIS = '#1b1d1c', '#3fcf8e', '#edefee'
C, SN = math.cos(math.radians(30)), math.sin(math.radians(30))


def poly(pts, **a):
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<polygon points="{d}" {attrs}/>'


lleno, claro, papel = dict(fill=VERDE), dict(fill=GRIS), dict(fill=PAPEL)
trama, gris_t = dict(fill='url(#trama-verde)'), dict(fill='url(#trama-gris)')


def borde(color, ancho=3):
    return dict(fill=PAPEL, stroke=color, stroke_width=ancho, stroke_linejoin='round')


HOJAS = dict(arriba=claro, izq=gris_t, der=borde(GRIS, 2))
BLOQUE = dict(arriba=lleno, izq=trama, der=borde(VERDE, 2.5))
CAJA = dict(arriba=claro, izq=gris_t, der=borde(GRIS, 2.5))


class Iso:
    """Una zona de la escena con su propio origen y su propia escala: así el agente es grande y los encargos, pequeños."""

    def __init__(self, ox, oy, s):
        self.ox, self.oy, self.s = ox, oy, s

    def p(self, x, y, z=0):
        return (self.ox + (x - y) * C * self.s, self.oy + (x + y) * SN * self.s - z * self.s)

    def caja(self, x, y, z, dx, dy, dz, arriba, izq, der):
        p = self.p
        t = [p(x, y, z + dz), p(x + dx, y, z + dz), p(x + dx, y + dy, z + dz), p(x, y + dy, z + dz)]
        l = [p(x, y + dy, z), p(x + dx, y + dy, z), p(x + dx, y + dy, z + dz), p(x, y + dy, z + dz)]
        r = [p(x + dx, y, z), p(x + dx, y + dy, z), p(x + dx, y + dy, z + dz), p(x + dx, y, z + dz)]
        return poly(l, **papel) + poly(r, **papel) + poly(l, **izq) + poly(r, **der) + poly(t, **arriba)

    def cara_izq(self, x, y, z, dx, dz, **a):
        """Rectángulo pegado a una cara izquierda (plano y constante)."""
        p = self.p
        return poly([p(x, y, z), p(x + dx, y, z), p(x + dx, y, z + dz), p(x, y, z + dz)], **a)


def agente(cx, base, alto):
    """Figura del blog (cápsula y cabeza), con la mitad en trama para que tenga cuerpo a tamaño grande."""
    r, cab = alto * .185, alto * .165
    cuerpo = alto * .63
    y0 = base - cuerpo
    forma = f'x="{cx - r:.1f}" y="{y0:.1f}" width="{2 * r:.1f}" height="{cuerpo:.1f}" rx="{r:.1f}"'
    cy = y0 - cab * .82
    g = alto * .013
    return (f'<clipPath id="lado"><rect x="{cx + r * .15:.1f}" y="0" width="{2 * r:.1f}" height="{H}"/></clipPath>'
            f'<rect {forma} fill="{VERDE}" stroke="{PAPEL}" stroke-width="{2 * g:.1f}"/>'
            f'<rect {forma} fill="url(#sombra)" clip-path="url(#lado)"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{cab:.1f}" fill="{VERDE}" stroke="{PAPEL}" stroke-width="{2 * g:.1f}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{cab - g:.1f}" fill="url(#sombra)" clip-path="url(#lado)"/>')


def camino(a, b, comba):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + comba
    return (f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{mx:.1f},{my:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{VERDE}" '
            f'stroke-width="9" stroke-linecap="round" stroke-dasharray="0 21"/>')


# --- El agente principal: plataforma, mesa y todo su trabajo -------------------------------------------------------
G = Iso(560, 270, 70)
principal = [G.caja(0, 0, -.7, 9, 9, .7, claro, gris_t, borde(GRIS, 3))]


def pila(z, x, y, n, ancho=1.25, alto=.27, hueco=.07):
    return [z.caja(x, y, k * (alto + hueco), ancho, ancho, alto, **HOJAS) for k in range(n)]


# Detrás: lo que ya ha leído
principal += pila(G, .7, 3.6, 5) + pila(G, .7, 5.3, 8) + pila(G, .7, 7.0, 4)
# La persona
principal.append(agente(*G.p(3.5, 4.0), 328))
# La mesa, con papeles, portátil y piezas
principal.append(G.caja(4.5, 1.0, 0, 2.1, 6.9, 1.5, lleno, trama, borde(VERDE, 3)))
principal += [G.caja(4.95, 1.4, 1.5 + k * .31, 1.2, 1.2, .25, **HOJAS) for k in range(3)]
principal.append(G.caja(4.7, 3.3, 1.5, 1.1, 1.9, .1, claro, gris_t, borde(GRIS, 2)))
principal.append(G.caja(5.8, 3.3, 1.5, .12, 1.9, 1.2, claro, claro, borde(GRIS, 3)))
for y, z in ((5.75, 1.5), (6.8, 1.5), (6.8, 2.4)):
    principal.append(G.caja(5.1, y, z, .9, .9, .9, **CAJA))
# Delante: lo terminado
for x, y, z in ((7.3, .7, 0), (7.3, 2.1, 0), (7.3, 3.5, 0), (7.3, 4.9, 0), (7.3, 6.3, 0)):
    principal.append(G.caja(x, y, z, 1.15, 1.15, 1.15, **(BLOQUE if round(y * 10) % 28 == 7 else CAJA)))


# --- Los tres encargos ----------------------------------------------------------------------------------------------
def base(cx, cy):
    z = Iso(cx, cy - 2.1 * 36, 36)
    return z, z.caja(0, 0, -.45, 4.2, 4.2, .45, borde(GRIS, 3), gris_t, borde(GRIS, 3))


def libro(cx, cy):
    """Libro abierto, de pie, con el lomo hacia quien mira."""
    a, sube, h = 92, 40, 104
    out = [f'<path d="M{cx},{cy + 12} l{-a - 12},{-sube - 4} v{-h} l{a + 12},{sube + 4} l{a + 12},{-sube - 4} v{h} z" fill="{VERDE}" stroke="{PAPEL}" stroke-width="5" stroke-linejoin="round"/>']
    for sg in (-1, 1):
        out.append(f'<path d="M{cx},{cy} L{cx + sg * a},{cy - sube} V{cy - sube - h} L{cx},{cy - h} Z" fill="{GRIS}" stroke="{PAPEL}" stroke-width="5" stroke-linejoin="round"/>')
        for k in range(3):
            y = cy - h + 28 + k * 25
            x1, x2 = 18, (74, 74, 52)[k]
            out.append(f'<line x1="{cx + sg * x1}" y1="{y - x1 * sube / a:.1f}" x2="{cx + sg * x2}" y2="{y - x2 * sube / a:.1f}" stroke="{PAPEL}" stroke-width="8"/>')
    return ''.join(out)


def lupa(cx, cy, r=64):
    k = r * .72
    return (f'<line x1="{cx + k}" y1="{cy + k}" x2="{cx + k + 54}" y2="{cy + k + 54}" stroke="{PAPEL}" stroke-width="38" stroke-linecap="round"/>'
            f'<line x1="{cx + k}" y1="{cy + k}" x2="{cx + k + 54}" y2="{cy + k + 54}" stroke="{GRIS}" stroke-width="27" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPEL}" stroke="{PAPEL}" stroke-width="30"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPEL}" stroke="{GRIS}" stroke-width="18"/>'
            f'<path d="M{cx - 31},{cy + 2} l23,24 l40,-48" fill="none" stroke="{VERDE}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>')


def codigo(z):
    """Ventana de código apaisada (barra de título y líneas con sangría, sin letras) y dos bloques a su lado."""
    ancho, alto, y = 5.0, 3.9, 1.2
    out = [z.caja(-.6, y - .35, 0, ancho, .35, alto, claro, borde(GRIS, 5), claro),
           z.cara_izq(-.6, y, alto - .75, ancho, .75, **claro)]
    for k in range(3):
        out.append(z.cara_izq(-.25 + k * .55, y, alto - .52, .32, .3, **papel))
    for sangria, largo, zz, color in ((.4, 1.9, 2.4, VERDE), (1.2, 2.7, 1.72, GRIS), (1.2, 1.7, 1.04, VERDE), (.4, 1.2, .36, GRIS)):
        out.append(z.cara_izq(-.6 + sangria, y, zz, largo, .4, fill=color))
    out += [z.caja(2.55, 2.5, 0, 1.25, 1.25, 1.25, **BLOQUE), z.caja(.55, 2.6, 0, 1.25, 1.25, 1.25, **CAJA)]
    return ''.join(out)


L, V, I = (1240, 210), (1420, 480), (1240, 775)
zl, bl = base(*L)
zv, bv = base(*V)
zi, bi = base(*I)
encargos = [bl, libro(L[0], L[1] + 18), bv, lupa(V[0] - 14, V[1] - 72), bi, codigo(zi)]
caminos = [camino(G.p(9, 3.2, -.2), (L[0] - 70, L[1] + 60), 0),
           camino(G.p(9, .2, -.2), (V[0] - 150, V[1] + 8), 0),
           camino(G.p(9, 4.5, -.2), (I[0] - 140, I[1] + 10), 0)]

# Suelo de puntos
suelo = []
F = Iso(800, 450, 36)
for i in range(-34, 35):
    for j in range(-34, 35):
        x, y = F.p(i, j)
        if 0 < x < W and 0 < y < H:
            suelo.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{GRIS}" opacity=".12"/>')

escena = '\n'.join(suelo + caminos + principal + encargos)
print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <pattern id="trama-verde" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
    <circle cx="6" cy="6" r="3.5" fill="{VERDE}"/></pattern>
  <pattern id="trama-gris" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)">
    <circle cx="6" cy="6" r="3" fill="{GRIS}"/></pattern>
  <pattern id="sombra" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
    <circle cx="6" cy="6" r="3.1" fill="{PAPEL}"/></pattern>
  <filter id="grano" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="3" result="r"/>
    <feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -.28 1.08" result="m"/>
    <feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="{PAPEL}"/>
<g filter="url(#grano)">{escena}</g>
</svg>''')
