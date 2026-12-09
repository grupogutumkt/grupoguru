# -*- coding: utf-8 -*-
"""Constructores mínimos de elementos de Elementor (contenedores Flexbox + widgets).

Reglas para que el JSON viaje intacto dentro del XML de WordPress:
 - Sin comillas dobles dentro de los textos (usar comillas simples o tipográficas “ ”).
 - Sin saltos de línea dentro de los textos.
Así el JSON final no contiene barras invertidas y ningún importador las puede romper.
"""
import random

PH = "https://mct-assets.local/img/"
_rng = random.Random(1993)


def eid():
    return "%07x" % _rng.randrange(16 ** 7)


REAL = {
    "hero-gran-salon.jpg": "fachada-museo-de-cera-tijuana.jpg",
    "hero-prehispanico.jpg": "sala-historia-prehispanica.jpg",
    "hero-heroes-de-mexico.jpg": "figura-miguel-hidalgo.jpg",
    "sala-idolos-espectaculo.jpg": "sala-celebridades.jpg",
    "hero-mazmorra-terror.jpg": "sala-terror-vampiro.jpg",
    "sala-misiones-baja-california.jpg": "banner-calle-museo.jpg",
    "sala-leyendas.jpg": "figura-mahatma-gandhi.jpg",
    "visita-familiar.jpg": "fachada-entrada-museo.jpg",
    "fachada-centro-tijuana.jpg": "banner-calle-museo.jpg",
    "taller-escultor-cera.jpg": "figura-leonardo-da-vinci.jpg",
}


def img(name):
    name = REAL.get(name, name)
    return {"url": PH + name, "id": "", "alt": "", "source": "library"}


def pad(t, r=None, b=None, l=None, unit="px"):
    r = t if r is None else r
    b = t if b is None else b
    l = r if l is None else l
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": t == r == b == l}


def link(url, external=False):
    return {"url": url, "is_external": "on" if external else "", "nofollow": "", "custom_attributes": ""}


def _clean(s):
    return " ".join(s.split())


# ---------------------------------------------------------------- contenedores
def con(*children, cls="", row=False, boxed=True, width=None, gap=None, anchor=None,
        bg=None, min_h=None, justify=None, align=None, pad_=None, wrap=False, href=None,
        parallax=False, extra=None):
    s = {
        "content_width": "boxed" if boxed else "full",
        "flex_direction": "row" if row else "column",
    }
    if row:
        s["flex_direction_mobile"] = "column"
    if wrap:
        s["flex_wrap"] = "wrap"
    if cls:
        s["css_classes"] = cls
    if width is not None:
        s["width"] = {"unit": "%", "size": width}
        s["width_tablet"] = {"unit": "%", "size": 100 if width > 34 else 50}
        s["width_mobile"] = {"unit": "%", "size": 100}
    if gap is not None:
        s["flex_gap"] = {"unit": "px", "size": gap, "column": str(gap), "row": str(gap), "isLinked": True}
    if anchor:
        s["_element_id"] = anchor
    if bg:
        s.update({
            "background_background": "classic",
            "background_image": img(bg),
            "background_position": "center center",
            "background_size": "cover",
            "background_repeat": "no-repeat",
        })
        if parallax:
            s.update({
                "background_motion_fx_motion_fx_scrolling": "yes",
                "background_motion_fx_translateY_effect": "yes",
                "background_motion_fx_translateY_speed": {"unit": "px", "size": 3},
            })
    if min_h:
        s["min_height"] = {"unit": "vh", "size": min_h}
    if justify:
        s["flex_justify_content"] = justify
    if align:
        s["flex_align_items"] = align
    s["padding"] = pad_ if pad_ is not None else pad(0)
    if href:
        s["html_tag"] = "a"
        s["link"] = link(href)
    if extra:
        s.update(extra)
    return {"id": eid(), "elType": "container", "settings": s, "elements": list(children), "isInner": False}


