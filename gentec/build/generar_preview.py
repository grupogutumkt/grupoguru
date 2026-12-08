# -*- coding: utf-8 -*-
"""Vista previa estática del sitio GENTEC (para revisar el diseño sin WordPress).

Renderiza el MISMO JSON de Elementor que va en el XML, con el CSS/JS del tema,
y reproduce el marcado de los shortcodes y plantillas PHP (líneas, categorías,
ficha de producto). Salida: preview/*.html  (abrir preview/index.html).

Uso:  python3 build/generar_preview.py
"""
import html
import json
import os
import re
import shutil

from elementor import mark_inner
from paginas import PAGES, U
from contenido_blog import POSTS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
THEME = os.path.join(ROOT, "tema", "gentec-mx")
OUT = os.path.join(ROOT, "preview")
CAT = json.load(open(os.path.join(HERE, "data", "catalogo.json"), encoding="utf-8"))
PH = "https://gtc-assets.local/img/"

LINES = {L["group"]: L for L in CAT["lines"]}
CATS = {c["key"]: c for c in CAT["cats"]}
PRODS = CAT["products"]

# Archivos de vista previa por página/idioma
FILES = {
    ("home", "es"): "index.html", ("home", "en"): "en-home.html",
    ("nosotros", "es"): "nosotros.html", ("nosotros", "en"): "en-about.html",
    ("catalogo", "es"): "catalogo.html", ("catalogo", "en"): "en-catalog.html",
    ("servicios", "es"): "servicios.html", ("servicios", "en"): "en-services.html",
    ("blog", "es"): "blog.html", ("blog", "en"): "en-blog.html",
    ("contacto", "es"): "contacto.html", ("contacto", "en"): "en-contact.html",
    ("privacidad", "es"): "aviso-de-privacidad.html", ("privacidad", "en"): "en-privacy.html",
}
FA = {
    "fa-certificate": "★", "fa-hospital": "✚", "fa-truck-fast": "➜", "fa-user-gear": "⚙", "fa-screwdriver-wrench": "⚒",
    "fa-tags": "$", "fa-bullseye": "◎", "fa-eye": "◉", "fa-shield-heart": "♥", "fa-check": "✓", "fa-location-dot": "⌖",
    "fa-phone": "☎", "fa-whatsapp": "✆", "fa-envelope": "✉", "fa-envelope-open-text": "✉", "fa-clock": "◷",
}


def e(s):
    return html.escape(str(s), quote=True)


def line_file(g, lang):
    return ("" if lang == "es" else "en-") + "linea-" + g + ".html"


def cat_file(k, lang):
    return ("" if lang == "es" else "en-") + "cat-" + k + ".html"


def prod_file(slug, lang):
    return ("" if lang == "es" else "en-") + "p-" + slug[:60] + ".html"


def fix_href(url, lang):
    """Convierte URLs del sitio a archivos de la vista previa."""
    if not url or url.startswith(("http", "mailto:", "tel:", "#")):
        return url
    anchor = ""
    if "#" in url:
        url, anchor = url.split("#", 1)
        anchor = "#" + anchor
    lg = "en" if url.startswith("/en/") else "es"
    for (g, l), f in FILES.items():
        if l == lg and U(g, l) == url:
            return f + anchor
    m = re.match(r"^/(?:en/)?catalogo/([^/]+)/(?:([^/]+)/)?$", url)
    if m:
        for L in CAT["lines"]:
            if L[lg]["slug"] == m.group(1):
                if not m.group(2):
                    return line_file(L["group"], lg) + anchor
                for c in CAT["cats"]:
                    if c[lg]["slug"] == m.group(2):
                        return cat_file(c["key"], lg) + anchor
    for p in POSTS:
        if url.strip("/").split("/")[-1] == p[lg]["slug"]:
            return post_file(p, lg)
    return "#"


def post_file(p, lang):
    return ("" if lang == "es" else "en-") + "post-" + p["group"] + ".html"


def img_url(u):
    if u.startswith(PH):
        return "assets/img/" + u[len(PH):]
    return u


# ------------------------------------------------------------------ componentes del tema (marcado de PHP)
def product_card(slug, lang):
    p = PRODS[slug]
    d = p[lang]
    cat = CATS[p["cats"][0]][lang]["name"]
    out = '<a class="gtc-pcard gtc-tilt" href="%s"><span class="gtc-pcard__media"><img class="gtc-pcard__img" loading="lazy" src="assets/productos/%s" alt="%s"></span><span class="gtc-pcard__body">' % (
        prod_file(slug, lang), e(p["featured"]), e(d["name"]))
    out += '<span class="gtc-pcard__cat">%s</span><span class="gtc-pcard__title">%s</span>' % (e(cat), e(d["name"]))
    if p["model"]:
        out += '<span class="gtc-pcard__model">%s</span>' % e(p["model"])
    out += '<span class="gtc-pcard__more">%s →</span></span></a>' % ("Ver ficha y cotizar" if lang == "es" else "View details &amp; quote")
    return out


