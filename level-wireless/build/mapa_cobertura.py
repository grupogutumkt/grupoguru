"""Genera la ilustración «Desde Tijuana para toda la República»:
mapa de México de noche con enlaces de red que salen de Tijuana hacia las principales ciudades.

Datos del contorno: Natural Earth 1:50m (dominio público), recortados en datos/mexico-region.geojson.
Uso:  python3 mapa_cobertura.py   → tema/level-wireless/assets/img/cobertura-nacional-desde-tijuana.jpg
"""
import json
import math
import os
import random

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, "..", "tema", "level-wireless", "assets", "img", "cobertura-nacional-desde-tijuana.jpg")
W, H = 1600, 1200

# Encuadre (lon/lat) y proyección equirectangular corregida por coseno
LON0, LON1, LAT0, LAT1 = -121.8, -83.4, 11.4, 35.6
K = math.cos(math.radians(23.5))
SX = W / ((LON1 - LON0) * K)
SY = H / (LAT1 - LAT0)
S = min(SX, SY)
OX = (W - (LON1 - LON0) * K * S) / 2
OY = (H - (LAT1 - LAT0) * S) / 2


def P(lon, lat):
    return OX + (lon - LON0) * K * S, OY + (LAT1 - lat) * S


TIJUANA = (-117.04, 32.52)
# Tijuana → nodos regionales → ciudades cercanas
NODOS = {
    "Hermosillo": (-110.96, 29.07), "Chihuahua": (-106.09, 28.63), "Monterrey": (-100.31, 25.69),
    "Culiacán": (-107.39, 24.80), "Guadalajara": (-103.35, 20.66), "Ciudad de México": (-99.13, 19.43),
    "Mérida": (-89.62, 20.97), "La Paz": (-110.31, 24.14),
}
RAMAS = {
    "Tijuana": [(-115.45, 32.62), (-116.60, 31.87)],
    "Chihuahua": [(-106.42, 31.69), (-103.41, 25.54)],
    "Monterrey": [(-101.0, 25.42), (-97.86, 22.25), (-97.50, 25.87)],
    "Guadalajara": [(-101.68, 21.12), (-104.89, 21.50), (-105.23, 20.65)],
    "Ciudad de México": [(-100.39, 20.59), (-98.20, 19.04), (-96.13, 19.17), (-96.72, 17.07), (-99.88, 16.85), (-100.98, 22.15)],
    "Mérida": [(-86.85, 21.16), (-92.93, 17.99), (-93.12, 16.75)],
    "Culiacán": [(-106.41, 23.23)],
}
CIUDADES = [(n, lon, lat) for n, (lon, lat) in NODOS.items()]


def ring_path(ring):
    pts = [P(x, y) for x, y in ring]
    return "M" + "L".join("%.1f,%.1f" % p for p in pts) + "Z"


def geom_path(g):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    out = []
    for poly in polys:
        for ring in poly:
            xs = [x for x, _ in ring]
            ys = [y for _, y in ring]
            if max(xs) < LON0 - 5 or min(xs) > LON1 + 5 or max(ys) < LAT0 - 5 or min(ys) > LAT1 + 5:
                continue
            out.append(ring_path(ring))
    return "".join(out)


