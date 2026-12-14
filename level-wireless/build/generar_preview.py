# -*- coding: utf-8 -*-
"""Vista previa estática del sitio Level Wireless.

Renderiza el MISMO JSON de Elementor que va en el XML (paginas.py) a HTML con el CSS/JS
del tema, para revisar el diseño sin instalar WordPress.

Salidas:
  preview/*.html        -> abrir localmente (usa ../tema/level-wireless/assets)
  build/_artifact/      -> la misma vista con los assets copiados (para publicar)

Uso:  python3 build/generar_preview.py
"""
import html as H
import os
import re
import shutil
from datetime import datetime

from elementor import PH, mark_inner
from paginas import PAGES, SLUGS, U, ADDRESS, PHONE, TEL, EMAIL
from contenido_blog import POSTS, CATEGORIAS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEME = os.path.join(ROOT, "tema", "level-wireless")
CAT = dict(CATEGORIAS)
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

ICON = {
    "whatsapp": '<path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1l-.9 1.2c-.2.2-.4.2-.6.1a8.2 8.2 0 0 1-4-3.5c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.2-.3-.3-.6-.4ZM12 2a10 10 0 0 0-8.6 15l-1.4 5 5.2-1.4A10 10 0 1 0 12 2Z"/>',
    "facebook": '<path d="M14 9h3V5h-3c-2.8 0-4 1.7-4 4.3V11H7v4h3v9h4v-9h3l.6-4H14V9.6c0-.4.3-.6.6-.6Z"/>',
    "instagram": '<path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10Zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4ZM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4ZM21.9 7c-.1-1.6-.4-3-1.6-4.2S17.6 1.2 16 1.1C14.4 1 9.6 1 8 1.1 6.4 1.2 5 1.5 3.8 2.7S1.2 5.4 1.1 7C1 8.6 1 13.4 1.1 15c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.6.1 6.4.1 8 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.6.1-6.4 0-8Z"/>',
    "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/>',
    "phone": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.2 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6a1 1 0 0 1-.3 1l-2.2 2.2Z"/>',
    "mail": '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2Zm0 4-8 5-8-5V6l8 5 8-5v2Z"/>',
    "clock": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.2 14.2L11 13V7h1.5v5.2l4.5 2.7-.8 1.3Z"/>',
}


def svg(n):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICON[n]


def esc(s):
    return H.escape(s, quote=True)


def fecha(d):
    dt = datetime.strptime(d, "%Y-%m-%d %H:%M:%S")
    return "%d de %s de %d" % (dt.day, MESES[dt.month - 1], dt.year)


# ------------------------------------------------------------------ Elementor -> HTML
def sz(v):
    return "%s%s" % (v["size"], v.get("unit", "px")) if isinstance(v, dict) else str(v)


def render_container(el, depth):
    s = el["settings"]
    row = s.get("flex_direction") == "row"
    st = ["display:flex", "flex-direction:%s" % ("row" if row else "column")]
    if s.get("flex_wrap") == "wrap":
        st.append("flex-wrap:wrap")
    gap = s["flex_gap"]["size"] if "flex_gap" in s else (20 if depth else 0)
    st.append("gap:%spx" % gap)
    if s.get("flex_justify_content"):
        st.append("justify-content:%s" % s["flex_justify_content"])
    if s.get("flex_align_items"):
        st.append("align-items:%s" % s["flex_align_items"])
    outer = []
    if "width" in s:
        w, wt = s["width"]["size"], s.get("width_tablet", {}).get("size", 100)
        outer.append("--w:%s%%;--wt:%s%%" % (w, wt))
    p = s.get("padding")
    if p and any(p[k] != "0" for k in ("top", "right", "bottom", "left")):
        outer.append("padding:%s%s %s%s %s%s %s%s" % (p["top"], p["unit"], p["right"], p["unit"], p["bottom"], p["unit"], p["left"], p["unit"]))
    if s.get("min_height"):
        outer.append("min-height:%s" % sz(s["min_height"]))
    if s.get("background_image"):
        outer.append("background-image:url('%s');background-size:cover;background-position:center" % s["background_image"]["url"])
    if s.get("boxed_width"):
        outer.append("--boxed:%s" % sz(s["boxed_width"]))
    cls = "e-con %s %s %s" % ("e-parent" if depth == 0 else "e-child", ("lvp-row" + (" lvp-mrow" if s.get("flex_direction_mobile") == "row" else "")) if row else "", s.get("css_classes", ""))
    inner = "".join(render(c, depth + 1) for c in el["elements"])
    tag, attrs = "div", ""
    if s.get("html_tag") == "a":
        tag, attrs = "a", ' href="%s"' % esc(s["link"]["url"])
    if s.get("_element_id"):
        attrs += ' id="%s"' % s["_element_id"]
    flex = ";".join(st)
    if s.get("content_width") == "boxed":
        return '<%s class="%s e-con-boxed" style="%s"%s><div class="e-con-inner" style="%s">%s</div></%s>' % (
            tag, cls, ";".join(outer), attrs, flex, inner, tag)
    return '<%s class="%s e-con-full" style="%s"%s>%s</%s>' % (tag, cls, ";".join(outer + [flex]), attrs, inner, tag)