def term_card(c, lang):
    return '<a class="gtc-ccard gtc-tilt" href="%s"><span class="gtc-ccard__media"><img loading="lazy" src="assets/productos/%s" alt="%s"></span><span class="gtc-ccard__body"><span class="gtc-ccard__title">%s</span><span class="gtc-ccard__count">%d %s</span></span></a>' % (
        cat_file(c["key"], lang), e(c["thumb"]), e(c[lang]["name"]), e(c[lang]["name"]), len(c["products"]), "productos" if lang == "es" else "products")


def sc_lineas(lang):
    out = '<div class="gtc-lines gtc-stagger">'
    for i, L in enumerate(CAT["lines"]):
        t = L[lang]
        words = t["desc"].split()
        out += '<a class="gtc-line gtc-tilt" href="%s"><span class="gtc-line__bg" style="background-image:url(\'assets/img/%s\')"></span>' % (line_file(L["group"], lang), L["hero"])
        out += '<span class="gtc-line__num">0%d</span><span class="gtc-line__title">%s</span><span class="gtc-line__text">%s</span><span class="gtc-line__more">%s →</span></a>' % (
            i + 1, e(t["name"]), e(" ".join(words[:22]) + ("…" if len(words) > 22 else "")), "Explorar línea" if lang == "es" else "Explore line")
    return out + "</div>"


def sc_categorias(group, lang):
    return '<div class="gtc-cgrid gtc-stagger">' + "".join(term_card(c, lang) for c in CAT["cats"] if c["group"] == group) + "</div>"


def sc_productos(lang, destacados=False, limit=8, cat=None):
    slugs = [s for s, p in PRODS.items() if (not destacados or p.get("featured_flag")) and (not cat or cat in p["cats"])][:limit]
    return '<div class="gtc-pgrid gtc-stagger">' + "".join(product_card(s, lang) for s in slugs) + "</div>"


def sc_buscador(lang):
    ph = "Busca por producto, modelo o serie (ej. FM197, manifold, regulador)…" if lang == "es" else "Search by product, model or series (e.g. FM197, manifold, regulator)…"
    return '<form class="gtc-search" role="search" onsubmit="return false"><input type="search" placeholder="%s"><button type="submit" class="gtc-btn">%s</button></form>' % (e(ph), "Buscar" if lang == "es" else "Search")


def sc_marquee():
    items = "Oxígeno O₂,Aire medicinal,Óxido nitroso N₂O,Vacío,Nitrógeno N₂,Argón Ar,Helio He,CO₂,Hidrógeno H₂,Acetileno,LN₂ · LAr · LNG,Gases de alta pureza".split(",")
    return '<div class="gtc-marquee" aria-hidden="true"><div class="gtc-marquee__track">' + "".join('<span class="gtc-marquee__item">%s</span>' % e(i) for i in items) + "</div></div>"


def shortcode(sc, lang):
    m = re.match(r"\[(\w+)(.*)\]", sc.strip())
    name, args = m.group(1), dict(re.findall(r"(\w+)='([^']*)'", m.group(2)))
    if name == "gtc_lineas":
        return sc_lineas(lang)
    if name == "gtc_categorias":
        return sc_categorias(args.get("linea"), lang)
    if name == "gtc_productos":
        return sc_productos(lang, bool(args.get("destacados")), int(args.get("limit", 8)))
    if name == "gtc_buscador":
        return sc_buscador(lang)
    if name == "gtc_marquee":
        return sc_marquee()
    return ""


def post_cards(lang, n):
    out = '<div class="elementor-posts-container elementor-posts elementor-grid elementor-posts--skin-cards pv-posts">'
    for p in POSTS[::-1][:n]:
        d = p[lang]
        out += ('<article class="elementor-post"><div class="elementor-post__card"><a class="elementor-post__thumbnail__link" href="%s"><div class="elementor-post__thumbnail"><img src="assets/img/%s" alt="%s" loading="lazy"></div></a>'
                '<div class="elementor-post__text"><h3 class="elementor-post__title"><a href="%s">%s</a></h3><div class="elementor-post__excerpt"><p>%s</p></div><a class="elementor-post__read-more" href="%s">%s</a></div></div></article>') % (
            post_file(p, lang), p["featured"], e(d["title"]), post_file(p, lang), e(d["title"]), e(d["excerpt"]), post_file(p, lang), "Leer artículo »" if lang == "es" else "Read article »")
    return out + "</div>"


# ------------------------------------------------------------------ Elementor JSON → HTML
def render(els, lang):
    return "".join(render_el(el, lang) for el in els)