def build_svg():
    geo = json.load(open(os.path.join(AQUI, "datos", "mexico-region.geojson"), encoding="utf-8"))
    mx = "".join(geom_path(f["geometry"]) for f in geo["features"] if f["properties"]["name"] == "Mexico")
    otros = "".join(geom_path(f["geometry"]) for f in geo["features"] if f["properties"]["name"] != "Mexico")

    tx, ty = P(*TIJUANA)
    arcos, ramas, puntos = [], [], []

    def curva(x0, y0, x, y, f):
        dx, dy = x - x0, y - y0
        return x0 + dx * .5 + dy * f, y0 + dy * .5 - dx * f

    for _, lon, lat in CIUDADES:
        x, y = P(lon, lat)
        cx, cy = curva(tx, ty, x, y, .16)
        arcos.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f"/>' % (tx, ty, cx, cy, x, y))
        puntos.append('<circle cx="%.1f" cy="%.1f" r="20" fill="#3b8bff" opacity=".18"/>'
                      '<circle cx="%.1f" cy="%.1f" r="12" fill="none" stroke="#7fb2ff" stroke-opacity=".55" stroke-width="1.5"/>'
                      '<circle cx="%.1f" cy="%.1f" r="5.5" fill="#ffffff" filter="url(#glowS)"/>' % (x, y, x, y, x, y))
    for nodo, hijos in RAMAS.items():
        x0, y0 = P(*(TIJUANA if nodo == "Tijuana" else NODOS[nodo]))
        for lon, lat in hijos:
            x, y = P(lon, lat)
            cx, cy = curva(x0, y0, x, y, .18)
            ramas.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f"/>' % (x0, y0, cx, cy, x, y))
            puntos.append('<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="#5d9dff" stroke-opacity=".5" stroke-width="1.2"/>'
                          '<circle cx="%.1f" cy="%.1f" r="3.4" fill="#cfe1ff" filter="url(#glowS)"/>' % (x, y, x, y))

    rnd = random.Random(7)
    estrellas = "".join('<circle cx="%.0f" cy="%.0f" r="%.1f" fill="#fff" opacity="%.2f"/>'
                        % (rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(.4, 1.2), rnd.uniform(.05, .3)) for _ in range(160))
    grat = []
    for lon in range(-120, -80, 5):
        x1, y1 = P(lon, LAT0 - 2); x2, y2 = P(lon, LAT1 + 2)
        grat.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x1, y1, x2, y2))
    for lat in range(10, 40, 5):
        x1, y1 = P(LON0 - 2, lat); x2, y2 = P(LON1 + 2, lat)
        grat.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x1, y1, x2, y2))

    return """<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <radialGradient id="bg" cx="42%" cy="40%" r="75%"><stop offset="0" stop-color="#0f1a2e"/><stop offset=".55" stop-color="#0a0f19"/><stop offset="1" stop-color="#06080c"/></radialGradient>
  <linearGradient id="mxfill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f6bff" stop-opacity=".30"/><stop offset="1" stop-color="#1f6bff" stop-opacity=".10"/></linearGradient>
  <pattern id="dots" width="11" height="11" patternUnits="userSpaceOnUse"><circle cx="5.5" cy="5.5" r="1.5" fill="#6aa6ff" fill-opacity=".38"/></pattern>
  <linearGradient id="arc" gradientUnits="userSpaceOnUse" x1="{tx}" y1="{ty}" x2="{W}" y2="{H}"><stop offset="0" stop-color="#ffffff"/><stop offset=".25" stop-color="#7fb2ff"/><stop offset="1" stop-color="#2f7bff"/></linearGradient>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="glowS" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="glowL" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
  <clipPath id="mxclip"><path d="{mx}"/></clipPath>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g>{estrellas}</g>
<g stroke="#ffffff" stroke-opacity=".045" stroke-width="1">{grat}</g>
<path d="{otros}" fill="#0e141f" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.2"/>
<path d="{mx}" fill="#1f6bff" opacity=".35" filter="url(#glowL)"/>
<path d="{mx}" fill="#0c1526"/>
<path d="{mx}" fill="url(#mxfill)"/>
<rect width="{W}" height="{H}" fill="url(#dots)" clip-path="url(#mxclip)"/>
<path d="{mx}" fill="none" stroke="#4a92ff" stroke-width="2.2" stroke-linejoin="round" filter="url(#glow)"/>
<g fill="none" stroke="#6aa6ff" stroke-opacity=".75" stroke-width="1.4" stroke-dasharray="3 5" stroke-linecap="round">{ramas}</g>
<g fill="none" stroke="url(#arc)" stroke-width="2.4" stroke-linecap="round" filter="url(#glowS)">{arcos}</g>
<g>{puntos}</g>
<circle cx="{tx}" cy="{ty}" r="120" fill="#3b8bff" opacity=".22" filter="url(#glowL)"/>
<circle cx="{tx}" cy="{ty}" r="58" fill="none" stroke="#5d9dff" stroke-opacity=".22" stroke-width="1.5"/>
<circle cx="{tx}" cy="{ty}" r="36" fill="none" stroke="#5d9dff" stroke-opacity=".45" stroke-width="1.5"/>
<circle cx="{tx}" cy="{ty}" r="18" fill="#3b8bff" fill-opacity=".35"/>
<circle cx="{tx}" cy="{ty}" r="9" fill="#ffffff" filter="url(#glowS)"/>
<g font-family="Urbanist, Poppins, sans-serif" fill="#fff">
  <text x="{lx}" y="{ly}" font-size="40" font-weight="800" letter-spacing="1">Tijuana</text>
  <text x="{lx}" y="{ly2}" font-size="16" font-weight="400" fill="#7fb2ff" letter-spacing="4">CENTRO DE OPERACIONES</text>
</g>
</svg>""".format(W=W, H=H, tx="%.1f" % tx, ty="%.1f" % ty, mx=mx, otros=otros, estrellas=estrellas,
                 grat="".join(grat), arcos="".join(arcos), ramas="".join(ramas), puntos="".join(puntos),
                 lx="%.1f" % (tx + 34), ly="%.1f" % (ty - 78), ly2="%.1f" % (ty - 50))


def main():
    """Python dibuja el SVG; Chromium (Playwright de Node) lo rasteriza a JPG."""
    import subprocess, tempfile
    svg = build_svg()
    page_html = ("<!doctype html><html><head><link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Urbanist:wght@400;800&display=block'>"
                 "<style>html,body{margin:0;background:#06080c}</style></head><body>%s</body></html>" % svg)
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "mapa.html")
    open(src, "w", encoding="utf-8").write(page_html)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage({viewport:{width:%d,height:%d}});await p.goto('file://%s',{waitUntil:'networkidle'});"
          "await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:%s,type:'jpeg',quality:88});await b.close();})();"
          % (W, H, src, json.dumps(os.path.abspath(SALIDA))))
    subprocess.run(["node", "-e", js], check=True, cwd=tmp)
    print("OK", os.path.relpath(SALIDA))


if __name__ == "__main__":
    main()