def fa(icon):
    return '<i class="%s" aria-hidden="true"></i>' % icon["value"]


def alt_of(url):
    return url.rsplit("/", 1)[-1].rsplit(".", 1)[0].replace("-", " ").capitalize()


def wrap(t, s, body):
    style = ""
    if s.get("align"):
        style = ' style="text-align:%s"' % s["align"]
    return '<div class="elementor-element elementor-widget elementor-widget-%s %s"%s><div class="elementor-widget-container">%s</div></div>' % (
        t, s.get("_css_classes", ""), style, body)


def carousel_html():
    from paginas import SERVICES_CAROUSEL
    arrow = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>'
    chev = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'
    n = len(SERVICES_CAROUSEL)
    slides = "".join(
        '<a class="swiper-slide lvw-svc-slide" href="%s"><img src="%s" alt="%s" loading="lazy" decoding="async"><span class="lvw-svc-slide__go">%s</span>'
        '<span class="lvw-svc-slide__body"><span class="lvw-svc-slide__num">%02d <i>/ %02d</i></span><span class="lvw-svc-slide__title">%s</span><span class="lvw-svc-slide__text">%s</span></span></a>'
        % (U(g), PH + f, esc(t), arrow, i + 1, n, esc(t), esc(d)) for i, (f, t, d, g) in enumerate(SERVICES_CAROUSEL))
    return ('<div class="lvw-svc-carousel"><div class="swiper"><div class="swiper-wrapper">%s</div></div><div class="lvw-svc-carousel__bar"><div class="lvw-svc-carousel__progress"></div><div class="lvw-svc-carousel__nav">'
            '<button type="button" class="lvw-svc-carousel__prev" aria-label="Servicio anterior">%s</button><button type="button" class="lvw-svc-carousel__next" aria-label="Servicio siguiente">%s</button></div></div></div>'
            % (slides, chev % "m15 18-6-6 6-6", chev % "m9 18 6-6-6-6"))


def office_map_html():
    """Igual que lvw_office_map_html() del tema."""
    from paginas import WA
    ext = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>'
    maps = "https://www.google.com/maps/search/?api=1&query=Blvd.+Gustavo+Diaz+Ordaz+12415+El+Paraiso+Tijuana"
    waze = "https://waze.com/ul?q=Blvd.%20Gustavo%20D%C3%ADaz%20Ordaz%2012415%2C%20Fracc.%20El%20Para%C3%ADso%2C%2022106%20Tijuana%2C%20B.C.&navigate=yes"
    wa = WA.split("?")[0] + "?text=Hola%20Level%20Wireless%2C%20quiero%20visitar%20sus%20oficinas."
    return ('<div class="lvw-mapcard"><img class="lvw-mapcard__bg" src="%smapa-oficinas-level-wireless-tijuana.jpg" alt="Mapa de ubicación de las oficinas de Level Wireless en Tijuana" width="1400" height="920" loading="lazy" decoding="async">'
            '<a class="lvw-mapcard__pin" href="%s" target="_blank" rel="noopener" aria-label="Ver en Google Maps"><span class="lvw-mapcard__tag">Level Wireless</span><i></i></a>'
            '<div class="lvw-mapcard__info"><b>Blvd. Gustavo Díaz Ordaz 12415, Int. 4M-6ª</b><span>Fracc. El Paraíso, 22106 Tijuana, B.C.</span><div class="lvw-mapcard__links">'
            '<a href="%s" target="_blank" rel="noopener">Google Maps %s</a><a href="%s" target="_blank" rel="noopener">Waze %s</a><a class="is-wa" href="%s" target="_blank" rel="noopener">WhatsApp %s</a></div></div></div>'
            % (PH, H.escape(maps), H.escape(maps), ext, H.escape(waze), ext, H.escape(wa), ext))