def render_el(el, lang):
    s = el["settings"]
    if el["elType"] == "container":
        cls = ["elementor-element", "e-con", "e-flex", "e-con-boxed" if s.get("content_width") == "boxed" else "e-con-full", s.get("css_classes", "")]
        st = ["display:flex", "flex-direction:%s" % s.get("flex_direction", "column")]
        if s.get("flex_wrap"):
            st.append("flex-wrap:wrap")
        if "flex_gap" in s:
            st.append("gap:%spx" % s["flex_gap"]["size"])
        if "width" in s:
            st.append("width:%s%%;flex:0 0 auto" % s["width"]["size"])
            cls.append("pv-w")
        if s.get("min_height"):
            st.append("min-height:%svh" % s["min_height"]["size"])
        if s.get("flex_justify_content"):
            st.append("justify-content:%s" % s["flex_justify_content"])
        if s.get("flex_align_items"):
            st.append("align-items:%s" % s["flex_align_items"])
        p = s.get("padding")
        if p:
            st.append("padding:%spx %spx %spx %spx" % (p["top"], p["right"], p["bottom"], p["left"]))
        if s.get("background_image"):
            st.append("background-image:url('%s');background-size:cover;background-position:center" % img_url(s["background_image"]["url"]))
        if s.get("flex_direction") == "row" and s.get("flex_direction_mobile", "column") == "column":
            cls.append("pv-stack")
        tag = "a" if s.get("html_tag") == "a" else "div"
        href = ' href="%s"' % fix_href(s["link"]["url"], lang) if tag == "a" else ""
        idattr = ' id="%s"' % s["_element_id"] if s.get("_element_id") else ""
        inner = render(el["elements"], lang)
        if s.get("content_width") == "boxed":
            bw = s.get("boxed_width", {}).get("size", 1280)
            inner_st = ";".join(x for x in st if x.startswith(("flex-direction", "flex-wrap", "gap", "justify", "align")))
            inner = '<div class="e-con-inner" style="display:flex;width:100%%;max-width:%spx;margin:0 auto;%s">%s</div>' % (bw, inner_st, inner)
            st = [x for x in st if not x.startswith(("flex-direction", "flex-wrap", "gap"))]
        return '<%s class="%s"%s%s style="%s">%s</%s>' % (tag, " ".join(c for c in cls if c), idattr, href, ";".join(st), inner, tag)

    t = el["widgetType"]
    cls = "elementor-element elementor-widget elementor-widget-%s %s" % (t, s.get("_css_classes", ""))
    body = ""
    if t == "heading":
        tag = s.get("header_size", "h2")
        al = ' style="text-align:%s"' % s["align"] if s.get("align") else ""
        body = '<%s class="elementor-heading-title"%s>%s</%s>' % (tag, al, s["title"], tag)
    elif t == "text-editor":
        body = s["editor"]
    elif t == "button":
        body = '<a class="elementor-button" href="%s"><span class="elementor-button-text">%s</span></a>' % (e(fix_href(s["link"]["url"], lang)), e(s["text"]))
    elif t == "image":
        body = '<img src="%s" alt="" loading="lazy" style="width:100%%;height:auto">' % img_url(s["image"]["url"])
    elif t == "html":
        body = s["html"]
    elif t == "shortcode":
        body = shortcode(s["shortcode"], lang)
    elif t == "counter":
        body = '<div class="elementor-counter"><div class="elementor-counter-number-wrapper"><span class="elementor-counter-number" data-to="%s">%s</span><span class="elementor-counter-number-suffix">%s</span></div><div class="elementor-counter-title">%s</div></div>' % (
            s["ending_number"], s["ending_number"], e(s["suffix"]), e(s["title"]))
    elif t == "icon-box":
        ic = s["selected_icon"]["value"].split()[-1]
        body = '<div class="elementor-icon-box-wrapper"><div class="elementor-icon-box-icon"><span class="elementor-icon">%s</span></div><div class="elementor-icon-box-content"><h3 class="elementor-icon-box-title"><span>%s</span></h3><p class="elementor-icon-box-description">%s</p></div></div>' % (
            FA.get(ic, "•"), e(s["title_text"]), e(s["description_text"]))
    elif t == "icon-list":
        items = ""
        for it in s["icon_list"]:
            ic = FA.get(it["selected_icon"]["value"].split()[-1], "•")
            txt = '<span class="elementor-icon-list-icon"><i>%s</i></span><span class="elementor-icon-list-text">%s</span>' % (ic, e(it["text"]))
            if it.get("link"):
                txt = '<a href="%s">%s</a>' % (e(it["link"]["url"]), txt)
            items += '<li class="elementor-icon-list-item">%s</li>' % txt
        body = '<ul class="elementor-icon-list-items">%s</ul>' % items
    elif t == "accordion":
        body = '<div class="elementor-accordion">' + "".join(
            '<details class="elementor-accordion-item"%s><summary class="elementor-tab-title"><a class="elementor-accordion-title">%s</a></summary><div class="elementor-tab-content">%s</div></details>' % (
                " open" if i == 0 else "", e(tb["tab_title"]), tb["tab_content"]) for i, tb in enumerate(s["tabs"])) + "</div>"
    elif t == "posts":
        body = post_cards(lang, s.get("cards_posts_per_page", 3))
    elif t == "form":
        fields = ""
        for f in s["form_fields"]:
            req = " required" if f["required"] else ""
            ctl = ('<textarea class="elementor-field elementor-field-textual" rows="4" placeholder="%s"%s></textarea>' if f["field_type"] == "textarea"
                   else '<input class="elementor-field elementor-field-textual" type="' + f["field_type"] + '" placeholder="%s"%s>') % (e(f["placeholder"]), req)
            fields += '<div class="elementor-field-group elementor-column" style="width:%s%%"><label class="elementor-field-label">%s</label>%s</div>' % (f["width"], e(f["field_label"]), ctl)
        body = '<form class="elementor-form" onsubmit="return false"><div class="elementor-form-fields-wrapper" style="display:flex;flex-wrap:wrap">%s<div class="elementor-field-group elementor-column" style="width:100%%"><button class="elementor-button" type="submit">%s</button></div></div></form>' % (fields, e(s["button_text"]))
    elif t == "google_maps":
        body = '<div class="pv-map"><iframe loading="lazy" title="Mapa" src="https://maps.google.com/maps?q=32.529110,-116.934090&z=15&output=embed"></iframe></div>'
    elif t == "spacer":
        body = '<div style="height:%spx"></div>' % s["space"]["size"]
    elif t == "gtc-slider-3d":
        body = slider(s, lang)
    return '<div class="%s"><div class="elementor-widget-container">%s</div></div>' % (cls.strip(), body)


