# -*- coding: utf-8 -*-
"""Genera data/catalogo.json (bilingüe) a partir de catalogo_origen.json + catalogo_config.py.

Salida:
  lines:  [{group, order, es:{slug,name,desc,kw}, en:{...}, hero}]
  cats:   [{key, group, order, es:{...}, en:{...,bullets}, thumb, products:[slug...]}]
  products: {slug: {...}}  (ES + EN, categorías, imagen destacada local, galería remota)
"""
import json, re, html, hashlib, os, sys
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(__file__))
from catalogo_config import LINES, CATS
from traductor import name_en, option_en

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = json.load(open(os.path.join(HERE, "data", "catalogo_origen.json"), encoding="utf-8"))
P = SRC["products"]
DROP = set(SRC.get("orphans") or [])

FEATURED = [
    "flujometro-para-gas-oxigeno-fm197", "sistema-de-manifold-automatico-con-pantalla-tactil-serie-gm2-t",
    "equipo-de-corte-serie-gold-63l", "reguladores-de-flujometro-de-dos-etapas-serie-195t",
    "regulador-de-flujo-bajo-ultra-alta-pureza-serie-u53sl", "panel-de-control-de-gas-en-punto-de-uso-modelo-p4200",
    "valvulas-de-cierre-criogenicas-serie-v902", "reguladores-criogenicos-serie-lc851-lce851-lcc851",
]

LINE_PRIORITY = ["medicinal", "industrial", "criogenia", "especiales"]

TYPO = [
    (r"\bOxigeno\b", "Oxígeno"), (r"\boxigeno\b", "oxígeno"), (r"\bConetor", "Conector"), (r"\bconetor", "conector"),
    (r"\bTuberia\b", "Tubería"), (r"\btuberia\b", "tubería"), (r"\bValvula", "Válvula"), (r"\bvalvula", "válvula"),
    (r"\bManometro", "Manómetro"), (r"\bmanometro", "manómetro"), (r"\bpresion\b", "presión"), (r"\bPresion\b", "Presión"),
    (r"\bCriogenic", "Criogénic"), (r"\bcriogenic", "criogénic"), (r"\bdiametro", "diámetro"), (r"\bSuccion\b", "Succión"),
    (r"\bsuccion\b", "succión"), (r"\bconexion\b", "conexión"), (r"\bConexion\b", "Conexión"), (r"  +", " "),
]


def fix(s):
    s = s or ""
    for a, b in TYPO:
        s = re.sub(a, b, s)
    s = s.replace(" ", " ").replace("​", "")
    # espacio tras punto pegado: "doble.Los" -> "doble. Los"
    s = re.sub(r"([a-záéíóúñ)]|[A-Z]{2,})\.([A-ZÁÉÍÓÚÑ][a-záéíóúñ])", r"\1. \2", s)
    s = re.sub(r";(\S)", r"; \1", s)
    return s.strip()


def esc(s):
    return html.escape(s, quote=False)


HEADINGS = ("características", "caracteristicas", "especificaciones", "aplicaciones", "beneficios", "ventajas",
            "opciones", "incluye", "materiales", "información", "informacion", "datos técnicos", "notas", "nota",
            "rendimiento", "dimensiones", "modelos", "accesorios", "garantía", "garantia")


def is_heading(line):
    l = line.strip().rstrip(":").lower()
    return len(l) < 40 and (l in HEADINGS or (l.split(" ")[0] in HEADINGS and len(l.split()) <= 4))