def shortcode_html(sc):
    if sc.startswith("[lvw_servicios_carrusel"):
        return carousel_html()
    if sc.startswith("[lvw_mapa_oficinas"):
        return office_map_html()
    m = re.match(r"\[lvw_marquee items=['“\"](.*?)['”\"]\]", sc)
    if m or sc.startswith("[lvw_marquee"):
        items = m.group(1).split(",") if m else []
        return '<div class="lvw-marquee" aria-hidden="true"><div class="lvw-marquee__track">%s</div></div>' % "".join(
            '<span class="lvw-marquee__item">%s</span>' % esc(i.strip()) for i in items)
    m = re.match(r"\[lvw_info field=['\"]?(\w+)", sc)
    if m:
        return {"phone": '<a href="%s">%s</a>' % (TEL, PHONE), "email": '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL),
                "address": ADDRESS, "sla": "99.85%"}.get(m.group(1), "")
    return ""


def render_posts(s):
    n = s.get("cards_posts_per_page", 3)
    cards = []
    for p in sorted(POSTS, key=lambda x: x["date"], reverse=True)[:n]:
        cards.append(
            '<article class="elementor-post"><div class="elementor-post__card">'
            '<a class="elementor-post__thumbnail__link" href="%(u)s"><div class="elementor-post__thumbnail"><img src="%(img)s" alt="%(t)s" loading="lazy"></div></a>'
            '<div class="elementor-post__badge">%(cat)s</div>'
            '<div class="elementor-post__text"><h3 class="elementor-post__title"><a href="%(u)s">%(t)s</a></h3>'
            '<div class="elementor-post__excerpt"><p>%(ex)s</p></div>'
            '<a class="elementor-post__read-more" href="%(u)s">Leer artículo »</a></div>'
            '<div class="elementor-post__meta-data"><span class="elementor-post-date">%(d)s</span></div></div></article>'
            % {"u": "/%s/" % p["slug"], "img": PH + p["featured"], "t": esc(p["title"]), "cat": CAT[p["cat"]],
               "ex": esc(p["excerpt"]), "d": fecha(p["date"])})
    out = '<div class="elementor-posts-container elementor-posts elementor-grid lvp-grid">%s</div>' % "".join(cards)
    if s.get("pagination_type"):
        out += '<nav class="elementor-pagination"><span class="page-numbers current">1</span><a class="page-numbers" href="#">2</a><a class="page-numbers next" href="#">Siguiente »</a></nav>'
    return out


def render_form(s):
    f = []
    for fl in s["form_fields"]:
        t, req = fl["field_type"], ' required' if fl.get("required") else ""
        if t == "honeypot":
            continue  # en WordPress lo oculta Elementor
        lab = '<label class="elementor-field-label" for="f-%s">%s</label>' % (fl["custom_id"], esc(fl["field_label"]))
        if t == "select":
            ctrl = '<div class="elementor-select-wrapper"><select id="f-%s" class="elementor-field elementor-field-textual"%s><option value="">Selecciona una opción</option>%s</select></div>' % (
                fl["custom_id"], req, "".join("<option>%s</option>" % esc(o) for o in fl["field_options"].split("|")))
        elif t == "textarea":
            ctrl = '<textarea id="f-%s" class="elementor-field elementor-field-textual" rows="4" placeholder="%s"></textarea>' % (fl["custom_id"], esc(fl["placeholder"]))
        elif t == "acceptance":
            lab = ""
            ctrl = '<label class="lvp-accept"><input type="checkbox"%s> %s</label>' % (req, esc(fl["acceptance_text"]))
        else:
            ctrl = '<input id="f-%s" type="%s" class="elementor-field elementor-field-textual" placeholder="%s"%s>' % (fl["custom_id"], t, esc(fl["placeholder"]), req)
        f.append('<div class="elementor-field-group elementor-column elementor-field-type-%s" style="--fw:%s%%">%s%s</div>' % (t, fl["width"], lab, ctrl))
    f.append('<div class="elementor-field-group elementor-column elementor-field-type-submit" style="--fw:100%%"><button type="submit" class="elementor-button elementor-size-md"><span class="elementor-button-text">%s</span></button></div>' % esc(s["button_text"]))
    return '<form class="elementor-form" onsubmit="event.preventDefault();this.querySelector(\'.lvp-ok\').hidden=false"><div class="elementor-form-fields-wrapper">%s</div><div class="elementor-message elementor-message-success lvp-ok" hidden>%s</div></form>' % ("".join(f), esc('Vista previa: en WordPress este formulario envía la solicitud a info@levelwireless.mx. Aquí no se envió nada.'))