def slider(s, lang):
    slides = s["slides"]
    out = '<section class="gtc-hero" data-delay="%s" aria-roledescription="carousel"><div class="swiper"><div class="swiper-wrapper">' % s["delay"]
    for i, sl in enumerate(slides):
        tag = "h1" if i == 0 else "h2"
        out += '<div class="swiper-slide"><div class="gtc-hero__depth"><div class="gtc-hero__bg" style="background-image:url(\'%s\');background-position:%s"></div></div><div class="gtc-hero__shade"></div>' % (img_url(sl["image"]["url"]), sl["focus"])
        out += '<div class="gtc-hero__content"><div class="gtc-hero__content-inner"><p class="gtc-kicker gtc-hero__kicker gtc-anim">%s</p><%s class="gtc-hero__title">%s</%s><p class="gtc-hero__text gtc-anim">%s</p><div class="gtc-hero__ctas gtc-anim">' % (e(sl["kicker"]), tag, sl["title"], tag, sl["text"])
        out += '<a class="gtc-btn" href="%s">%s</a>' % (fix_href(sl["btn_link"]["url"], lang), e(sl["btn_text"]))
        if sl.get("btn2_text"):
            out += '<a class="gtc-btn gtc-btn--ghost" href="%s">%s</a>' % (fix_href(sl["btn2_link"]["url"], lang), e(sl["btn2_text"]))
        out += "</div></div></div></div>"
    out += '</div></div><canvas class="gtc-hero__particles" aria-hidden="true"></canvas><div class="gtc-hero__ui"><div class="gtc-hero__count"><b>01</b> / %02d</div><div class="gtc-hero__progress"><i></i></div>' % len(slides)
    out += '<div class="gtc-hero__arrows"><button class="gtc-hero__arrow gtc-hero__arrow--prev" type="button" aria-label="prev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M15 5l-7 7 7 7"/></svg></button><button class="gtc-hero__arrow gtc-hero__arrow--next" type="button" aria-label="next"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9 5l7 7-7 7"/></svg></button></div><div class="gtc-hero__thumbs">'
    for sl in slides:
        out += '<button class="gtc-hero__thumb" type="button" style="background-image:url(\'%s\')"><span>%s</span></button>' % (img_url(sl["image"]["url"]), e(sl["thumb_label"]))
    out += '</div></div><div class="gtc-hero__scroll" aria-hidden="true">%s</div></section>' % e(s["scroll_label"])
    return out