def mark_inner(elements, depth=0, parent_row=False):
    """Marca contenedores internos y ajusta el layout para Elementor:
    un hijo con ancho en % debe ser de "ancho completo" (Elementor ignora `width` en los "en caja");
    en filas el ancho baja 3 puntos y la clase mct-row hace crecer a los hijos (flex-grow)."""
    for el in elements:
        if el["elType"] != "container":
            continue
        s = el["settings"]
        el["isInner"] = depth > 0
        row = s.get("flex_direction") == "row"
        if row and "mct-row" not in s.get("css_classes", "").split():
            s["css_classes"] = (s.get("css_classes", "") + " mct-row").strip()
        if depth > 0 and "width" in s:
            s["content_width"] = "full"
            if parent_row and not s.get("_mct_w"):
                for k in ("width", "width_tablet"):
                    if k in s and s[k]["size"] < 100:
                        s[k]["size"] = s[k]["size"] - 3
                s["_mct_w"] = "1"
        mark_inner(el["elements"], depth + 1, row)
    return elements


# ---------------------------------------------------------------- widgets
def w(wtype, settings, cls=""):
    if cls:
        settings["_css_classes"] = cls
    return {"id": eid(), "elType": "widget", "widgetType": wtype, "settings": settings, "elements": []}


def heading(title, tag="h2", cls="mct-title", align=None):
    s = {"title": _clean(title), "header_size": tag}
    if align:
        s["align"] = align
    return w("heading", s, cls)


def kicker(text, align=None):
    s = {"title": _clean(text), "header_size": "p"}
    if align:
        s["align"] = align
    return w("heading", s, "mct-kicker")


def text(html, cls=""):
    return w("text-editor", {"editor": _clean(html)}, cls)


def button(label, url, style="", align=None, external=False):
    s = {"text": label, "link": link(url, external), "size": "md"}
    if align:
        s["align"] = align
    return w("button", s, ("mct-btn " + style).strip())


def image(name, cls="mct-zoom", size="large", tilt=False):
    s = {"image": img(name), "image_size": size}
    if tilt:
        s.update({
            "motion_fx_motion_fx_mouse": "yes",
            "motion_fx_tilt_effect": "yes",
            "motion_fx_tilt_speed": {"unit": "px", "size": 4},
        })
    return w("image", s, cls)


def html(code, cls=""):
    return w("html", {"html": _clean(code)}, cls)


def shortcode(sc):
    return w("shortcode", {"shortcode": sc})


def counter(end, suffix, title):
    return w("counter", {
        "starting_number": 0, "ending_number": end, "suffix": suffix, "title": title,
        "thousand_separator": "", "duration": 2200,
    })


def icon_box(icon, title, desc, cls="mct-glass mct-feature"):
    return w("icon-box", {
        "selected_icon": {"value": icon, "library": "fa-solid"},
        "title_text": title, "description_text": _clean(desc), "title_size": "h3",
        "position": "top", "view": "default",
    }, cls)


def icon_list(items, cls="mct-list"):
    lst = []
    for ic, txt, url in items:
        it = {"_id": eid(), "text": txt, "selected_icon": {"value": ic, "library": "fa-solid"}}
        if url:
            it["link"] = link(url, url.startswith("http"))
        lst.append(it)
    return w("icon-list", {"icon_list": lst, "space_between": {"unit": "px", "size": 14}}, cls)


def slider(slides, scroll_label, delay=7000):
    rows = []
    for s in slides:
        rows.append({
            "_id": eid(), "image": img(s["img"]), "thumb_label": s["thumb"], "kicker": s["kicker"],
            "title": _clean(s["title"]), "text": _clean(s["text"]), "btn_text": s["btn"],
            "btn_link": link(s["url"]), "btn2_text": s.get("btn2", ""),
            "btn2_link": link(s.get("url2", "")), "focus": s.get("focus", "center center"),
        })
    return w("mct-slider-3d", {
        "slides": rows, "delay": delay, "show_thumbs": "yes", "show_particles": "yes",
        "title_tag": "h1", "scroll_label": scroll_label,
    })