def render_slider(s):
    slides, n = s["slides"], len(s["slides"])
    out = ['<section class="lvw-hero" data-delay="%s" aria-roledescription="carousel"><div class="swiper"><div class="swiper-wrapper">' % s["delay"]]
    for i, sl in enumerate(slides):
        tag = s["title_tag"] if i == 0 else "h2"
        chips = [c.strip() for c in sl["chips"].split(",") if c.strip()]
        out.append(
            '<div class="swiper-slide" role="group" aria-label="%d / %d"><div class="lvw-hero__depth"><div class="lvw-hero__bg" style="background-image:url(\'%s\');background-position:%s"></div></div>'
            '<div class="lvw-hero__shade"></div><div class="lvw-hero__content"><div class="lvw-hero__content-inner">'
            '<p class="lvw-kicker lvw-hero__kicker lvw-anim">%s</p><%s class="lvw-hero__title">%s</%s><p class="lvw-hero__text lvw-anim">%s</p>%s'
            '<div class="lvw-hero__ctas lvw-anim"><a class="lvw-btn" href="%s">%s</a>%s</div></div></div></div>' % (
                i + 1, n, sl["image"]["url"], sl["focus"], esc(sl["kicker"]), tag, sl["title"], tag, sl["text"],
                ('<ul class="lvw-hero__chips lvw-anim">%s</ul>' % "".join("<li>%s</li>" % esc(c) for c in chips)) if chips else "",
                sl["btn_link"]["url"], esc(sl["btn_text"]),
                ('<a class="lvw-btn lvw-btn--ghost" href="%s">%s</a>' % (sl["btn2_link"]["url"], esc(sl["btn2_text"]))) if sl["btn2_text"] else ""))
    out.append('</div></div><canvas class="lvw-hero__network" aria-hidden="true"></canvas><div class="lvw-hero__ui">'
               '<div class="lvw-hero__count"><b>01</b> / %02d</div><div class="lvw-hero__progress"><i></i></div>'
               '<div class="lvw-hero__arrows"><button class="lvw-hero__arrow lvw-hero__arrow--prev" type="button" aria-label="Anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M15 5l-7 7 7 7"/></svg></button>'
               '<button class="lvw-hero__arrow lvw-hero__arrow--next" type="button" aria-label="Siguiente"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9 5l7 7-7 7"/></svg></button></div>'
               '<div class="lvw-hero__thumbs">%s</div></div><div class="lvw-hero__scroll" aria-hidden="true">%s</div></section>' % (
                   n, "".join('<button class="lvw-hero__thumb" type="button" style="background-image:url(\'%s\')" aria-label="%s"><span>%s</span></button>' % (
                       sl["image"]["url"], esc(sl["thumb_label"]), esc(sl["thumb_label"])) for sl in slides), esc(s["scroll_label"])))
    return "".join(out)