# ------------------------------------------------------------------ header / footer
def header(lang, active, other):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    sub = "".join('<li class="menu-item"><a href="%s">%s</a></li>' % (line_file(g, lang), e(LINES[g][lang]["name"])) for g in LINES)
    items = [("home", L("Inicio", "Home")), ("nosotros", L("Nosotros", "About")), ("catalogo", L("Catálogo", "Catalog")),
             ("servicios", L("Servicios", "Services")), ("blog", "Blog"), ("contacto", L("Contacto", "Contact"))]
    lis = ""
    for g, label in items:
        cur = " current-menu-item" if g == active else ""
        if g == "catalogo":
            lis += '<li class="menu-item menu-item-has-children%s"><a href="%s">%s</a><ul class="sub-menu">%s</ul></li>' % (cur, FILES[(g, lang)], label, sub)
        else:
            lis += '<li class="menu-item%s"><a href="%s">%s</a></li>' % (cur, FILES[(g, lang)], label)
    sw = ('<span class="is-current">ES</span><a href="%s" lang="en">EN</a>' % other) if es else ('<a href="%s" lang="es">ES</a><span class="is-current">EN</span>' % other)
    return f'''<div class="gtc-topbar"><div class="gtc-topbar__inner"><span>{L("Envíos a toda la República Mexicana · Directo de fábrica", "Nationwide shipping across Mexico · Factory direct")}</span><span class="gtc-topbar__links"><a href="tel:+526645995242">664 599 5242</a><a href="mailto:contacto@specialgasaccesories.com">contacto@specialgasaccesories.com</a></span></div></div>
<header class="gtc-header" role="banner"><div class="gtc-header__inner"><a class="gtc-logo" href="{FILES[("home", lang)]}" rel="home"><img src="assets/img/logo-gentec.png" alt="GENTEC México" width="200" height="36"></a>
<nav class="gtc-nav" id="gtc-nav"><ul class="menu">{lis}</ul></nav>
<div class="gtc-header__actions"><nav class="gtc-lang" aria-label="Idioma">{sw}</nav><a class="gtc-btn gtc-btn--sm" href="{FILES[("contacto", lang)]}#cotizar">{L("Cotizar", "Get a quote")}</a><button class="gtc-burger" type="button" aria-controls="gtc-nav" aria-expanded="false" aria-label="Menu"><span></span></button></div></div></header>'''