def desc_html(text):
    """Texto plano de Zyro → HTML limpio (h3 / p / ul)."""
    text = fix(text)
    if not text:
        return ""
    lines = [l.strip() for l in text.split("\n")]
    out, ul = [], []
    mode_list = False

    def flush():
        nonlocal ul
        if ul:
            out.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in ul) + "</ul>")
            ul = []

    for l in lines:
        if not l:
            continue
        if is_heading(l):
            flush()
            out.append(f"<h3>{esc(l.rstrip(':'))}</h3>")
            mode_list = True
            continue
        bullet = re.match(r"^[•\-–·*▪●]\s*(.+)$", l)
        if bullet:
            ul.append(bullet.group(1).strip())
            mode_list = True
            continue
        if mode_list and len(l) < 110 and not l.endswith("."):
            # continuación de viñeta (p. ej. "0-2000 kPa") o viñeta sin símbolo
            if ul and ":" not in l and len(l) < 25 and not l[0].isupper():
                ul[-1] += " " + l
            else:
                ul.append(l)
            continue
        flush()
        mode_list = False
        out.append(f"<p>{esc(l)}</p>")
    flush()
    return "\n".join(out)


def clean_options_raw(opts):
    res = []
    for o in opts or []:
        o = (o or "").strip()
        if not o or o.lower().startswith(("características", "caracteristicas")) or len(o) > 70:
            break
        if o not in res:
            res.append(o)
    return res


def clean_options(opts):
    res = []
    for o in opts or []:
        o = fix(o)
        if not o or o.lower().startswith(("características", "caracteristicas")) or len(o) > 70:
            break
        if o not in res:
            res.append(o)
    return res


MODEL_RE = re.compile(r"\b(?:Modelo|Serie|Series|Model)\s*([A-Z0-9][A-Z0-9\-/\.]{1,20})", re.I)
CODE_RE = re.compile(r"\b([A-Z]{1,5}-?\d{2,5}[A-Z0-9\-]*)\b")


def model_of(name, options):
    m = MODEL_RE.search(name)
    if m:
        return m.group(1).strip("-/.")
    m = CODE_RE.search(name)
    if m:
        return m.group(1)
    return options[0] if len(options) == 1 else ""


def img_name(slug, url, n=0):
    base = slug if len(slug) <= 70 else (slug[:50].strip("-") + "-" + slug[-19:].strip("-"))
    ext = ".jpg"
    return f"{base}{'' if n == 0 else '-' + str(n + 1)}{ext}"