def render_widget(el):
    s, t = el["settings"], el["widgetType"]
    if t == "heading":
        tag = s.get("header_size", "h2")
        body = '<%s class="elementor-heading-title elementor-size-default">%s</%s>' % (tag, s["title"], tag)
    elif t == "text-editor":
        body = s["editor"]
    elif t == "button":
        ic = '<span class="elementor-button-icon">%s</span>' % fa(s["selected_icon"]) if s.get("selected_icon") else ""
        body = '<div class="elementor-button-wrapper"><a class="elementor-button elementor-button-link elementor-size-md" href="%s"%s><span class="elementor-button-content-wrapper"><span class="elementor-button-text">%s</span>%s</span></a></div>' % (
            esc(s["link"]["url"]), ' target="_blank" rel="noopener"' if s["link"].get("is_external") else "", esc(s["text"]), ic)
    elif t == "image":
        body = '<img src="%s" alt="%s" loading="lazy">' % (s["image"]["url"], esc(alt_of(s["image"]["url"])))
    elif t == "html":
        body = s["html"]
    elif t == "shortcode":
        body = shortcode_html(s["shortcode"])
    elif t == "counter":
        body = '<div class="elementor-counter"><div class="elementor-counter-number-wrapper"><span class="elementor-counter-number-prefix">%s</span><span class="elementor-counter-number" data-lvw-count="%s">%s</span><span class="elementor-counter-number-suffix">%s</span></div><div class="elementor-counter-title">%s</div></div>' % (
            s.get("prefix", ""), s["ending_number"], s["ending_number"], s["suffix"], esc(s["title"]))
    elif t == "icon":
        body = '<div class="elementor-icon-wrapper"><div class="elementor-icon">%s</div></div>' % fa(s["selected_icon"])
    elif t == "icon-box":
        title = esc(s["title_text"])
        if s.get("link"):
            title = '<a href="%s">%s</a>' % (esc(s["link"]["url"]), title)
        body = '<div class="elementor-icon-box-wrapper"><div class="elementor-icon-box-icon"><span class="elementor-icon">%s</span></div><div class="elementor-icon-box-content"><h3 class="elementor-icon-box-title"><span>%s</span></h3><p class="elementor-icon-box-description">%s</p></div></div>' % (
            fa(s["selected_icon"]), title, s["description_text"])
    elif t == "icon-list":
        li = []
        for it in s["icon_list"]:
            inner = '<span class="elementor-icon-list-icon">%s</span><span class="elementor-icon-list-text">%s</span>' % (fa(it["selected_icon"]), it["text"])
            if it.get("link"):
                inner = '<a href="%s">%s</a>' % (esc(it["link"]["url"]), inner)
            li.append('<li class="elementor-icon-list-item">%s</li>' % inner)
        body = '<ul class="elementor-icon-list-items">%s</ul>' % "".join(li)
    elif t == "lvw-slider-3d":
        body = render_slider(s)
    elif t == "google_maps":
        body = '<div class="elementor-custom-embed"><iframe loading="lazy" title="%s" src="https://maps.google.com/maps?q=%s&amp;t=m&amp;z=15&amp;output=embed&amp;iwloc=near" style="width:100%%;height:%spx;border:0"></iframe></div>' % (
            esc(s["address"]), H.escape(s["address"].replace(" ", "+")), s["height"]["size"])
    elif t == "accordion":
        items = []
        for i, tb in enumerate(s["tabs"]):
            items.append('<div class="elementor-accordion-item"><h3 class="elementor-tab-title%s" role="button" tabindex="0"><span class="elementor-accordion-icon"><span class="lvp-ico-c">%s</span><span class="lvp-ico-o">%s</span></span><a class="elementor-accordion-title">%s</a></h3><div class="elementor-tab-content"%s>%s</div></div>' % (
                " elementor-active" if i == 0 else "", fa(s["selected_icon"]), fa(s["selected_active_icon"]), esc(tb["tab_title"]),
                "" if i == 0 else " hidden", tb["tab_content"]))
        body = '<div class="elementor-accordion">%s</div>' % "".join(items)
    elif t == "posts":
        body = render_posts(s)
    elif t == "form":
        body = render_form(s)
    elif t == "spacer":
        body = '<div style="height:%s"></div>' % sz(s["space"])
    else:
        body = "<!-- %s -->" % t
    return wrap(t, s, body)


def render(el, depth=0):
    return render_container(el, depth) if el["elType"] == "container" else render_widget(el)


# ------------------------------------------------------------------ plantilla
MENU = [("home", "Inicio"), ("empresa", "Empresa"), ("servicios", "Servicios", [
    ("internet-dedicado", "Internet dedicado y simétrico"), ("fibra-optica", "Internet por fibra óptica"),
    ("microondas", "Enlaces por microondas"), ("satelital", "Internet satelital"),
    ("telefonia-ip", "Telefonía IP (SIP)"), ("soluciones", "Redes, Wi-Fi y videovigilancia")]),
    ("beneficios", "Beneficios"), ("cobertura", "Cobertura"), ("blog", "Blog"), ("contacto", "Contacto")]


def url(g):
    return "/" if g == "home" else "/%s/" % SLUGS[g]


def nav(current):
    out = []
    for it in MENU:
        cls = ["menu-item"]
        sub = ""
        if len(it) == 3:
            cls.append("menu-item-has-children")
            if current in [s[0] for s in it[2]]:
                cls.append("current-menu-parent")
            sub = '<ul class="sub-menu">%s</ul>' % "".join(
                '<li class="menu-item%s"><a href="%s">%s</a></li>' % (" current-menu-item" if s[0] == current else "", url(s[0]), s[1]) for s in it[2])
        if it[0] == current:
            cls.append("current-menu-item")
        out.append('<li class="%s"><a href="%s">%s</a>%s</li>' % (" ".join(cls), url(it[0]), it[1], sub))
    return '<nav class="lvw-nav" id="lvw-nav"><ul class="menu">%s</ul></nav>' % "".join(out)


