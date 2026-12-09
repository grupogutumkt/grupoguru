"""Genera el juego de favicons a partir de assets/img/icono-level-wireless.png → assets/favicon/."""
import json
import os
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
TEMA = os.path.join(AQUI, "..", "tema", "level-wireless", "assets")
SRC = Image.open(os.path.join(TEMA, "img", "icono-level-wireless.png")).convert("RGBA")
OUT = os.path.join(TEMA, "favicon")
os.makedirs(OUT, exist_ok=True)


def lienzo(size, pad=0.0, bg=None):
    im = Image.new("RGBA", (size, size), bg or (0, 0, 0, 0))
    inner = round(size * (1 - 2 * pad))
    ic = SRC.resize((inner, inner), Image.LANCZOS)
    im.alpha_composite(ic, ((size - inner) // 2, (size - inner) // 2))
    return im


lienzo(48).save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
lienzo(32).save(os.path.join(OUT, "favicon-32x32.png"), optimize=True)
lienzo(16).save(os.path.join(OUT, "favicon-16x16.png"), optimize=True)
lienzo(180, .12, (255, 255, 255, 255)).convert("RGB").save(os.path.join(OUT, "apple-touch-icon.png"), optimize=True)
lienzo(192, .08).save(os.path.join(OUT, "android-chrome-192x192.png"), optimize=True)
lienzo(512, .08).save(os.path.join(OUT, "android-chrome-512x512.png"), optimize=True)
json.dump({
    "name": "Level Wireless", "short_name": "Level Wireless",
    "icons": [{"src": "android-chrome-192x192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "android-chrome-512x512.png", "sizes": "512x512", "type": "image/png"}],
    "theme_color": "#1f6bff", "background_color": "#0d0f13", "display": "standalone",
}, open(os.path.join(OUT, "site.webmanifest"), "w"), indent=1)
print("OK", sorted(os.listdir(OUT)))