def trim(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    cut = s[: n - 1].rsplit(" ", 1)[0].rstrip(",;:-–")
    return cut + "…"


ES_INTROS = [
    "{name} {brand}: {kw} de calidad hospitalaria e industrial, disponible con GENTEC México. Te asesoramos para elegir la presentación correcta y te enviamos a toda la República.",
    "Cotiza {name} con GENTEC México, distribuidor autorizado de {brand_plain}. {kw_cap} con respaldo técnico, garantía de fábrica y envío nacional desde Tijuana, B.C.",
    "{name} — {kw} de la línea {line} que combina seguridad, durabilidad y desempeño certificado. Solicita tu cotización por WhatsApp y recibe asesoría especializada.",
]
EN_INTROS = [
    "{name} by {brand}: professional {kw} available from GENTEC México. Our team helps you choose the right configuration and ships nationwide across Mexico.",
    "Request a quote for the {name} from GENTEC México, authorized {brand_plain} distributor. {kw_cap} with technical support, factory warranty and nationwide shipping from Tijuana, B.C.",
    "{name} — {kw} from our {line} line, combining safety, durability and certified performance. Request a quote via WhatsApp and get expert advice.",
]


def pick(lst, key):
    return lst[int(hashlib.md5(key.encode()).hexdigest(), 16) % len(lst)]


def cap(s):
    return s[:1].upper() + s[1:]


def build():
    lines_out = []
    line_by_group = {}
    for i, L in enumerate(LINES):
        o = {
            "group": L["group"], "order": i + 1, "hero": L["hero"],
            "es": {"slug": L["slug"][0], "name": L["name"][0], "desc": L["desc"][0], "kw": L["kw"][0]},
            "en": {"slug": L["slug"][1], "name": L["name"][1], "desc": L["desc"][1], "kw": L["kw"][1]},
        }
        lines_out.append(o)
        line_by_group[L["group"]] = o

    item_img = {}
    for L in SRC["lines"]:
        for it in L["items"]:
            item_img[it["slug"]] = it.get("image")

    cats_out, prod_cats = [], {}
    for order, (key, group, slugs, names, descs, kws, srcs, bullets) in enumerate(CATS):
        plist = []
        for s in srcs:
            if s in SRC["cats"]:
                members = SRC["cats"][s]["products"]
                members = [m if isinstance(m, str) else m.get("slug") for m in members]
            elif s in P:
                members = [s]
            else:
                raise SystemExit(f"origen desconocido: {s}")
            for m in members:
                if m in DROP or m not in P:
                    continue
                if m not in plist:
                    plist.append(m)
        if not plist:
            raise SystemExit(f"categoría vacía: {key}")
        thumb = next((item_img[s] for s in srcs if item_img.get(s)), None)
        c = {
            "key": key, "group": group, "order": order + 1,
            "es": {"slug": slugs[0], "name": names[0], "desc": descs[0], "kw": kws[0], "bullets": bullets[0]},
            "en": {"slug": slugs[1], "name": names[1], "desc": descs[1], "kw": kws[1], "bullets": bullets[1]},
            "thumb_url": thumb, "thumb": f"cat-{slugs[0]}.jpg", "products": plist,
        }
        cats_out.append(c)
        for m in plist:
            prod_cats.setdefault(m, []).append(key)

    cat_by_key = {c["key"]: c for c in cats_out}

    # Fusiona fichas duplicadas del origen (misma ficha publicada dos veces con distinto slug).
    by_name = {}
    for slug in prod_cats:
        by_name.setdefault(fix(P[slug]["name"]).lower().strip(), []).append(slug)
    merged = {}
    for name, slugs in by_name.items():
        if len(slugs) < 2:
            continue
        keep = max(slugs, key=len)
        short = [x for x in slugs if x != keep]
        if any(x.startswith("cryo-") for x in short):
            cats = [k for x in short for k in prod_cats[x]]
        else:
            cats = [k for x in slugs for k in prod_cats[x]]
        cats = list(dict.fromkeys(cats))
        for x in short:
            del prod_cats[x]
            merged[x] = keep
        prod_cats[keep] = cats
    for c in cats_out:
        c["products"] = [x for x in dict.fromkeys(merged.get(x, x) for x in c["products"]) if c["key"] in prod_cats[x]]
    DROP.update(merged)
    missing = [k for k in P if k not in DROP and k not in prod_cats]
    clean = {k: re.sub(r"-+", "-", k).strip("-") for k in prod_cats}
    if missing:
        raise SystemExit(f"productos sin categoría: {missing}")

    prods = {}
    for slug, p in P.items():
        if slug in DROP:
            continue
        keys = sorted(prod_cats[slug], key=lambda k: (LINE_PRIORITY.index(cat_by_key[k]["group"]), cat_by_key[k]["order"]))
        primary = cat_by_key[keys[0]]
        line = line_by_group[primary["group"]]
        name = fix(p["name"]).strip()
        brand = (p.get("brand") or "GENTEC®").strip()
        brand_plain = brand.replace("®", "").strip() or "GENTEC"
        opts = clean_options(p.get("options"))
        imgs = [u for u in (p.get("images") or []) if u]
        if not imgs:
            imgs = [u for u in (p.get("extra_images") or []) if u]
        if not imgs and item_img.get(slug):
            imgs = [item_img[slug]]
        if not imgs and primary.get("thumb_url"):
            imgs = [primary["thumb_url"]]
        model = model_of(name, opts)
        n_en = name_en(p["name"].strip())
        opts_en = [re.sub(r"^Connector (.+)$", r"\1 Connector", option_en(o)) for o in clean_options_raw(p.get("options"))]
        sel = fix(p.get("select") or "")

        kw_es, kw_en = primary["es"]["kw"], primary["en"]["kw"]
        intro_es = pick(ES_INTROS, slug).format(name=name, brand=brand, brand_plain=brand_plain, kw=kw_es,
                                                 kw_cap=cap(kw_es), line=line["es"]["name"])
        intro_en = pick(EN_INTROS, slug).format(name=n_en, brand=brand, brand_plain=brand_plain, kw=kw_en,
                                                 kw_cap=cap(kw_en), line=line["en"]["name"])
        body_es = desc_html(p.get("desc") or "")
        m = re.search(r"<p>(.*?)</p>", body_es) or re.search(r"<li>(.*?)</li>", body_es)
        first_par = html.unescape(m.group(1)) if m else ""

        content_es = f"<p class=\"gtc-lead\">{esc(intro_es)}</p>\n" + (body_es or f"<p>{esc(primary['es']['desc'])}</p>")
        en_bul = primary["en"]["bullets"] or []
        content_en = (
            f"<p class=\"gtc-lead\">{esc(intro_en)}</p>\n<p>{esc(primary['en']['desc'])}</p>\n"
            + ("<h3>Key features</h3>\n<ul>" + "".join(f"<li>{esc(b)}</li>" for b in en_bul) + "</ul>\n" if en_bul else "")
            + "<p><em>Full technical datasheet available on request. Contact our sales engineers for specifications, "
              "CGA connections and pressure ranges for your application.</em></p>"
        )

        exc_es = trim(first_par or primary["es"]["desc"], 220)
        exc_en = trim(primary["en"]["desc"], 220)
        t_es = trim(f"{name} | GENTEC México", 60) if len(name) < 46 else trim(name, 60)
        t_en = trim(f"{n_en} | GENTEC Mexico", 60) if len(n_en) < 46 else trim(n_en, 60)
        d_es = trim(f"{name}: {exc_es} Cotiza hoy con envío a todo México.", 158)
        d_en = trim(f"{n_en}: {primary['en']['desc']}", 158)

        prods[clean[slug]] = {
            "slug": clean[slug], "group": line["group"], "cats": keys, "brand": brand, "model": model,
            "featured": img_name(clean[slug], imgs[0]) if imgs else "",
            "image_urls": imgs,
            "es": {"name": name, "options_label": sel, "options": opts, "content": content_es, "excerpt": exc_es,
                   "seo_title": t_es, "seo_desc": d_es, "kw": f"{name.split(' Modelo')[0].split(' Serie')[0].lower()}"},
            "en": {"name": n_en, "slug": slugify(n_en), "options_label": option_en(sel) if sel else "",
                   "options": opts_en, "content": content_en, "excerpt": exc_en,
                   "seo_title": t_en, "seo_desc": d_en, "kw": n_en.split(" Model")[0].split(", Series")[0].lower()},
        }

    # slugs EN únicos
    seen = set()
    for s, p in prods.items():
        b = p["en"]["slug"] or s
        x, i = b, 2
        while x in seen or x in prods:
            x, i = f"{b}-{i}", i + 1
        seen.add(x)
        p["en"]["slug"] = x

    # destacados: 2 equipos insignia por línea (en orden de aparición en la portada)
    for s in FEATURED:
        if s not in prods:
            raise SystemExit("destacado inexistente: " + s)
        prods[s]["featured_flag"] = True

    for c in cats_out:
        c["products"] = [clean[x] for x in c["products"]]
    out = {"lines": lines_out, "cats": cats_out, "products": prods, "merged": merged}
    json.dump(out, open(os.path.join(HERE, "data", "catalogo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return out


def slugify(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:90].strip("-")


if __name__ == "__main__":
    o = build()
    print("líneas", len(o["lines"]), "categorías", len(o["cats"]), "productos", len(o["products"]))
    for c in o["cats"]:
        print(f"  {c['group']:<11} {c['es']['name']:<52} {len(c['products'])}")