def header(current, A):
    return (
        '<div class="lvw-topbar"><div class="lvw-topbar__inner"><span>%s Tijuana, B.C. · Cobertura en toda la República Mexicana</span>'
        '<span class="lvw-topbar__right"><a href="mailto:%s">%s %s</a><span>%s Soporte técnico 24/7</span></span></div></div>'
        '<header class="lvw-header"><div class="lvw-header__inner"><a class="lvw-logo" href="/" rel="home"><img src="%simg/logo-level-wireless.png" alt="Level Wireless" width="208" height="60"></a>%s'
        '<div class="lvw-header__actions"><a class="lvw-header__phone" href="%s">%s<span>%s</span></a><a class="lvw-btn lvw-btn--sm" href="/contacto/#cotizar">Cotiza ahora</a>'
        '<button class="lvw-burger" type="button" aria-controls="lvw-nav" aria-expanded="false" aria-label="Abrir menú"><span></span></button></div></div></header>'
        % (svg("pin"), EMAIL, svg("mail"), EMAIL, svg("clock"), A, nav(current), TEL, svg("phone"), PHONE))


def footer(A):
    svc = [("internet-dedicado", "Internet dedicado y simétrico"), ("fibra-optica", "Internet por fibra óptica"), ("microondas", "Enlaces por microondas"),
           ("satelital", "Internet satelital"), ("telefonia-ip", "Telefonía IP (SIP)"), ("soluciones", "Redes, Wi-Fi y videovigilancia")]
    emp = [("empresa", "Nosotros"), ("beneficios", "Beneficios"), ("cobertura", "Cobertura nacional"), ("blog", "Blog"), ("contacto", "Contacto"), ("privacidad", "Aviso de privacidad")]
    li = lambda xs: "".join('<li><a href="%s">%s</a></li>' % (url(g), t) for g, t in xs)
    return (
        '<footer class="lvw-footer"><div class="lvw-container">'
        '<div class="lvw-footer__cta"><div><p class="lvw-footer__eyebrow">¿Listo para conectar tu empresa?</p><p class="lvw-footer__cta-title">Prueba nuestro servicio <em>sin costo</em> e instálalo en 24 a 72 horas.</p></div>'
        '<div class="lvw-footer__cta-actions"><a class="lvw-btn" href="/contacto/#cotizar">Solicita tu prueba gratis</a><a class="lvw-btn lvw-btn--ghost" href="%s">%s</a></div></div><div class="lvw-footer__grid"><div>'
        '<a class="lvw-logo" href="/"><img src="%simg/logo-level-wireless-blanco.png" alt="Level Wireless" width="208" height="60"></a>'
        '<p class="lvw-footer__about">Somos tu socio estratégico en conectividad empresarial. Más de 10 años conectando empresas en México con internet dedicado, fibra óptica, microondas, satelital y telefonía IP.</p>'
        '<div class="lvw-social"><a href="https://www.facebook.com/levelwireless" target="_blank" rel="noopener" aria-label="Facebook">%s</a><a href="https://www.instagram.com/levelwirelessmx" target="_blank" rel="noopener" aria-label="Instagram">%s</a></div></div>'
        '<div><h4>Servicios</h4><ul>%s</ul></div><div><h4>Empresa</h4><ul class="menu">%s</ul></div>'
        '<div><h4>Contacto</h4><ul class="lvw-footer__contact"><li>%s<span>Blvd. Gustavo Díaz Ordaz 12415, Int. 4M-6ª, Fracc. El Paraíso, 22106 Tijuana, B.C.</span></li>'
        '<li>%s<a href="%s">%s</a></li><li>%s<a href="mailto:%s">%s</a></li><li>%s<span>Lunes a viernes de 9:00 a 18:00 h · Soporte técnico 24/7</span></li></ul></div></div>'
        '<div class="lvw-footer__bottom"><span>© 2026 Level Wireless. Todos los derechos reservados.</span><span><a href="/aviso-de-privacidad/">Aviso de privacidad</a> · Desarrollo web por Grupo Gurú</span></div></div></footer>'
        '<div class="lvw-float" aria-label="Contacto rápido"><a class="lvw-float__btn lvw-float__btn--wa" href="https://wa.me/526646410640?text=Hola%%20Level%%20Wireless%%2C%%20quiero%%20cotizar%%20internet%%20para%%20mi%%20empresa." target="_blank" rel="noopener" aria-label="WhatsApp">%s</a><a class="lvw-float__btn" href="%s" aria-label="Llamar ahora">%s</a><a class="lvw-float__cta" href="/contacto/#cotizar">¡Cotiza ahora!</a></div>'
        % (TEL, PHONE, A, svg("facebook"), svg("instagram"), li(svc), li(emp), svg("pin"), svg("phone"), TEL, PHONE, svg("mail"), EMAIL, EMAIL, svg("clock"), svg("whatsapp"), TEL, svg("phone")))


