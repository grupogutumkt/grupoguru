"""Genera el fondo del mapa de oficinas (estilo «mapa oscuro» ilustrado, sin servicios externos):
calles, manzanas y el Blvd. Gustavo Díaz Ordaz. El pin animado y la dirección se ponen encima con HTML/CSS
(shortcode [lvw_mapa_oficinas]), así la tarjeta siempre carga, también donde los iframes de Google se bloquean.

Uso:  python3 mapa_oficinas.py   → tema/level-wireless/assets/img/mapa-oficinas-level-wireless-tijuana.jpg
"""
import json
import math
import os
import random
import subprocess
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, "..", "tema", "level-wireless", "assets", "img", "mapa-oficinas-level-wireless-tijuana.jpg")
W, H = 1400, 920
CX, CY = W * .5, H * .5  # ubicación de la oficina (el pin del HTML va al centro)


def build_svg():
    rnd = random.Random(12)
    ang = math.radians(-14)  # retícula ligeramente girada, como las colonias de Tijuana
    ca, sa = math.cos(ang), math.sin(ang)

    def rot(x, y):
        x, y = x - CX, y - CY
        return CX + x * ca - y * sa, CY + x * sa + y * ca

    # Retícula irregular de calles
    xs, x = [], -500
    while x < W + 500:
        xs.append(x); x += rnd.randint(58, 92)
    ys, y = [], -500
    while y < H + 500:
        ys.append(y); y += rnd.randint(40, 62)

    manzanas = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            g = 4.5
            x0, x1, y0, y1 = xs[i] + g, xs[i + 1] - g, ys[j] + g, ys[j + 1] - g
            pts = [rot(x0, y0), rot(x1, y0), rot(x1, y1), rot(x0, y1)]
            r = rnd.random()
            fill = "#121c30" if r < .03 else ("#0e1a17" if r < .05 else "#10151e")  # alguna manzana «parque»
            manzanas.append('<polygon points="%s" fill="%s"/>' % (" ".join("%.1f,%.1f" % p for p in pts), fill))

    calles, avenidas = [], []
    for k, x in enumerate(xs):
        a, b = rot(x, -500), rot(x, H + 500)
        (avenidas if k % 6 == 3 else calles).append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (*a, *b))
    for k, y in enumerate(ys):
        a, b = rot(-500, y), rot(W + 500, y)
        (avenidas if k % 7 == 4 else calles).append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (*a, *b))

    # Bulevar principal en diagonal que pasa junto a la oficina
    bx0, by0, bx1, by1 = -100, H * .98, W + 100, H * .12
    # Avenida secundaria curva
    av = "M-50,%.0f C%.0f,%.0f %.0f,%.0f %.0f,-50" % (H * .30, W * .35, H * .42, W * .62, H * .05, W * .80)

    estrellas = ""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <radialGradient id="luz" cx="50%" cy="50%" r="55%"><stop offset="0" stop-color="#1f6bff" stop-opacity=".16"/><stop offset="1" stop-color="#1f6bff" stop-opacity="0"/></radialGradient>
  <radialGradient id="vin" cx="50%" cy="50%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>
  <filter id="glow" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <path id="blvd" d="M{bx0},{by0} L{bx1},{by1}"/>
</defs>
<rect width="{W}" height="{H}" fill="#0b0f16"/>
<g>{manzanas}</g>
<g stroke="#171e2a" stroke-width="4">{calles}</g>\n<g stroke="#1c2536" stroke-width="11">{avenidas}</g>
<path d="{av}" fill="none" stroke="#1e2a3d" stroke-width="16" stroke-linecap="round"/>
<path d="{av}" fill="none" stroke="#2a3a55" stroke-width="2" stroke-dasharray="14 12"/>
<use href="#blvd" stroke="#1d2b44" stroke-width="34" stroke-linecap="round"/>
<use href="#blvd" stroke="#3b8bff" stroke-opacity=".75" stroke-width="3" filter="url(#glow)"/>
<text font-family="Montserrat, sans-serif" font-size="17" font-weight="600" letter-spacing="3" fill="#8fa3c4" dy="-26">
  <textPath href="#blvd" startOffset="12%">BLVD. GUSTAVO DÍAZ ORDAZ</textPath></text>
<text font-family="Montserrat, sans-serif" font-size="17" font-weight="600" letter-spacing="3" fill="#8fa3c4" dy="-26">
  <textPath href="#blvd" startOffset="68%">BLVD. GUSTAVO DÍAZ ORDAZ</textPath></text>
<text x="{fx}" y="{fy}" font-family="Montserrat, sans-serif" font-size="15" font-weight="600" letter-spacing="4" fill="#5d6b82">FRACC. EL PARAÍSO</text>
<rect width="{W}" height="{H}" fill="url(#luz)"/>
<rect width="{W}" height="{H}" fill="url(#vin)"/>
{estrellas}
</svg>""".format(W=W, H=H, manzanas="".join(manzanas), calles="".join(calles), avenidas="".join(avenidas), av=av,
                 bx0=bx0, by0="%.0f" % by0, bx1=bx1, by1="%.0f" % by1, fx="%.0f" % (W * .60), fy="%.0f" % (H * .80),
                 estrellas=estrellas)


def main():
    svg = build_svg()
    page = ("<!doctype html><html><head><link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Montserrat:wght@600&display=block'>"
            "<style>html,body{margin:0;background:#0b0f16}</style></head><body>%s</body></html>" % svg)
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "mapa.html")
    open(src, "w", encoding="utf-8").write(page)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage({viewport:{width:%d,height:%d}});await p.goto('file://%s',{waitUntil:'networkidle'});"
          "await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:%s,type:'jpeg',quality:86});await b.close();})();"
          % (W, H, src, json.dumps(os.path.abspath(SALIDA))))
    subprocess.run(["node", "-e", js], check=True, cwd=tmp)
    print("OK", os.path.relpath(SALIDA))


if __name__ == "__main__":
    main()