def footer(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    lines = "".join('<li><a href="%s">%s</a></li>' % (line_file(g, lang), e(LINES[g][lang]["name"])) for g in LINES)
    comp = "".join('<li><a href="%s">%s</a></li>' % (FILES[(g, lang)], n) for g, n in [
        ("nosotros", L("Nosotros", "About us")), ("catalogo", L("Catálogo", "Catalog")), ("servicios", L("Servicios", "Services")),
        ("blog", "Blog"), ("contacto", L("Contacto", "Contact")), ("privacidad", L("Aviso de privacidad", "Privacy policy"))])
    return f'''<footer class="gtc-footer" role="contentinfo"><canvas class="gtc-molecules" aria-hidden="true"></canvas><div class="gtc-container">
<div class="gtc-footer__cta"><div><p class="gtc-kicker">{L("Distribuidor autorizado GENTEC® · Genstar Technologies", "Authorized GENTEC® dealer · Genstar Technologies")}</p><h2>{L("¿Listo para tu próximo proyecto de gases?", "Ready for your next gas project?")}</h2></div>
<div class="gtc-footer__cta-btns"><a class="gtc-btn" href="{FILES[("contacto", lang)]}#cotizar">{L("Solicitar cotización", "Request a quote")}</a><a class="gtc-btn gtc-btn--ghost" href="https://wa.me/5216645995242" target="_blank" rel="noopener">WhatsApp</a></div></div>
<div class="gtc-footer__grid"><div><a class="gtc-logo gtc-logo--light" href="{FILES[("home", lang)]}"><img src="assets/img/logo-gentec-blanco.png" alt="GENTEC" width="200" height="36" loading="lazy"></a>
<p class="gtc-footer__about">{L("Equipos, sistemas y accesorios para el manejo seguro de gases medicinales, industriales, especiales y criogénicos. Desde Tijuana, Baja California, para todo México.", "Equipment, systems and accessories for the safe handling of medical, industrial, specialty and cryogenic gases. From Tijuana, Baja California, to all of Mexico.")}</p>
<p class="gtc-footer__certs"><span>ISO 9001</span><span>ISO 13485</span><span>NOM</span><span>CGA</span></p></div>
<div><h4>{L("Catálogo", "Catalog")}</h4><ul>{lines}</ul></div><div><h4>{L("Empresa", "Company")}</h4><ul class="menu">{comp}</ul></div>
<div><h4>{L("Contacto", "Contact")}</h4><ul class="gtc-footer__contact"><li><span>Calle Vista del Rey 2371, Otay Vista, Tijuana, B.C. 22450</span></li><li><a href="tel:+526645995242">664 599 5242</a> · <a href="tel:+526648155423">664 815 5423</a></li><li><a href="mailto:contacto@specialgasaccesories.com">contacto@specialgasaccesories.com</a></li><li><span>{L("Lun – Vie 8:00 – 18:00 · Sáb 8:00 – 13:00", "Mon – Fri 8am – 6pm · Sat 8am – 1pm")}</span></li></ul></div></div>
<div class="gtc-footer__giant" aria-hidden="true">GENTEC</div>
<div class="gtc-footer__bottom"><span>© 2026 GENTEC México · Special Gas Accessories. {L("Todos los derechos reservados. GENTEC® es marca registrada de Genstar Technologies.", "All rights reserved. GENTEC® is a registered trademark of Genstar Technologies.")}</span><span><a href="{FILES[("privacidad", lang)]}">{L("Aviso de privacidad", "Privacy policy")}</a></span></div></div></footer>
<a class="gtc-wa" href="https://wa.me/5216645995242" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-1.7-.1a15 15 0 0 1-6.6-5.8c-.5-.8-.9-1.7-.9-2.6 0-.9.5-1.4.8-1.7.2-.2.5-.3.6-.3h.5c.1 0 .3 0 .5.4l.7 1.7c.1.1.1.3 0 .4l-.3.5-.4.4c-.1.1-.3.3-.1.5.2.3.7 1.2 1.6 1.9 1.1 1 2 1.3 2.3 1.4.3.1.4.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.7.8c.2.1.4.2.4.3.1.1.1.6-.1 1.1Z"/></svg></a>'''


CSS_EXTRA = """
body{margin:0} .e-con{box-sizing:border-box;position:relative} .e-con *{box-sizing:border-box}
.e-con-inner>.elementor-widget, .e-con>.elementor-widget{max-width:100%}
.pv-w{min-width:0}
@media (max-width:900px){.pv-stack,.pv-stack>.e-con-inner{flex-direction:column!important}.pv-w{width:100%!important}}
.elementor-heading-title{margin:0}
.elementor-icon-list-items{list-style:none;margin:0;padding:0;display:grid;gap:14px}.elementor-icon-list-item a,.elementor-icon-list-item{display:flex;gap:12px;align-items:flex-start;color:inherit}
.elementor-icon-list-icon i{font-style:normal;color:var(--gtc-teal);font-weight:700}
.elementor-icon{display:inline-grid;place-items:center;width:70px;height:70px;font-size:28px!important}
.elementor-counter-number-wrapper{display:flex;line-height:1}
.elementor-accordion-item{border:1px solid var(--gtc-ice-2);border-radius:16px;margin-bottom:12px;background:#fff;overflow:hidden}
.elementor-tab-title{cursor:pointer;padding:20px 24px;font-family:var(--gtc-font-display);font-weight:700;color:var(--gtc-navy);list-style:none}
.elementor-tab-content{padding:0 24px 20px;color:var(--gtc-muted)}
.pv-posts{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}@media(max-width:900px){.pv-posts{grid-template-columns:1fr}}
.elementor-post__card{background:#fff;border-radius:22px;overflow:hidden;box-shadow:var(--gtc-shadow);height:100%}
.elementor-post__thumbnail img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}
.elementor-post__text{padding:24px}.elementor-post__title{font-size:1.2rem;margin:0 0 10px}.elementor-post__title a{color:var(--gtc-navy)}
.elementor-post__excerpt{color:var(--gtc-muted);font-size:15px}.elementor-post__read-more{font-weight:700;font-size:14px}
.elementor-field-group{padding:0 8px 16px}.elementor-field-label{display:block;font-weight:600;font-size:14px;margin-bottom:6px;color:var(--gtc-navy)}
.elementor-field{width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--gtc-ice-2);font:inherit;background:#fff}
.elementor-form .elementor-button{width:100%;border:0;color:#fff;cursor:pointer}
.pv-map iframe{width:100%;height:480px;border:0;display:block;filter:grayscale(.3)}
.elementor-widget-image img{display:block}
.pv-banner{position:fixed;left:16px;bottom:16px;z-index:9999;background:#061823;color:#fff;font:600 12px/1.4 Inter,sans-serif;padding:8px 14px;border-radius:999px;opacity:.85}
"""


def page_doc(fname, title, desc, body, lang, active, other):
    return f'''<!DOCTYPE html>
<html lang="{"es-MX" if lang == "es" else "en"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap">
<link rel="stylesheet" href="assets/vendor/swiper/swiper-bundle.min.css"><link rel="stylesheet" href="assets/css/gentec.css"><style>{CSS_EXTRA}</style>
<link rel="icon" href="assets/img/icono-gentec.png"></head>
<body class="gtc-site">{header(lang, active, other)}<main id="content">{body}</main>{footer(lang)}
<div class="pv-banner">Vista previa · GENTEC México</div>
<script src="assets/vendor/swiper/swiper-bundle.min.js"></script><script>window.gtcData={{lang:"{lang}"}};</script><script src="assets/js/gentec.js"></script></body></html>'''


def write(fname, doc):
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def other_file(fname):
    if fname.startswith("en-"):
        return fname[3:] if not fname.startswith("en-home") else "index.html"
    return "en-" + fname


def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for sub in ("css", "js", "img", "productos", "vendor"):
        shutil.copytree(os.path.join(THEME, "assets", sub), os.path.join(OUT, "assets", sub))

    pairs = {}
    for (g, l), f in FILES.items():
        pairs.setdefault(g, {})[l] = f

    for builder in PAGES:
        for lang in ("es", "en"):
            d = builder(lang)
            fname = FILES[(d["group"], lang)]
            other = pairs[d["group"]]["en" if lang == "es" else "es"]
            body = render(mark_inner(d["elements"]), lang)
            write(fname, page_doc(fname, d["rm_title"], d["rm_desc"], body, lang, d["group"], other))

    for lang in ("es", "en"):
        oth = "en" if lang == "es" else "es"
        L = (lambda a, b: a if lang == "es" else b)
        crumbs = '<a href="%s">%s</a> / <a href="%s">%s</a>' % (FILES[("home", lang)], L("Inicio", "Home"), FILES[("catalogo", lang)], L("Catálogo", "Catalog"))
        # Líneas
        for g, Ln in LINES.items():
            t = Ln[lang]
            prods = [s for s, p in PRODS.items() if p["group"] == g][:24]
            body = f'''<div class="gtc-archive"><header class="gtc-page-hero gtc-page-hero--cat"><div class="gtc-page-hero__bg gtc-parallax" style="background-image:url('assets/img/{Ln["hero"]}')"></div><canvas class="gtc-molecules" aria-hidden="true"></canvas>
<div class="gtc-container gtc-page-hero__inner"><nav class="gtc-crumbs gtc-crumbs--light">{crumbs}</nav><p class="gtc-kicker gtc-reveal">{L("Catálogo GENTEC®", "GENTEC® Catalog")}</p><h1 class="gtc-reveal">{e(t["name"])}</h1><div class="gtc-page-hero__text gtc-reveal"><p>{e(t["desc"])}</p></div></div></header>
<div class="gtc-container gtc-archive__body"><section><h2 class="gtc-h-sm">{L("Categorías", "Categories")}</h2>{sc_categorias(g, lang)}</section>
<section><h2 class="gtc-h-sm">{L("Productos de ", "")}{e(t["name"])}{"" if lang == "es" else " products"}</h2><div class="gtc-pgrid gtc-stagger">{"".join(product_card(s, lang) for s in prods)}</div></section>
<section class="gtc-cta-band gtc-reveal"><div><p class="gtc-kicker">{L("¿No encuentras tu modelo?", "Can't find your model?")}</p><h2>{L("Te lo conseguimos directo de fábrica", "We source it factory-direct")}</h2></div><a class="gtc-btn" href="{FILES[("contacto", lang)]}#cotizar">{L("Solicitar cotización", "Request a quote")}</a></section></div></div>'''
            write(line_file(g, lang), page_doc(line_file(g, lang), t["name"] + " | GENTEC México", t["desc"], body, lang, "catalogo", line_file(g, oth)))
        # Categorías
        for c in CAT["cats"]:
            t = c[lang]
            Ln = LINES[c["group"]]
            bul = "".join("<li>%s</li>" % e(b) for b in t["bullets"]) if t["bullets"] else ""
            body = f'''<div class="gtc-archive"><header class="gtc-page-hero gtc-page-hero--cat"><div class="gtc-page-hero__bg gtc-parallax" style="background-image:url('assets/img/{Ln["hero"]}')"></div><canvas class="gtc-molecules" aria-hidden="true"></canvas>
<div class="gtc-container gtc-page-hero__inner"><nav class="gtc-crumbs gtc-crumbs--light">{crumbs} / <a href="{line_file(c["group"], lang)}">{e(Ln[lang]["name"])}</a></nav><p class="gtc-kicker gtc-reveal">{e(Ln[lang]["name"])}</p><h1 class="gtc-reveal">{e(t["name"])}</h1><div class="gtc-page-hero__text gtc-reveal"><p>{e(t["desc"])}</p>{"<ul>" + bul + "</ul>" if bul else ""}</div></div></header>
<div class="gtc-container gtc-archive__body"><section><h2 class="gtc-h-sm">{L("Productos de ", "")}{e(t["name"])}{"" if lang == "es" else " products"}</h2><div class="gtc-pgrid gtc-stagger">{"".join(product_card(s, lang) for s in c["products"])}</div></section>
<section class="gtc-cta-band gtc-reveal"><div><p class="gtc-kicker">{L("¿No encuentras tu modelo?", "Can't find your model?")}</p><h2>{L("Te lo conseguimos directo de fábrica", "We source it factory-direct")}</h2></div><a class="gtc-btn" href="{FILES[("contacto", lang)]}#cotizar">{L("Solicitar cotización", "Request a quote")}</a></section></div></div>'''
            write(cat_file(c["key"], lang), page_doc(cat_file(c["key"], lang), t["name"] + " | GENTEC México", t["desc"], body, lang, "catalogo", cat_file(c["key"], oth)))
        # Productos
        for slug, p in PRODS.items():
            d = p[lang]
            c = CATS[p["cats"][0]]
            imgs = ["assets/productos/" + p["featured"]] + p["image_urls"][1:6]
            thumbs = "".join('<button type="button" class="gtc-product__thumb%s" data-full="%s"><img src="%s" alt="" loading="lazy"></button>' % (" is-active" if i == 0 else "", u, u) for i, u in enumerate(imgs)) if len(imgs) > 1 else ""
            chips = "".join('<span class="gtc-chip">%s</span>' % e(o) for o in d["options"])
            opts = '<div class="gtc-product__opts"><p class="gtc-product__opts-label">%s</p><div class="gtc-chips">%s</div></div>' % (e(d["options_label"] or L("Presentaciones disponibles", "Available configurations")), chips) if chips else ""
            model = '<li><span>%s</span><b class="gtc-mono">%s</b></li>' % (L("Modelo / Serie", "Model / Series"), e(p["model"])) if p["model"] else ""
            rel = [s for s in c["products"] if s != slug][:4]
            body = f'''<div class="gtc-product"><div class="gtc-product__top"><div class="gtc-container"><nav class="gtc-crumbs">{crumbs} / <a href="{cat_file(c["key"], lang)}">{e(c[lang]["name"])}</a></nav>
<div class="gtc-product__grid"><div class="gtc-product__gallery gtc-reveal-left"><div class="gtc-product__stage gtc-zoom-stage"><img src="{imgs[0]}" alt="{e(d["name"])}" class="gtc-product__main"><span class="gtc-product__badge">GENTEC®</span></div>{'<div class="gtc-product__thumbs">' + thumbs + '</div>' if thumbs else ''}</div>
<div class="gtc-product__info gtc-reveal-right"><a class="gtc-kicker" href="{cat_file(c["key"], lang)}">{e(c[lang]["name"])}</a><h1 class="gtc-product__title">{e(d["name"])}</h1>
<ul class="gtc-product__facts"><li><span>{L("Marca", "Brand")}</span><b>{e(p["brand"])}</b></li>{model}<li><span>{L("Origen", "Origin")}</span><b>{L("Directo de fábrica · Genstar Technologies", "Factory direct · Genstar Technologies")}</b></li><li><span>{L("Envío", "Shipping")}</span><b>{L("A toda la República Mexicana", "Nationwide across Mexico")}</b></li></ul>
<p class="gtc-product__lead">{e(d["excerpt"])}</p>{opts}
<div class="gtc-product__ctas"><a class="gtc-btn" href="https://wa.me/5216645995242" target="_blank" rel="noopener">{L("Cotizar por WhatsApp", "Quote on WhatsApp")}</a><a class="gtc-btn gtc-btn--ghost" href="{FILES[("contacto", lang)]}#cotizar">{L("Solicitar cotización", "Request a quote")}</a></div>
<ul class="gtc-product__trust"><li>{L("Fabricado en plantas ISO 9001 · ISO 13485", "Made in ISO 9001 · ISO 13485 plants")}</li><li>{L("Precios directos de fábrica", "Factory-direct pricing")}</li></ul></div></div></div></div>
<section class="gtc-container gtc-product__body"><div class="gtc-product__content gtc-reveal"><h2>{L("Descripción y especificaciones", "Description & specifications")}</h2>{d["content"]}</div>
<aside class="gtc-product__aside gtc-glass gtc-reveal"><p class="gtc-kicker">{L("Asesoría técnica", "Technical advice")}</p><h3>{L("¿Necesitas una configuración especial?", "Need a custom configuration?")}</h3><p>{L("Proyectos a la medida y pedidos de mayoreo. Te ayudamos a elegir conexión, rango de presión y materiales.", "Custom projects and wholesale orders. We help you choose connection, pressure range and materials.")}</p><p><a href="tel:+526645995242">664 599 5242</a><br><a href="mailto:contacto@specialgasaccesories.com">contacto@specialgasaccesories.com</a></p></aside></section>
{('<section class="gtc-container gtc-related"><p class="gtc-kicker">' + L("También te puede interesar", "You may also need") + '</p><h2>' + e(c[lang]["name"]) + '</h2><div class="gtc-pgrid gtc-stagger">' + "".join(product_card(s, lang) for s in rel) + '</div></section>') if rel else ''}</div>'''
            write(prod_file(slug, lang), page_doc(prod_file(slug, lang), d["seo_title"], d["seo_desc"], body, lang, "catalogo", prod_file(slug, oth)))
        # Blog
        for po in POSTS:
            d = po[lang]
            content = re.sub(r'href="(/[^"]*)"', lambda m: 'href="%s"' % fix_href(m.group(1), lang), d["content"])
            body = f'''<article class="gtc-single"><header class="gtc-page-hero"><div class="gtc-page-hero__bg" style="background-image:url('assets/img/{po["featured"]}')"></div><div class="gtc-container"><nav class="gtc-crumbs gtc-crumbs--light"><a href="{FILES[("home", lang)]}">{L("Inicio", "Home")}</a> / <a href="{FILES[("blog", lang)]}">Blog</a></nav><p class="gtc-kicker">Blog</p><h1>{e(d["title"])}</h1><p class="gtc-page-hero__text">{e(d["excerpt"])}</p></div></header>
<div class="gtc-container gtc-single__body" style="max-width:860px;padding-block:70px">{content}</div></article>'''
            write(post_file(po, lang), page_doc(post_file(po, lang), d["rm_title"], d["rm_desc"], body, lang, "blog", post_file(po, oth)))
    n = len(os.listdir(OUT))
    print("Vista previa:", OUT, "|", n, "archivos")


if __name__ == "__main__":
    build()