PREVIEW_CSS = """
/* Emulación mínima del layout de Elementor para la vista previa */
*,*::before,*::after{box-sizing:border-box}
body{margin:0}
.e-con{--w:100%;--wt:100%;box-sizing:border-box;position:relative;width:var(--w,100%);flex-shrink:0;max-width:100%}
.e-con-inner{width:100%;max-width:var(--boxed,1200px);margin:0 auto;box-sizing:border-box}
.e-con-boxed{display:block}
.e-con>.e-con-inner{height:100%}
.elementor-widget{width:100%;max-width:100%}
.elementor-widget-container>*:last-child{margin-bottom:0}
.elementor-widget-image img{display:block;width:100%;height:auto}
.elementor-widget-button[style*=center] .elementor-button-wrapper{justify-content:center;display:flex}
.elementor-button{display:inline-flex;align-items:center;gap:10px;text-decoration:none}
.elementor-button-content-wrapper{display:inline-flex;align-items:center;gap:10px}
.elementor-icon{display:inline-flex}
.elementor-icon-list-items{list-style:none;margin:0;padding:0}
.elementor-icon-list-item,.elementor-icon-list-item>a{display:flex;gap:10px;align-items:flex-start}
.elementor-icon-list-item+.elementor-icon-list-item{margin-top:12px}
.elementor-accordion .elementor-tab-title{cursor:pointer;display:flex;gap:14px;align-items:center;margin:0}
.elementor-accordion .lvp-ico-o,.elementor-accordion .elementor-active .lvp-ico-c{display:none}
.elementor-accordion .elementor-active .lvp-ico-o{display:inline}
.lvp-grid{display:grid;grid-template-columns:repeat(3,1fr)}
.elementor-post__card{position:relative;height:100%;display:flex;flex-direction:column}
.elementor-post__thumbnail{overflow:hidden;aspect-ratio:16/10}
.elementor-post__thumbnail img{width:100%;height:100%;object-fit:cover;display:block}
.elementor-post__badge{position:absolute;top:16px;right:16px}
.elementor-pagination{display:flex;gap:10px;justify-content:center;margin-top:40px}
.elementor-form-fields-wrapper{display:flex;flex-wrap:wrap;gap:16px}
.elementor-form .elementor-field-group{flex:0 0 calc(var(--fw) - 8px);display:flex;flex-direction:column;gap:6px}
.elementor-form .elementor-field-type-textarea,.elementor-form .elementor-field-type-acceptance,.elementor-form .elementor-field-type-submit{flex-basis:100%}
.elementor-form .elementor-field-type-submit .elementor-button{width:100%;justify-content:center}
.elementor-select-wrapper,.elementor-select-wrapper select{width:100%}
.lvp-accept{display:flex;gap:8px;align-items:center;font-size:.92rem}
@media(max-width:1024px){.e-con{width:var(--wt,100%)}.lvp-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:767px){.e-con{width:100%}.lvp-row{flex-direction:column!important}.lvp-row>.e-con-inner{flex-direction:column!important}.lvp-mrow,.lvp-mrow>.e-con-inner{flex-direction:row!important}
.lvp-grid{grid-template-columns:1fr}.elementor-form .elementor-field-group{flex-basis:100%}}
"""

PREVIEW_JS = """
document.querySelectorAll('.elementor-accordion .elementor-tab-title').forEach(function(t){
  t.addEventListener('click',function(){var c=t.nextElementSibling,open=t.classList.toggle('elementor-active');c.hidden=!open;});
});
"""


