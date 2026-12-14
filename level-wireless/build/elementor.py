# -*- coding: utf-8 -*-
"""Constructores de elementos de Elementor (contenedores Flexbox + widgets) para Level Wireless.

Reglas para que el JSON viaje intacto dentro del XML de WordPress:
 - Sin comillas dobles dentro de los textos (usar comillas simples o tipográficas “ ”).
 - Sin saltos de línea dentro de los textos.
Así el JSON final no contiene barras invertidas y ningún importador las puede romper.
"""
import random

PH = "https://lvw-assets.local/img/"
_rng = random.Random(2014)


def eid():
    return "%07x" % _rng.randrange(16 ** 7)


def img(name):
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
        parallax=False, extra=None, width_tablet=None):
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
        s["width_tablet"] = {"unit": "%", "size": width_tablet if width_tablet else (100 if width > 34 else 48)}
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
    - Un contenedor hijo con ancho en % debe ser de "ancho completo" (Elementor ignora `width` en los "en caja").
    - En filas, el ancho se reduce 3 puntos y la clase lvw-row hace crecer a los hijos (flex-grow), así el gap
      nunca empuja una columna a la siguiente línea.
    """
    for el in elements:
        if el["elType"] != "container":
            continue
        s = el["settings"]
        el["isInner"] = depth > 0
        row = s.get("flex_direction") == "row"
        if row and "lvw-row" not in s.get("css_classes", "").split():
            s["css_classes"] = (s.get("css_classes", "") + " lvw-row").strip()
        if depth > 0 and "width" in s:
            s["content_width"] = "full"
            if parent_row and not s.get("_lvw_w"):
                for k in ("width", "width_tablet"):
                    if k in s and s[k]["size"] < 100:
                        s[k]["size"] = s[k]["size"] - 3
                s["_lvw_w"] = "1"
        mark_inner(el["elements"], depth + 1, row)
    return elements


# ---------------------------------------------------------------- widgets
def w(wtype, settings, cls=""):
    if cls:
        settings["_css_classes"] = cls
    return {"id": eid(), "elType": "widget", "widgetType": wtype, "settings": settings, "elements": []}


_TITULOS = None


def _titulo_logo(title, tag):
    """Títulos principales estilo logo: parte en negrita + parte ligera (<em>).
    El mapa vive en el tema (inc/data/titulos.json) y lo usa también la migración PHP."""
    global _TITULOS
    if tag not in ("h1", "h2"):
        return title
    if _TITULOS is None:
        import json, os
        f = os.path.join(os.path.dirname(__file__), "..", "tema", "level-wireless", "inc", "data", "titulos.json")
        _TITULOS = json.load(open(f, encoding="utf-8"))
    return _TITULOS.get(title, title)


def heading(title, tag="h2", cls="lvw-title", align=None):
    title = _titulo_logo(title, tag)
    s = {"title": _clean(title), "header_size": tag}
    if align:
        s["align"] = align
    return w("heading", s, cls)


def kicker(text, center=False):
    s = {"title": _clean(text), "header_size": "p"}
    if center:
        s["align"] = "center"
    return w("heading", s, "lvw-kicker" + (" lvw-kicker--center" if center else ""))


def text(html_, cls=""):
    return w("text-editor", {"editor": _clean(html_)}, cls)


def button(label, url, style="", align=None, external=False, icon=None):
    s = {"text": label, "link": link(url, external), "size": "md"}
    if align:
        s["align"] = align
    if icon:
        s["selected_icon"] = {"value": icon, "library": "fa-solid"}
        s["icon_align"] = "right"
    return w("button", s, ("lvw-btnw " + style).strip())


def image(name, cls="lvw-img", size="large", tilt=False, alt=""):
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


def counter(end, suffix, title, prefix=""):
    return w("counter", {
        "starting_number": 0, "ending_number": end, "suffix": suffix, "prefix": prefix, "title": title,
        "thousand_separator": "", "duration": 2200,
    }, "lvw-stat")


def icon(ic, cls="lvw-card__icon"):
    return w("icon", {"selected_icon": {"value": ic, "library": "fa-solid"}, "align": "left"}, cls)


def icon_box(ic, title, desc, cls="lvw-feature", url=None):
    s = {
        "selected_icon": {"value": ic, "library": "fa-solid"},
        "title_text": title, "description_text": _clean(desc), "title_size": "h3",
        "position": "top", "view": "default",
    }
    if url:
        s["link"] = link(url)
    return w("icon-box", s, cls)


def icon_list(items, cls="lvw-list"):
    lst = []
    for it in items:
        if isinstance(it, str):
            ic, txt, url = "fas fa-check", it, None
        else:
            ic, txt, url = it
        row = {"_id": eid(), "text": txt, "selected_icon": {"value": ic, "library": "fa-solid"}}
        if url:
            row["link"] = link(url, url.startswith("http"))
        lst.append(row)
    return w("icon-list", {"icon_list": lst, "space_between": {"unit": "px", "size": 12}}, cls)


def slider(slides, scroll_label="Desliza para explorar", delay=7000):
    rows = []
    for s in slides:
        rows.append({
            "_id": eid(), "image": img(s["img"]), "thumb_label": s["thumb"], "kicker": s["kicker"],
            "title": _clean(s["title"]), "text": _clean(s["text"]), "chips": s.get("chips", ""),
            "btn_text": s["btn"], "btn_link": link(s["url"]), "btn2_text": s.get("btn2", ""),
            "btn2_link": link(s.get("url2", "")), "focus": s.get("focus", "center center"),
        })
    return w("lvw-slider-3d", {
        "slides": rows, "delay": delay, "show_thumbs": "yes", "show_network": "yes",
        "title_tag": "h1", "scroll_label": scroll_label,
    })


def gmap(address, height=460):
    return w("google_maps", {
        "address": address, "zoom": {"unit": "px", "size": 15}, "height": {"unit": "px", "size": height},
    }, "lvw-map")


def accordion(items):
    return w("accordion", {
        "tabs": [{"_id": eid(), "tab_title": q, "tab_content": "<p>" + _clean(a) + "</p>"} for q, a in items],
        "title_html_tag": "h3",
        "selected_icon": {"value": "fas fa-plus", "library": "fa-solid"},
        "selected_active_icon": {"value": "fas fa-minus", "library": "fa-solid"},
    }, "lvw-accordion")


def posts(per_page=3, pagination=False):
    s = {
        "_skin": "cards", "cards_columns": "3", "cards_columns_tablet": "2", "cards_columns_mobile": "1",
        "cards_posts_per_page": per_page, "cards_show_excerpt": "yes", "cards_excerpt_length": 22,
        "cards_meta_data": ["date"], "cards_show_read_more": "yes",
        "cards_read_more_text": "Leer artículo »",
        "cards_show_badge": "yes", "cards_badge_taxonomy": "category", "cards_thumbnail_size_size": "medium_large",
        "posts_post_type": "post", "cards_item_ratio": {"unit": "px", "size": 0.62},
    }
    if pagination:
        s["pagination_type"] = "numbers_and_prev_next"
        s["pagination_prev_label"] = "« Anterior"
        s["pagination_next_label"] = "Siguiente »"
    return w("posts", s, "lvw-posts")


SERVICE_OPTIONS = "Internet dedicado y simétrico|Internet por fibra óptica|Enlace por microondas|Internet satelital|Telefonía IP (SIP)|Internet + Telefonía IP|Redes, Smart Wi-Fi o videovigilancia|Otro / asesoría"


def form(name="Cotización Level Wireless", button_text="Solicitar cotización", subject="Nueva solicitud de cotización desde levelwireless.mx"):
    fields = [
        ("name", "text", "Nombre completo", "Tu nombre", True, 50),
        ("company", "text", "Empresa", "Nombre de tu empresa", True, 50),
        ("email", "email", "Correo electrónico", "nombre@empresa.com", True, 50),
        ("phone", "tel", "Teléfono", "664 000 0000", True, 50),
        ("city", "text", "Ciudad / ubicación", "Ej. Tijuana, B.C.", True, 50),
        ("service", "select", "Servicio de interés", "", True, 50),
        ("message", "textarea", "Mensaje", "Cuéntanos cuántos usuarios, sucursales y qué velocidad necesitas", False, 100),
    ]
    ff = []
    for cid, ftype, label, ph, req, width in fields:
        f = {
            "_id": eid(), "custom_id": cid, "field_type": ftype, "field_label": label,
            "placeholder": ph, "required": "true" if req else "", "width": str(width),
            "width_mobile": "100",
        }
        if ftype == "select":
            f["field_options"] = SERVICE_OPTIONS  # "|" se convierte en saltos de línea en la configuración en un clic
        if ftype == "textarea":
            f["rows"] = 4
        ff.append(f)
    # Campo trampa nativo de Elementor Pro: invisible para personas, los robots lo llenan.
    ff.append({"_id": eid(), "custom_id": "hp_web", "field_type": "honeypot", "field_label": "Sitio web", "width": "100"})
    ff.append({"_id": eid(), "custom_id": "privacy", "field_type": "acceptance", "field_label": "Privacidad",
               "acceptance_text": "Acepto el aviso de privacidad de Level Wireless.", "required": "true", "width": "100"})
    return w("form", {
        "form_name": name, "form_fields": ff, "button_text": button_text, "button_width": "100",
        "submit_actions": ["email"], "email_to": "info@levelwireless.mx",
        "email_subject": subject, "email_content": "[all-fields]",
        "success_message": "¡Gracias! Un asesor de Level Wireless te contactará en menos de 24 horas hábiles.",
        "show_labels": "yes", "mark_required": "yes", "button_size": "md",
    }, "lvw-form")


def spacer(h=30):
    return w("spacer", {"space": {"unit": "px", "size": h}})


# ---------------------------------------------------------------- render a HTML de respaldo (post_content)
def to_fallback_html(elements):
    out = []
    for el in elements:
        if el["elType"] == "widget":
            s, t = el["settings"], el["widgetType"]
            if t == "heading" and "lvw-kicker" not in s.get("_css_classes", ""):
                tag = s.get("header_size", "h2")
                out.append("<%s>%s</%s>" % (tag, s["title"], tag))
            elif t == "text-editor":
                out.append(s["editor"])
            elif t == "lvw-slider-3d":
                for i, sl in enumerate(s["slides"]):
                    tag = "h1" if i == 0 else "h2"
                    out.append("<%s>%s</%s><p>%s</p>" % (tag, sl["title"], tag, sl["text"]))
            elif t == "icon-box":
                out.append("<h3>%s</h3><p>%s</p>" % (s["title_text"], s["description_text"]))
            elif t == "accordion":
                for tb in s["tabs"]:
                    out.append("<h3>%s</h3>%s" % (tb["tab_title"], tb["tab_content"]))
            elif t == "icon-list":
                out.append("<ul>" + "".join("<li>%s</li>" % it["text"] for it in s["icon_list"]) + "</ul>")
        else:
            out.append(to_fallback_html(el["elements"]))
    return "\n".join(x for x in out if x)