def gmap(address, height=460):
    return w("google_maps", {
        "address": address, "zoom": {"unit": "px", "size": 16}, "height": {"unit": "px", "size": height},
    }, "mct-map")


def gallery(names, cols=3):
    return w("image-gallery", {
        "wp_gallery": [{"id": "", "url": PH + REAL.get(n, n)} for n in names],
        "thumbnail_size": "medium_large", "gallery_columns": str(cols), "gallery_columns_mobile": "1",
        "gallery_link": "file", "open_lightbox": "yes", "image_spacing": "custom",
        "image_spacing_custom": {"unit": "px", "size": 18},
    }, "mct-gallery")


def accordion(items):
    return w("accordion", {
        "tabs": [{"_id": eid(), "tab_title": q, "tab_content": "<p>" + _clean(a) + "</p>"} for q, a in items],
        "title_html_tag": "h3",
    }, "mct-accordion")


def posts(lang, per_page=3, pagination=False):
    s = {
        "_skin": "cards", "cards_columns": "3", "cards_columns_tablet": "2", "cards_columns_mobile": "1",
        "cards_posts_per_page": per_page, "cards_show_excerpt": "yes", "cards_excerpt_length": 22,
        "cards_meta_data": ["date"], "cards_show_read_more": "yes",
        "cards_read_more_text": "Leer artículo »" if lang == "es" else "Read article »",
        "cards_show_badge": "yes", "cards_badge_taxonomy": "category", "cards_thumbnail_size_size": "medium_large",
        "posts_post_type": "post", "cards_item_ratio": {"unit": "px", "size": 0.62},
    }
    if pagination:
        s["pagination_type"] = "numbers_and_prev_next"
        s["pagination_prev_label"] = "« Anterior" if lang == "es" else "« Previous"
        s["pagination_next_label"] = "Siguiente »" if lang == "es" else "Next »"
    return w("posts", s, "mct-posts")


def form(lang, name, fields, button_text, subject, success):
    ff = []
    for cid, ftype, label, ph, req, width in fields:
        ff.append({
            "_id": eid(), "custom_id": cid, "field_type": ftype, "field_label": label,
            "placeholder": ph, "required": "true" if req else "", "width": str(width),
            "width_mobile": "100",
        })
    return w("form", {
        "form_name": name, "form_fields": ff, "button_text": button_text, "button_width": "100",
        "submit_actions": ["email"], "email_to": "info@museodeceratijuana.com",
        "email_subject": subject, "email_content": "[all-fields]",
        "success_message": success, "show_labels": "yes", "mark_required": "yes",
        "button_size": "md",
    }, "mct-form")


def spacer(h=30):
    return w("spacer", {"space": {"unit": "px", "size": h}})


# ---------------------------------------------------------------- render a HTML de respaldo
def to_fallback_html(elements):
    out = []
    for el in elements:
        if el["elType"] == "widget":
            s, t = el["settings"], el["widgetType"]
            if t == "heading":
                tag = s.get("header_size", "h2")
                out.append("<%s>%s</%s>" % (tag, s["title"], tag))
            elif t == "text-editor":
                out.append(s["editor"])
            elif t == "mct-slider-3d":
                for i, sl in enumerate(s["slides"]):
                    tag = "h1" if i == 0 else "h2"
                    out.append("<%s>%s</%s><p>%s</p>" % (tag, sl["title"], tag, sl["text"]))
            elif t == "icon-box":
                out.append("<h3>%s</h3><p>%s</p>" % (s["title_text"], s["description_text"]))
            elif t == "accordion":
                for tb in s["tabs"]:
                    out.append("<h3>%s</h3>%s" % (tb["tab_title"], tb["tab_content"]))
        else:
            out.append(to_fallback_html(el["elements"]))
    return "\n".join(x for x in out if x)