def doc(title, desc, body, current, A, prefix):
    return """<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="claude:search" content="Vista previa del sitio web de Level Wireless, proveedor de internet empresarial en Tijuana: portada con slider panorámico 3D, páginas de servicios de fibra óptica, microondas, satelital y telefonía IP, blog y contacto. Diseño oscuro azul eléctrico con animaciones.">
<meta name="description" content="%s">
<link rel="icon" href="%sfavicon/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="%sfavicon/favicon-32x32.png"><link rel="apple-touch-icon" href="%sfavicon/apple-touch-icon.png"><link rel="manifest" href="%sfavicon/site.webmanifest"><meta name="theme-color" content="#0d0f13">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700;800&family=Urbanist:wght@300;400;800&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
<link rel="stylesheet" href="%svendor/swiper/swiper-bundle.min.css">
<link rel="stylesheet" href="%scss/level.css">
<style>%s</style>
</head>
<body class="lvw-site">
%s
<main id="content">%s</main>
%s
<script src="%svendor/swiper/swiper-bundle.min.js"></script>
<script src="%sjs/level.js"></script>
<script>%s</script>
</body>
</html>
""" % (esc(title), esc(desc), A, A, A, A, A, A, PREVIEW_CSS, header(current, A), body, footer(A), A, A, PREVIEW_JS)


def fix_links(s, A):
    s = s.replace(PH, A + "img/")

    def rep(m):
        path = m.group(2)
        anchor = ""
        if "#" in path:
            path, anchor = path.split("#", 1)
            anchor = "#" + anchor
        slug = path.strip("/")
        return '%s="%s%s"' % (m.group(1), (slug or "index") + ".html", anchor)
    return re.sub(r'(href)="(/[^"]*)"', rep, s)


def post_body(p):
    content = p["content"]
    related = [r for r in POSTS if r["cat"] == p["cat"] and r is not p][:3] or [r for r in POSTS if r is not p][:3]
    words = len(re.sub("<[^>]+>", " ", content).split())
    return (
        '<div class="lvw-single"><header class="lvw-single__hero"><div class="lvw-single__hero-bg" style="background-image:url(\'%s%s\')"></div><div class="lvw-container">'
        '<nav class="rank-math-breadcrumb"><p><a href="/">Inicio</a><span class="separator"> / </span><a href="/blog/">Blog</a><span class="separator"> / </span><span class="last">%s</span></p></nav>'
        '<div class="lvw-single__meta lvw-reveal"><span>%s</span><span>%s</span><span>%d min de lectura</span></div><h1 class="lvw-reveal">%s</h1></div></header>'
        '<article class="lvw-single__body">%s<aside class="lvw-single__cta lvw-glass lvw-reveal"><p class="lvw-kicker">Conectividad empresarial</p>'
        '<h2>¿Tu empresa necesita un internet <em>que no se detenga</em>?</h2><p>Internet dedicado y simétrico, SLA de 99.85%%, instalación en 24 a 72 horas y soporte técnico 24/7. Prueba el servicio sin costo.</p>'
        '<a class="lvw-btn" href="/contacto/#cotizar">¡Cotiza ahora!</a></aside></article>'
        '<section class="lvw-related"><h2>Sigue <em>leyendo</em></h2><div class="lvw-related__grid lvw-stagger">%s</div></section></div>'
        % (PH, p["featured"], esc(p["title"]), CAT[p["cat"]], fecha(p["date"]), max(1, -(-words // 220)), esc(p["title"]), content,
           "".join('<a class="lvw-related__card" href="/%s/"><img src="%s%s" alt="" loading="lazy"><h3>%s</h3></a>' % (r["slug"], PH, r["featured"], esc(r["title"])) for r in related)))


def build(out_dir, A):
    os.makedirs(out_dir, exist_ok=True)
    for b in PAGES:
        d = b()
        els = mark_inner(d["elements"])
        body = "".join(render(e) for e in els)
        name = "index.html" if d["group"] == "home" else SLUGS[d["group"]] + ".html"
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(fix_links(doc(d["rm_title"], d["rm_desc"], body, d["group"], A, ""), A))
    for p in POSTS:
        with open(os.path.join(out_dir, p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(fix_links(doc(p["rm_title"], p["rm_desc"], post_body(p), "blog", A, ""), A))
    return sorted(os.listdir(out_dir))


if __name__ == "__main__":
    files = build(os.path.join(ROOT, "preview"), "../tema/level-wireless/assets/")
    print("preview/:", len([f for f in files if f.endswith(".html")]), "páginas")
    art = os.path.join(ROOT, "build", "_artifact")
    shutil.rmtree(art, ignore_errors=True)
    build(art, "assets/")
    shutil.copytree(os.path.join(THEME, "assets"), os.path.join(art, "assets"))
    print("build/_artifact/ listo")
