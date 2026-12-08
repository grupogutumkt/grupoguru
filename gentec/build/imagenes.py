# -*- coding: utf-8 -*-
"""Descarga y optimiza imágenes del catálogo para el tema.
- Imagen destacada de cada producto → tema/assets/productos/<slug>.jpg (≤800 px, JPEG q82, fondo blanco)
- Miniatura de cada categoría → tema/assets/productos/cat-<slug>.jpg
- Imágenes generadas (Magnific) → tema/assets/img/*.jpg
Uso: python3 imagenes.py [--gen DIR_PNGS] [--logos DIR_ORIGEN]
"""
import json, os, subprocess, sys, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = os.path.join(HERE, "..", "tema", "gentec-mx", "assets")
OUT_P = os.path.join(THEME, "productos")
OUT_I = os.path.join(THEME, "img")
CACHE = os.environ.get("GTC_CACHE", os.path.join(HERE, ".cache"))
os.makedirs(OUT_P, exist_ok=True)
os.makedirs(OUT_I, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)


def fetch(url):
    fn = os.path.join(CACHE, str(abs(hash(url))) + ".bin")
    if os.path.exists(fn) and os.path.getsize(fn) > 500:
        return open(fn, "rb").read()
    r = subprocess.run(["curl", "-sSL", "--retry", "3", "--max-time", "60", "-o", fn, url], capture_output=True)
    if r.returncode != 0 or not os.path.exists(fn):
        raise RuntimeError(f"{url}: {r.stderr.decode()[:200]}")
    return open(fn, "rb").read()


def save_jpg(data_or_img, dest, maxw=800, maxh=800, q=82):
    im = data_or_img if isinstance(data_or_img, Image.Image) else Image.open(io.BytesIO(data_or_img))
    im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    im.thumbnail((maxw, maxh), Image.LANCZOS)
    im.save(dest, "JPEG", quality=q, optimize=True, progressive=True)
    return im.size


def productos():
    cat = json.load(open(os.path.join(HERE, "data", "catalogo.json"), encoding="utf-8"))
    jobs = []
    for s, p in cat["products"].items():
        if p["image_urls"] and p["featured"]:
            jobs.append((p["image_urls"][0], os.path.join(OUT_P, p["featured"])))
    for c in cat["cats"]:
        if c.get("thumb_url"):
            jobs.append((c["thumb_url"], os.path.join(OUT_P, c["thumb"])))

    def run(j):
        url, dest = j
        if os.path.exists(dest):
            return None
        try:
            save_jpg(fetch(url), dest)
            return None
        except Exception as e:  # noqa
            return f"{os.path.basename(dest)}: {e}"

    with ThreadPoolExecutor(8) as ex:
        errs = [e for e in ex.map(run, jobs) if e]
    print(f"productos: {len(jobs) - len(errs)}/{len(jobs)} OK")
    for e in errs:
        print("  ERROR", e)


def generadas(src):
    sizes = {"hero-": (2400, 1200, 80), "seccion-": (1920, 1100, 80)}
    for f in sorted(os.listdir(src)):
        if not f.endswith(".png"):
            continue
        w, h, q = next(v for k, v in sizes.items() if f.startswith(k))
        dest = os.path.join(OUT_I, f[:-4] + ".jpg")
        print(f, "→", save_jpg(Image.open(os.path.join(src, f)), dest, w, h, q))


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--gen" in args:
        generadas(args[args.index("--gen") + 1])
    else:
        productos()
