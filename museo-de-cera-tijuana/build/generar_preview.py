# -*- coding: utf-8 -*-
"""Vista previa multipágina (HTML estático) con las fotos reales del museo.

Genera preview/*.html (documentos completos, para abrir localmente) y
build/_artifact/ (la misma vista, con index.html sin envoltura para publicar como Artifact).

Uso:  python3 build/generar_preview.py
"""
import html
import os
import re
import shutil

from contenido_blog import POSTS, CATEGORIAS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "preview")
ART = os.path.join(ROOT, "build", "_artifact")
SRC = os.path.join(ROOT, "build", "preview_src")
IMG = "assets/img/"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Museo+de+Cera+Tijuana+Calle+1a+8281"
ADDRESS = "Calle 1ª (Artículo 123) #8281, esq. Av. Madero, Zona Centro, Tijuana, B.C. 22000"


def e(s):
    return html.escape(s, quote=True)


def t(tag, es, en, cls="", attrs=""):
    c = ' class="%s"' % cls if cls else ""
    return '<%s%s%s data-en="%s">%s</%s>' % (tag, c, (" " + attrs) if attrs else "", e(en), es, tag)


def block(es, en):
    return '<div data-only="es">%s</div><div data-only="en" hidden>%s</div>' % (es, en)


def img(name, alt, cls="", lazy=True, w=None, h=None):
    dims = (' width="%d" height="%d"' % (w, h)) if w else ""
    return '<img src="%s%s" alt="%s"%s%s%s>' % (IMG, name, e(alt), dims, ' loading="lazy"' if lazy else "", (' class="%s"' % cls) if cls else "")


ICON = {
    "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/>',
    "clock": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.2 14.2L11 13V7h1.5v5.2l4.5 2.7-.8 1.3Z"/>',
    "phone": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.2 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6a1 1 0 0 1-.3 1l-2.2 2.2Z"/>',
    "mail": '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2Zm0 4-8 5-8-5V6l8 5 8-5v2Z"/>',
    "users": '<path d="M16 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm-8 0a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm0 2c-2.3 0-7 1.2-7 3.5V19h14v-2.5C15 14.2 10.3 13 8 13Zm8 0h-1a4.5 4.5 0 0 1 2 3.5V19h6v-2.5c0-2.3-4.7-3.5-7-3.5Z"/>',
    "temple": '<path d="M12 2 2 7v2h20V7L12 2ZM4 11v7h3v-7H4Zm6 0v7h4v-7h-4Zm7 0v7h3v-7h-3ZM2 20v2h20v-2H2Z"/>',
    "camera": '<path d="M9 3 7.2 5H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-3.2L15 3H9Zm3 15a5 5 0 1 1 0-10 5 5 0 0 1 0 10Zm0-2a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z"/>',
    "book": '<path d="M21 4H3a1 1 0 0 0-1 1v13a1 1 0 0 0 1 1h7a2 2 0 0 1 2 2 2 2 0 0 1 2-2h7a1 1 0 0 0 1-1V5a1 1 0 0 0-1-1Zm-10 13H4V6h7v11Zm9 0h-7V6h7v11Z"/>',
    "tag": '<path d="m21.4 11.6-9-9A2 2 0 0 0 11 2H4a2 2 0 0 0-2 2v7c0 .6.2 1.1.6 1.4l9 9c.4.4.9.6 1.4.6s1-.2 1.4-.6l7-7c.4-.4.6-.9.6-1.4s-.2-1-.6-1.4ZM6.5 8A1.5 1.5 0 1 1 8 6.5 1.5 1.5 0 0 1 6.5 8Z"/>',
    "bus": '<path d="M4 16c0 .9.4 1.7 1 2.2V20a1 1 0 0 0 1 1h1a1 1 0 0 0 1-1v-1h8v1a1 1 0 0 0 1 1h1a1 1 0 0 0 1-1v-1.8c.6-.5 1-1.3 1-2.2V6c0-3.5-3.6-4-8-4s-8 .5-8 4v10Zm3.5 1a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm9 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3ZM18 11H6V6h12v5Z"/>',
    "ghost": '<path d="M12 2a8 8 0 0 0-8 8v12l3-2 2.5 2 2.5-2 2.5 2 2.5-2 3 2V10a8 8 0 0 0-8-8Zm-3 10a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm6 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Z"/>',
    "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1L12 2Z"/>',
}


def icon(n):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICON[n]


# ------------------------------------------------------------------ navegación
NAV = [
    ("index.html", "Inicio", "Home", []),
    ("nosotros.html", "Nosotros", "About", [
        ("nosotros.html#historia", "Historia", "Our history"),
        ("nosotros.html#por-que", "¿Por qué te gustará?", "Why you will love it"),
        ("nosotros.html#arte", "El arte de la cera", "The art of wax"),
    ]),
    ("salas.html", "Salas", "Exhibits", [
        ("salas.html#historia", "Sala de Historia", "History Hall"),
        ("salas.html#politica", "Sala de Política", "Politics Hall"),
        ("salas.html#celebridades", "Sala de Celebridades", "Celebrities Hall"),
        ("salas.html#terror", "Mazmorra del Terror", "Horror Dungeon"),
    ]),
    ("galeria.html", "Galería", "Gallery", []),
    ("visita.html", "Visítanos", "Visit", [
        ("visita.html#horarios", "Horarios", "Opening hours"),
        ("visita.html#tarifas", "Tarifas", "Tickets"),
        ("visita.html#como-llegar", "Cómo llegar", "How to get here"),
        ("grupos.html", "Grupos y Escuelas", "Groups & Schools"),
        ("visita.html#faq", "Preguntas frecuentes", "FAQ"),
    ]),
    ("blog.html", "Blog", "Blog", []),
    ("contacto.html", "Contacto", "Contact", []),
]


def header(active):
    items = []
    for href, es, en, subs in NAV:
        cls = []
        if subs:
            cls.append("menu-item-has-children")
        if href == active:
            cls.append("current-menu-item")
        sub = ""
        if subs:
            sub = '<ul class="sub-menu">' + "".join('<li>%s</li>' % t("a", s_es, s_en, attrs='href="%s"' % s_h) for s_h, s_es, s_en in subs) + "</ul>"
        items.append('<li%s>%s%s</li>' % ((' class="%s"' % " ".join(cls)) if cls else "", t("a", es, en, attrs='href="%s"' % href), sub))
    return f'''<header class="mct-header" role="banner">
  <div class="mct-header__inner">
    <a class="mct-logo" href="index.html" rel="home"><img src="assets/img/logo-oficial-museo-de-cera-claro.png" alt="Museo de Cera de Tijuana" width="125" height="58"></a>
    <nav class="mct-nav" id="mct-nav"><ul class="menu">{"".join(items)}</ul></nav>
    <div class="mct-header__actions">
      <nav class="mct-lang" aria-label="Idioma / Language"><a href="#" data-lang="es" class="is-current">ES</a><a href="#" data-lang="en">EN</a></nav>
      {t("a", "Boletos", "Tickets", "mct-btn", 'href="visita.html#tarifas"')}
      <button class="mct-burger" type="button" aria-controls="mct-nav" aria-expanded="false" aria-label="Menú"><span></span></button>
    </div>
  </div>
</header>'''


def footer():
    return f'''<footer class="mct-footer" role="contentinfo">
  <div class="mct-container">
    <div class="mct-footer__grid">
      <div>
        <a class="mct-logo" href="index.html"><img src="assets/img/logo-oficial-museo-de-cera-claro.png" alt="Museo de Cera de Tijuana" width="164" height="76" loading="lazy"></a>
        {t("p", "Desde 1993, el segundo museo de cera más importante de Latinoamérica. Más de 80 figuras en el corazón del Centro de Tijuana.", "Since 1993, the second most important wax museum in Latin America. More than 80 figures in the heart of Downtown Tijuana.", attrs='style="margin-top:20px;max-width:36ch"')}
      </div>
      <div>
        {t("h4", "Explora", "Explore")}
        <ul>
          <li>{t("a", "Nosotros", "About", attrs='href="nosotros.html"')}</li>
          <li>{t("a", "Salas", "Exhibits", attrs='href="salas.html"')}</li>
          <li>{t("a", "Galería", "Gallery", attrs='href="galeria.html"')}</li>
          <li>{t("a", "Grupos y escuelas", "Groups & schools", attrs='href="grupos.html"')}</li>
          <li><a href="blog.html">Blog</a></li>
        </ul>
      </div>
      <div>
        {t("h4", "Horario", "Opening hours")}
        {t("p", "Verano: L–V 10:00–18:00 · S–D 10:00–19:00<br>Invierno: L–V 10:00–17:00 · S–D 10:00–18:00", "Summer: Mon–Fri 10am–6pm · Sat–Sun 10am–7pm<br>Winter: Mon–Fri 10am–5pm · Sat–Sun 10am–6pm")}
        <p>{t("a", "Planea tu visita →", "Plan your visit →", attrs='href="visita.html"')}</p>
      </div>
      <div>
        {t("h4", "Visítanos", "Visit us")}
        <ul>
          <li><a href="{MAPS}" target="_blank" rel="noopener">{ADDRESS}</a></li>
          <li><a href="tel:+526646882478">(664) 688 2478</a></li>
          <li><a href="mailto:info@museodeceratijuana.com">info@museodeceratijuana.com</a></li>
        </ul>
      </div>
    </div>
    <div class="mct-footer__giant" aria-hidden="true">Museo de Cera</div>
    <div class="mct-footer__bottom">{t("span", "© 2026 Museo de Cera de Tijuana. Todos los derechos reservados.", "© 2026 Tijuana Wax Museum. All rights reserved.")}<span>{t("a", "Aviso de privacidad", "Privacy policy", attrs='href="aviso-de-privacidad.html"')}</span></div>
  </div>
</footer>
<a class="mct-float-cta" href="visita.html"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 10V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v4a2 2 0 1 1 0 4v4a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-4a2 2 0 1 1 0-4Z"/></svg>{t("span", "Planea tu visita", "Plan your visit")}</a>
<div class="pv-note"><button type="button" aria-label="Cerrar" onclick="this.parentNode.remove()">✕</button><b>{t("span", "Vista previa del rediseño.", "Redesign preview.")}</b> {t("span", "Fotos y logotipo reales del museo. Tarifas de ejemplo: confírmalas antes de publicar.", "Real museum photos and logo. Sample ticket prices: please confirm before launch.")}</div>'''


FONTS = "https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Manrope:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@1,400;1,500;1,600&display=swap"


def page(fname, title_es, title_en, desc, active, body, hero_slider=False):
    head_inner = f'''<title>{e(title_es)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/vendor/swiper/swiper-bundle.min.css">
<link rel="stylesheet" href="assets/css/museo.css">
<link rel="stylesheet" href="preview.css">'''
    body_inner = f'''{header(active)}
<main id="content">
{body}
</main>
{footer()}
<script src="assets/vendor/swiper/swiper-bundle.min.js"></script>
<script src="preview.js"></script>
<script src="assets/js/museo.js"></script>'''
    full = f'''<!doctype html>
<html lang="es" data-title-en="{e(title_en)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{head_inner}
</head>
<body class="mct-site">
{body_inner}
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(full)
    if fname == "index.html":
        # Artifact: la página principal va sin envoltura; el título en inglés se aplica por JS.
        art = head_inner + f'\n<script>document.documentElement.setAttribute("data-title-en", "{e(title_en)}");</script>\n' + body_inner
        art = art.replace('<body class="mct-site">', "")
        with open(os.path.join(ART, fname), "w", encoding="utf-8") as f:
            f.write(art)
    else:
        with open(os.path.join(ART, fname), "w", encoding="utf-8") as f:
            f.write(full)


def page_hero(bg, crumbs_es, crumbs_en, k_es, k_en, h_es, h_en, l_es, l_en, short=False, pos="center"):
    return f'''<section class="pv-hero{' pv-hero--short' if short else ''}" style="background-position:{pos}">
  <div class="pv-hero__bg" style="background-image:url('{IMG}{bg}');background-position:{pos}"></div>
  <div class="mct-container mct-reveal-3d">
    <div class="pv-crumbs"><a href="index.html" data-en="Home">Inicio</a> / {t("span", crumbs_es, crumbs_en)}</div>
    {t("p", k_es, k_en, "mct-kicker")}
    {t("h1", h_es, h_en)}
    {t("p", l_es, l_en, "mct-lead")}
  </div>
</section>'''


def cta(bg="fachada-museo-de-cera-tijuana.jpg"):
    return f'''<section class="mct-page-hero pv-cta" style="background-image:url('{IMG}{bg}')">
  <div class="pv-cta-inner mct-reveal-3d pv-center">
    {t("p", "Te esperamos en el Centro", "See you Downtown", "mct-kicker")}
    {t("h2", "Tu próxima gran historia empieza <em>en el Centro de Tijuana</em>", "Your next great story starts <em>in Downtown Tijuana</em>")}
    {t("p", "Más de 80 figuras, diez salas y una mazmorra que te pondrá a prueba.", "More than 80 figures, ten halls and a dungeon that will test you.", "mct-lead")}
    <div class="pv-btns">{t("a", "Planea tu visita", "Plan your visit", "mct-btn", 'href="visita.html"')}{t("a", "Cómo llegar", "Get directions", "mct-btn mct-btn--ghost", f'href="{MAPS}" target="_blank" rel="noopener"')}</div>
  </div>
</section>'''


def fig(name, title, sub_es, sub_en, href=None, alt=None):
    alt = alt or "Figura de cera de %s en el Museo de Cera de Tijuana" % title
    inner = f'{img(name, alt)}<figcaption><span data-en="{e(sub_en)}">{sub_es}</span><b>{title}</b></figcaption>'
    if href:
        return f'<a class="pv-fig mct-tilt" href="{href}"><figure style="margin:0">{inner}</figure></a>'
    return f'<figure class="pv-fig mct-tilt" style="margin:0">{inner}</figure>'


def names(lst):
    return '<ul class="pv-names">' + "".join("<li>%s</li>" % n for n in lst) + "</ul>"


SALAS = [
    # id, img, num, es, en, desc es, desc en
    ("historia", "figura-miguel-hidalgo.jpg", "01", "Sala de Historia", "History Hall",
     "Del esplendor prehispánico a la Independencia: Hidalgo, Cuauhtémoc, Hernán Cortés y los protagonistas que forjaron México.",
     "From pre-Hispanic splendor to Independence: Hidalgo, Cuauhtémoc, Hernán Cortés and the protagonists who forged Mexico."),
    ("politica", "figura-venustiano-carranza.jpg", "02", "Sala de Política", "Politics Hall",
     "Líderes que cambiaron el rumbo de su tiempo: Venustiano Carranza, Mahatma Gandhi, Barack Obama y más.",
     "Leaders who changed the course of their time: Venustiano Carranza, Mahatma Gandhi, Barack Obama and more."),
    ("celebridades", "figura-cantinflas.jpg", "03", "Sala de Celebridades", "Celebrities Hall",
     "Cantinflas, María Félix, Lola Beltrán, Ramón Ayala y estrellas de Hollywood para la foto perfecta.",
     "Cantinflas, María Félix, Lola Beltrán, Ramón Ayala and Hollywood stars for the perfect photo."),
    ("terror", "sala-terror-hombre-lobo.jpg", "04", "Mazmorra del Terror", "Horror Dungeon",
     "Casi a oscuras te esperan Drácula, el Hombre Lobo y Freddy Krueger. Solo para valientes.",
     "In near darkness, Dracula, the Wolf Man and Freddy Krueger await. For the brave only."),
]


def sala_cards():
    out = []
    for sid, im, num, es, en, d_es, d_en in SALAS:
        out.append(f'''<a class="mct-card mct-tilt" href="salas.html#{sid}" style="background-image:url('{IMG}{im}')">
  <span class="mct-card__num" data-en="HALL {num}">SALA {num}</span>{t("h3", es, en)}{t("p", d_es, d_en)}</a>''')
    return '<div class="pv-grid pv-grid-4 mct-stagger">' + "".join(out) + "</div>"


def features():
    data = [
        ("users", "Diversión en familia", "Family fun", "Niños y adultos juegan a descubrir el parecido de cada figura con su modelo.", "Kids and adults play at spotting each figure's resemblance to its model."),
        ("temple", "Historia en 3D", "History in 3D", "Del México prehispánico a la Revolución: aprende mirando a los protagonistas a los ojos.", "From pre-Hispanic Mexico to the Revolution: learn by looking the protagonists in the eye."),
        ("camera", "Fotos inolvidables", "Unforgettable photos", "Posa junto a héroes, estrellas y monstruos. Tus redes sociales te lo agradecerán.", "Pose with heroes, stars and monsters. Your social feed will thank you."),
        ("pin", "En el corazón del Centro", "In the heart of Downtown", "A unas cuadras de la Avenida Revolución, ideal para combinar con comida y compras.", "A few blocks from Avenida Revolución, perfect to combine with food and shopping."),
    ]
    return '<div class="pv-grid pv-grid-4 mct-stagger">' + "".join(
        f'<div class="mct-glass mct-feature">{icon(i)}{t("h3", a, b)}{t("p", c, d)}</div>' for i, a, b, c, d in data) + "</div>"


def contact_list():
    return f'''<ul class="pv-list">
  <li>{icon("pin")}<a href="{MAPS}" target="_blank" rel="noopener">{ADDRESS}</a></li>
  <li>{icon("clock")}{t("span", "Abierto todos los días desde las 10:00 h · horario por temporada", "Open daily from 10:00 am · seasonal hours")}</li>
  <li>{icon("phone")}<a href="tel:+526646882478">(664) 688 2478</a></li>
  <li>{icon("mail")}<a href="mailto:info@museodeceratijuana.com">info@museodeceratijuana.com</a></li>
</ul>'''


def maplink():
    return f'''<a class="pv-maplink mct-reveal-right" href="{MAPS}" target="_blank" rel="noopener" style="background-image:linear-gradient(0deg, rgba(11,9,7,.92), rgba(11,9,7,.3)), url('{IMG}banner-calle-museo.jpg')">
  <span class="mct-kicker">Google Maps</span><strong>Calle 1ª #8281 · Zona Centro</strong>{t("span", "Abrir el mapa en una pestaña nueva →", "Open the map in a new tab →")}</a>'''


BLOG_IMG = {
    "post-que-hacer": "fachada-entrada-museo.jpg",
    "post-historia": "banner-calle-museo.jpg",
    "post-como-se-hace": "figura-leonardo-da-vinci.jpg",
    "post-mazmorra": "sala-terror-hombre-lobo.jpg",
    "post-familia": "fachada-museo-de-cera-tijuana.jpg",
}
LINKS = {
    "/salas/": "salas.html", "/en/exhibits/": "salas.html", "/visita/": "visita.html", "/en/visit/": "visita.html",
    "/grupos-y-escuelas/": "grupos.html", "/en/groups-and-schools/": "grupos.html",
}


def post_file(p):
    return "blog-%s.html" % p["es"]["slug"]


def fix_links(h):
    for p in POSTS:
        for lang in ("es", "en"):
            pre = "/" if lang == "es" else "/en/"
            h = h.replace('href="%s%s/"' % (pre, p[lang]["slug"]), 'href="%s"' % post_file(p))
    h = h.replace('/salas/#mazmorra', 'salas.html#terror').replace('/en/exhibits/#mazmorra', 'salas.html#terror')
    for a, b in LINKS.items():
        h = re.sub(r'href="%s(#[^"]*)?"' % re.escape(a), lambda m: 'href="%s%s"' % (b, m.group(1) or ""), h)
    return h


def post_cards(posts):
    cat = {g: (es[0], en[0]) for g, es, en in CATEGORIAS}
    out = []
    for p in posts:
        c_es, c_en = cat[p["cat"]]
        out.append(f'''<a class="pv-post" href="{post_file(p)}">{img(BLOG_IMG[p["group"]], p["es"]["title"])}<div>
{t("small", c_es, c_en)}{t("h3", p["es"]["title"], p["en"]["title"])}{t("p", p["es"]["excerpt"], p["en"]["excerpt"])}</div></a>''')
    return '<div class="pv-grid pv-grid-3 mct-stagger">' + "".join(out) + "</div>"


# ================================================================== páginas
def build():
    for d in (OUT, ART):
        os.makedirs(d, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith(".html"):
            os.remove(os.path.join(OUT, f))
    if os.path.isdir(ART):
        shutil.rmtree(ART)
    os.makedirs(ART)
    for f in ("preview.css", "preview.js"):
        shutil.copy(os.path.join(SRC, f), os.path.join(OUT, f))
        shutil.copy(os.path.join(SRC, f), os.path.join(ART, f))

    # ------------------------------------------------ INICIO
    slides = [
        ("fachada-museo-de-cera-tijuana.jpg", "center 35%", "El museo", "The museum", "Desde 1993 · Centro de Tijuana", "Since 1993 · Downtown Tijuana",
         "Museo de Cera de <em>Tijuana</em>", "Tijuana <em>Wax Museum</em>",
         "El segundo museo de cera más importante de Latinoamérica: más de 80 figuras de héroes, líderes, estrellas y monstruos te esperan.",
         "The second most important wax museum in Latin America: more than 80 figures of heroes, leaders, stars and monsters await you.",
         ("Planea tu visita", "Plan your visit", "visita.html"), ("Explora las salas", "Explore the halls", "salas.html"), ""),
        ("figura-miguel-hidalgo.jpg", "center 30%", "Historia", "History", "Sala 01 · Historia de México", "Hall 01 · Mexican History",
         "Héroes que forjaron <em>una nación</em>", "Heroes who forged <em>a nation</em>",
         "Miguel Hidalgo toca la campana de Dolores. Cuauhtémoc, Hernán Cortés y el México prehispánico completan el recorrido.",
         "Miguel Hidalgo rings the bell of Dolores. Cuauhtémoc, Hernán Cortés and pre-Hispanic Mexico complete the tour.",
         ("Descubre la sala", "Discover the hall", "salas.html#historia"), None, ""),
        ("figura-cantinflas.jpg", "center 30%", "Celebridades", "Celebrities", "Sala 03 · Celebridades", "Hall 03 · Celebrities",
         "Estrellas que <em>nunca se apagan</em>", "Stars that <em>never fade</em>",
         "Cantinflas, María Félix, Lola Beltrán y Ramón Ayala: posa junto a las leyendas del cine y la música.",
         "Cantinflas, María Félix, Lola Beltrán and Ramón Ayala: pose next to legends of film and music.",
         ("Ver celebridades", "See the celebrities", "salas.html#celebridades"), None, ""),
        ("figura-maria-felix.jpg", "center 30%", "La Doña", "La Doña", "Época de oro del cine mexicano", "Golden age of Mexican cinema",
         "La mirada de <em>María Félix</em>", "The gaze of <em>María Félix</em>",
         "Cada figura es un retrato tridimensional: la mirada, los gestos y el vestuario de una época irrepetible.",
         "Every figure is a three-dimensional portrait: the gaze, the gestures and the wardrobe of an unrepeatable era.",
         ("Ver la galería", "See the gallery", "galeria.html"), None, ""),
        ("sala-terror-hombre-lobo.jpg", "center 40%", "Terror", "Horror", "Sala 04 · Solo para valientes", "Hall 04 · For the brave only",
         "¿Te atreves a entrar a <em>la mazmorra</em>?", "Do you dare to enter <em>the dungeon</em>?",
         "Casi a oscuras te esperan Drácula, el Hombre Lobo y Freddy Krueger. Tu valor está a punto de ponerse a prueba.",
         "In near darkness, Dracula, the Wolf Man and Freddy Krueger await. Your courage is about to be tested.",
         ("Entra si te atreves", "Enter if you dare", "salas.html#terror"), None, "mct-btn--red"),
    ]
    sl_html, th_html = [], []
    for i, (im, pos, th_es, th_en, k_es, k_en, h_es, h_en, p_es, p_en, b1, b2, b1cls) in enumerate(slides):
        tag = "h1" if i == 0 else "h2"
        btns = t("a", b1[0], b1[1], ("mct-btn " + b1cls).strip(), 'href="%s"' % b1[2])
        if b2:
            btns += t("a", b2[0], b2[1], "mct-btn mct-btn--ghost", 'href="%s"' % b2[2])
        sl_html.append(f'''<div class="swiper-slide">
  <div class="mct-hero__depth"><div class="mct-hero__bg" style="background-image:url('{IMG}{im}');background-position:{pos}"></div></div>
  <div class="mct-hero__shade"></div>
  <div class="mct-hero__content"><div class="mct-hero__content-inner">
    {t("p", k_es, k_en, "mct-kicker mct-hero__kicker mct-anim")}
    {t(tag, h_es, h_en, "mct-hero__title")}
    {t("p", p_es, p_en, "mct-hero__text mct-anim")}
    <div class="mct-hero__ctas mct-anim">{btns}</div>
  </div></div>
</div>''')
        th_html.append(f'<button class="mct-hero__thumb" type="button" style="background-image:url(\'{IMG}{im}\')">{t("span", th_es, th_en)}</button>')
    hero = f'''<section class="mct-hero" data-delay="7000" aria-roledescription="carousel" aria-label="Museo de Cera de Tijuana">
  <div class="swiper"><div class="swiper-wrapper">{"".join(sl_html)}</div></div>
  <canvas class="mct-hero__particles" aria-hidden="true"></canvas>
  <div class="mct-hero__ui">
    <div class="mct-hero__count"><b>01</b> / {len(slides):02d}</div>
    <div class="mct-hero__progress"><i></i></div>
    <div class="mct-hero__arrows">
      <button class="mct-hero__arrow mct-hero__arrow--prev" type="button" aria-label="Anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M15 5l-7 7 7 7"/></svg></button>
      <button class="mct-hero__arrow mct-hero__arrow--next" type="button" aria-label="Siguiente"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9 5l7 7-7 7"/></svg></button>
    </div>
    <div class="mct-hero__thumbs">{"".join(th_html)}</div>
  </div>
  {t("div", "Desliza para explorar", "Scroll to explore", "mct-hero__scroll", 'aria-hidden="true"')}
</section>'''
    marquee_names = ["Miguel Hidalgo", "Cuauhtémoc", "Hernán Cortés", "Venustiano Carranza", "Mahatma Gandhi", "Barack Obama",
                     "Cantinflas", "María Félix", "Lola Beltrán", "Ramón Ayala", "Pedro Infante", "Harrison Ford", "Leonardo da Vinci", "Drácula", "El Hombre Lobo"]
    marquee = '<div class="mct-marquee" aria-hidden="true"><div class="mct-marquee__track">' + "".join('<span class="mct-marquee__item">%s</span>' % n for n in marquee_names) + "</div></div>"
    home = f'''{hero}
{marquee}
<section class="pv-section">
  <div class="mct-container pv-row">
    <div class="mct-zoom mct-mask-reveal">{img("fachada-entrada-museo.jpg", "Entrada del Museo de Cera de Tijuana en la Zona Centro", w=800, h=530)}</div>
    <div class="mct-reveal-right">
      {t("p", "Museo de Cera de Tijuana", "Tijuana Wax Museum", "mct-kicker")}
      {t("h2", "El segundo museo de cera más importante de <em>Latinoamérica</em>", "The second most important wax museum in <em>Latin America</em>")}
      {t("p", "Inaugurado en <strong>1993</strong>, el Museo de Cera de Tijuana reúne más de <strong>80 réplicas</strong> de personajes históricos, artistas y leyendas del cine y la televisión. Es un museo en el que tanto niños como mayores se divierten buscando el parecido de las figuras con sus modelos.", "Opened in <strong>1993</strong>, the Tijuana Wax Museum brings together more than <strong>80 replicas</strong> of historical figures, artists and film and television legends. It is a museum where kids and adults alike have fun spotting the resemblance between the figures and their models.")}
      <div class="pv-stats">
        <div><b data-count="1993">1993</b>{t("span", "Año de apertura", "Opening year")}</div>
        <div><b data-count="80" data-suffix="+">80+</b>{t("span", "Figuras de cera", "Wax figures")}</div>
        <div><b data-count="10">10</b>{t("span", "Salas", "Halls")}</div>
        <div><b data-count="4">4</b>{t("span", "Áreas temáticas", "Themed areas")}</div>
      </div>
      {t("a", "Conoce nuestra historia", "Discover our story", "mct-btn", 'href="nosotros.html"')}
    </div>
  </div>
</section>
<section class="pv-section pv-tight">
  <div class="mct-container">
    <div class="pv-head mct-reveal">
      {t("p", "Recorrido", "The tour", "mct-kicker")}
      {t("h2", "Cuatro salas, <em>un viaje en el tiempo</em>", "Four halls, <em>one journey through time</em>")}
      {t("p", "Historia, política, celebridades y terror: cada sala es una puerta a otra época.", "History, politics, celebrities and horror: every hall is a door to another era.", "mct-lead")}
    </div>
    {sala_cards()}
  </div>
</section>
<section class="pv-section pv-tight">
  <div class="mct-container">
    <div class="pv-head mct-reveal">
      {t("p", "Personajes", "Characters", "mct-kicker")}
      {t("h2", "Frente a frente con <em>las leyendas</em>", "Face to face with <em>legends</em>")}
    </div>
    <div class="pv-grid pv-grid-4 mct-stagger">
      {fig("figura-mahatma-gandhi.jpg", "Mahatma Gandhi", "Sala de Política", "Politics Hall", "salas.html#politica")}
      {fig("figura-lola-beltran.jpg", "Lola Beltrán", "Sala de Celebridades", "Celebrities Hall", "salas.html#celebridades")}
      {fig("figura-ramon-ayala.jpg", "Ramón Ayala", "Sala de Celebridades", "Celebrities Hall", "salas.html#celebridades")}
      {fig("figura-venustiano-carranza.jpg", "Venustiano Carranza", "Sala de Política", "Politics Hall", "salas.html#politica")}
    </div>
    <div class="pv-btns" style="justify-content:center">{t("a", "Ver todas las salas", "See all halls", "mct-btn mct-btn--ghost", 'href="salas.html"')}</div>
  </div>
</section>
<section class="mct-linterna pv-linterna" style="background-image:url('{IMG}sala-terror-vampiro.jpg')">
  <div class="mct-linterna__content mct-container">
    {t("p", "Solo para valientes", "For the brave only", "mct-kicker mct-flicker")}
    {t("h2", "La Mazmorra del <em>Terror</em>", "The Horror <em>Dungeon</em>", "mct-flicker")}
    {t("p", "En una mazmorra casi a oscuras se esconden los personajes clásicos del terror. Mueve tu linterna… si te atreves.", "In an almost pitch-dark dungeon hide the classic horror characters. Move your flashlight… if you dare.", "mct-lead")}
    {t("a", "Entra si te atreves", "Enter if you dare", "mct-btn mct-btn--red", 'href="salas.html#terror"')}
  </div>
</section>
<section class="pv-section">
  <div class="mct-container">
    <div class="pv-head mct-reveal">
      {t("p", "¿Por qué te gustará?", "Why you will love it", "mct-kicker")}
      {t("h2", "Una experiencia que <em>se queda contigo</em>", "An experience that <em>stays with you</em>")}
    </div>
    {features()}
  </div>
</section>
<section class="pv-section pv-tight">
  <div class="mct-container pv-row">
    <div class="mct-reveal-left">
      {t("p", "Planea tu visita", "Plan your visit", "mct-kicker")}
      {t("h2", "Te esperamos en la <em>Zona Centro</em>", "See you in <em>Downtown Tijuana</em>")}
      {contact_list()}
      <div class="pv-btns">{t("a", "Horarios y tarifas", "Hours & tickets", "mct-btn", 'href="visita.html"')}{t("a", "Grupos y escuelas", "Groups & schools", "mct-btn mct-btn--ghost", 'href="grupos.html"')}</div>
    </div>
    {maplink()}
  </div>
</section>
<section class="pv-section pv-tight">
  <div class="mct-container">
    <div class="pv-head mct-reveal"><p class="mct-kicker">Blog</p>{t("h2", "Historias, guías y <em>secretos del museo</em>", "Stories, guides and <em>museum secrets</em>")}</div>
    {post_cards(POSTS[:3])}
  </div>
</section>
{cta()}'''
    page("index.html", "Museo de Cera Tijuana", "Tijuana Wax Museum",
         "Museo de Cera de Tijuana: más de 80 figuras de cera en el Centro de Tijuana desde 1993.", "index.html", home)

    # ------------------------------------------------ NOSOTROS
    timeline = block(
        '<div class="mct-timeline">'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">1993</div><h3>Abre sus puertas</h3><p>El museo se inaugura en la Zona Centro, en la Calle 1ª esquina con Av. Madero, en su característico edificio con torre de reloj.</p></div>'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">+80</div><h3>Una colección que crece</h3><p>Más de 80 réplicas de personajes históricos, artistas y leyendas del cine y la televisión.</p></div>'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">10 salas</div><h3>Cuatro áreas temáticas</h3><p>Época prehispánica, periodo misionero de Baja California e historia de Tijuana, leyendas e historias y héroes de México.</p></div>'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">Hoy</div><h3>Un clásico de Tijuana</h3><p>Considerado el segundo museo de cera de su tipo en Latinoamérica, recibe a familias, escuelas y viajeros de todo el mundo.</p></div></div>',
        '<div class="mct-timeline">'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">1993</div><h3>Doors open</h3><p>The museum opens in Downtown Tijuana, on Calle 1ª at Av. Madero, in its distinctive clock-tower building.</p></div>'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">80+</div><h3>A growing collection</h3><p>More than 80 replicas of historical figures, artists and film and television legends.</p></div>'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">10 halls</div><h3>Four themed areas</h3><p>Pre-Hispanic Mexico, the missionary period of Baja California and Tijuana history, legends and stories, and heroes of Mexico.</p></div>'
        '<div class="mct-timeline__item mct-reveal"><div class="mct-timeline__year">Today</div><h3>A Tijuana classic</h3><p>Considered the second wax museum of its kind in Latin America, welcoming families, schools and travelers from all over the world.</p></div></div>')
    nosotros = f'''{page_hero("fachada-torre-reloj.jpg", "Nosotros", "About", "Nuestra historia", "Our history",
                              "Más de tres décadas dando <em>vida a la historia</em>", "Over three decades bringing <em>history to life</em>",
                              "Desde 1993, el Museo de Cera de Tijuana es el lugar donde héroes, leyendas y estrellas se encuentran contigo.",
                              "Since 1993, the Tijuana Wax Museum has been the place where heroes, legends and stars come face to face with you.", pos="center 40%")}
<section class="pv-section" id="historia">
  <div class="mct-container pv-row pv-row--top">
    <div class="mct-reveal-left">
      {t("p", "Historia", "History", "mct-kicker")}
      {t("h2", "Un museo único en <em>la frontera</em>", "A one-of-a-kind museum <em>on the border</em>")}
      {block("<p>Inaugurado en <strong>1993</strong>, el Museo de Cera de Tijuana está considerado como el <strong>segundo de su tipo en toda Latinoamérica</strong>, con más de <strong>80 réplicas</strong> de personajes históricos, artistas y leyendas del cine y la televisión.</p><p>Cuenta con <strong>diez salas distribuidas en cuatro áreas temáticas</strong>: Época prehispánica de México; Periodo misionero de Baja California e historia de Tijuana; Leyendas e historias; y Héroes de México. En ellas pueden verse réplicas de personajes como Hidalgo, Moctezuma, Zapata, J.F. Kennedy, Gandhi o Juan Pablo II, y también de ídolos del espectáculo: Cantinflas, Marilyn Monroe, Pedro Infante, Elvis Presley…</p><p>Y no falta un rincón para pasar miedo: en una mazmorra, casi a oscuras, se encuentran los personajes clásicos del terror, como Drácula, Freddy Krueger y el Hombre Lobo.</p>",
             "<p>Opened in <strong>1993</strong>, the Tijuana Wax Museum is considered the <strong>second of its kind in all of Latin America</strong>, with more than <strong>80 replicas</strong> of historical figures, artists and film and television legends.</p><p>It has <strong>ten halls across four themed areas</strong>: Pre-Hispanic Mexico; the Missionary Period of Baja California and Tijuana history; Legends &amp; Stories; and Heroes of Mexico. There you can see replicas of Hidalgo, Moctezuma, Zapata, J.F. Kennedy, Gandhi and Pope John Paul II, as well as showbiz icons: Cantinflas, Marilyn Monroe, Pedro Infante, Elvis Presley…</p><p>And there is always a corner for a good scare: in an almost pitch-dark dungeon you will find the classic horror characters, such as Dracula, Freddy Krueger and the Wolf Man.</p>")}
    </div>
    <div>{timeline}</div>
  </div>
</section>
<section class="pv-section pv-tight">
  <div class="mct-container pv-grid pv-grid-2 mct-stagger">
    <div class="mct-zoom">{img("fachada-museo-de-cera-tijuana.jpg", "Edificio del Museo de Cera de Tijuana con su torre de reloj")}</div>
    <div class="mct-zoom">{img("sala-historia-prehispanica.jpg", "Figuras de cera de la época prehispánica en el Museo de Cera de Tijuana")}</div>
  </div>
</section>
<section class="pv-section" id="por-que">
  <div class="mct-container">
    <div class="pv-head mct-reveal">
      {t("p", "¿Por qué te gustará?", "Why you will love it", "mct-kicker")}
      {t("h2", "Diversión y aprendizaje <em>para todas las edades</em>", "Fun and learning <em>for all ages</em>")}
      {t("p", "Es un museo en el que tanto niños como mayores se divertirán buscando el parecido de las figuras con sus modelos, o viendo representaciones en tres dimensiones de los habitantes del pasado.", "It is a museum where kids and adults alike will have fun spotting the resemblance between the figures and their models, or seeing three-dimensional portrayals of the people of the past.", "mct-lead")}
    </div>
    {features()}
  </div>
</section>
<section class="pv-section pv-tight" id="arte">
  <div class="mct-container pv-row">
    <div class="mct-zoom mct-mask-reveal">{img("figura-leonardo-da-vinci.jpg", "Detalle del rostro de la figura de cera de Leonardo da Vinci")}</div>
    <div class="mct-reveal-right">
      {t("p", "El arte de la cera", "The art of wax", "mct-kicker")}
      {t("h2", "Cada figura es una <em>obra de arte</em>", "Every figure is a <em>work of art</em>")}
      {t("p", "Mira de cerca a Leonardo da Vinci: cada arruga, cada cana y la expresión de la mirada son parte de un proceso artesanal de escultura, moldes, vaciado en cera, cabello colocado hebra por hebra y capas de pintura que imitan la piel.", "Take a close look at Leonardo da Vinci: every wrinkle, every gray hair and the expression of the eyes come from a handcrafted process of sculpting, molds, wax casting, hair inserted strand by strand and layers of paint that mimic skin.")}
      <div class="pv-btns">{t("a", "Descubre cómo se hace", "See how it is made", "mct-btn mct-btn--ghost", 'href="blog-como-se-hace-una-figura-de-cera.html"')}</div>
    </div>
  </div>
</section>
{cta("banner-calle-museo.jpg")}'''
    page("nosotros.html", "Nosotros · Museo de Cera", "About · Wax Museum", "Historia del Museo de Cera de Tijuana desde 1993.", "nosotros.html", nosotros)

    # ------------------------------------------------ SALAS
    def sala_section(sid, num, es, en, intro_es, intro_en, lst, main_img, main_alt, figs, reverse=False):
        txt = f'''<div class="mct-reveal-{'left' if reverse else 'right'}">
      <p class="mct-kicker" data-en="Hall {num}">Sala {num}</p>
      {t("h2", es, en)}
      {t("p", intro_es, intro_en)}
      {names(lst)}
    </div>'''
        pic = f'<div class="pv-sala__img mct-mask-reveal">{img(main_img, main_alt)}</div>'
        grid = ""
        if len(figs) == 1:
            # una sola figura: va junto a la foto principal, no sola en una fila
            pic = f'<div class="pv-grid pv-grid-2 pv-sala__pair">{pic}{figs[0]}</div>'
        elif figs:
            cols = 3 if len(figs) % 3 == 0 else 4
            grid = f'<div class="pv-grid pv-grid-{cols} mct-stagger" style="margin-top:40px">' + "".join(figs) + "</div>"
        row = (txt + pic) if reverse else (pic + txt)
        return f'''<section class="pv-section pv-sala" id="{sid}">
  <div class="mct-container"><div class="pv-row">{row}</div>{grid}</div>
</section>'''

    salas = f'''{page_hero("sala-celebridades.jpg", "Salas", "Exhibits", "10 salas · 4 áreas temáticas", "10 halls · 4 themed areas",
                           "Salas del <em>Museo de Cera</em>", "Museum <em>Exhibits</em>",
                           "Historia, política, celebridades y terror: más de 80 figuras de cera en un recorrido por el tiempo.",
                           "History, politics, celebrities and horror: more than 80 wax figures on a journey through time.", pos="center 30%")}
<section class="pv-section" style="padding-bottom:20px"><div class="mct-container">{sala_cards()}</div></section>
{sala_section("historia", "01", "Sala de <em>Historia</em>", "History <em>Hall</em>",
              "Del esplendor de Tenochtitlan al grito de Independencia. Aquí conviven la época prehispánica, el periodo misionero de Baja California, la historia de Tijuana y los héroes de México.",
              "From the splendor of Tenochtitlan to the cry of Independence. Here you will find pre-Hispanic Mexico, the missionary period of Baja California, Tijuana history and the heroes of Mexico.",
              ["Miguel Hidalgo", "Cuauhtémoc", "Hernán Cortés", "Moctezuma", "Emiliano Zapata"],
              "sala-historia-prehispanica.jpg", "Figuras de cera de la época prehispánica",
              [fig("figura-miguel-hidalgo.jpg", "Miguel Hidalgo", "Independencia", "Independence")])}
{sala_section("politica", "02", "Sala de <em>Política</em>", "Politics <em>Hall</em>",
              "Líderes que marcaron su tiempo, de la Revolución Mexicana a la política mundial: figuras para conversar sobre paz, liderazgo y fe.",
              "Leaders who left their mark, from the Mexican Revolution to world politics: figures that spark conversations about peace, leadership and faith.",
              ["Venustiano Carranza", "Mahatma Gandhi", "Barack Obama", "J.F. Kennedy", "Juan Pablo II"],
              "figura-venustiano-carranza.jpg", "Figura de cera de Venustiano Carranza",
              [fig("figura-mahatma-gandhi.jpg", "Mahatma Gandhi", "Líder de la paz", "Peace leader")], reverse=True)}
{sala_section("celebridades", "03", "Sala de <em>Celebridades</em>", "Celebrities <em>Hall</em>",
              "Luces, cámara… ¡cera! Ídolos del cine, la música y la cultura popular de México y del mundo, listos para tu mejor foto.",
              "Lights, camera… wax! Icons of film, music and pop culture from Mexico and the world, ready for your best photo.",
              ["Cantinflas", "María Félix", "Lola Beltrán", "Ramón Ayala", "Pedro Infante", "Harrison Ford", "Leonardo da Vinci", "Marilyn Monroe", "Elvis Presley"],
              "sala-celebridades.jpg", "Sala de celebridades del Museo de Cera de Tijuana",
              [fig("figura-cantinflas.jpg", "Cantinflas", "Cine mexicano", "Mexican cinema"),
               fig("figura-maria-felix.jpg", "María Félix", "La Doña", "La Doña"),
               fig("figura-lola-beltran.jpg", "Lola Beltrán", "Lola la Grande", "Lola la Grande"),
               fig("figura-ramon-ayala.jpg", "Ramón Ayala", "Rey del acordeón", "King of the accordion"),
               fig("figura-harrison-ford.jpg", "Harrison Ford", "Hollywood", "Hollywood"),
               fig("figura-leonardo-da-vinci.jpg", "Leonardo da Vinci", "Genio del Renacimiento", "Renaissance genius")])}
<section class="mct-linterna pv-linterna pv-sala" id="terror" style="background-image:url('{IMG}sala-terror-hombre-lobo.jpg')">
  <div class="mct-linterna__content mct-container">
    <p class="mct-kicker mct-flicker" data-en="Hall 04">Sala 04</p>
    {t("h2", "Mazmorra del <em>Terror</em>", "Horror <em>Dungeon</em>", "mct-flicker")}
    {t("p", "No falta un rincón para pasar miedo. En una mazmorra, casi a oscuras, se encuentran los personajes clásicos del terror: Drácula, el Hombre Lobo y Freddy Krueger. ¿Te atreves a recorrerla?", "There is always a corner for a good scare. In an almost pitch-dark dungeon you will find the classic horror characters: Dracula, the Wolf Man and Freddy Krueger. Do you dare to walk through it?", "mct-lead")}
    {t("a", "Planea tu visita", "Plan your visit", "mct-btn mct-btn--red", 'href="visita.html"')}
  </div>
</section>
<section class="pv-section pv-tight"><div class="mct-container pv-grid pv-grid-2 mct-stagger" style="padding-top:60px">
  {fig("sala-terror-vampiro.jpg", "Drácula", "Mazmorra del Terror", "Horror Dungeon", alt="Figura de cera de vampiro en la Mazmorra del Terror")}
  {fig("sala-terror-hombre-lobo.jpg", "El Hombre Lobo", "Mazmorra del Terror", "Horror Dungeon", alt="Figura de cera del Hombre Lobo en la Mazmorra del Terror")}
</div></section>
{cta()}'''
    page("salas.html", "Salas · Museo de Cera", "Exhibits · Wax Museum", "Salas del Museo de Cera de Tijuana: historia, política, celebridades y terror.", "salas.html", salas)

    # ------------------------------------------------ GALERÍA
    gal = [
        ("fachada-museo-de-cera-tijuana.jpg", "El museo", "The museum"), ("figura-cantinflas.jpg", "Cantinflas", "Cantinflas"),
        ("figura-mahatma-gandhi.jpg", "Mahatma Gandhi", "Mahatma Gandhi"), ("sala-terror-hombre-lobo.jpg", "El Hombre Lobo", "The Wolf Man"),
        ("figura-maria-felix.jpg", "María Félix", "María Félix"), ("sala-historia-prehispanica.jpg", "Época prehispánica", "Pre-Hispanic era"),
        ("figura-ramon-ayala.jpg", "Ramón Ayala", "Ramón Ayala"), ("figura-lola-beltran.jpg", "Lola Beltrán", "Lola Beltrán"),
        ("figura-miguel-hidalgo.jpg", "Miguel Hidalgo", "Miguel Hidalgo"), ("sala-celebridades.jpg", "Celebridades", "Celebrities"),
        ("figura-venustiano-carranza.jpg", "Venustiano Carranza", "Venustiano Carranza"), ("figura-harrison-ford.jpg", "Harrison Ford", "Harrison Ford"),
        ("sala-terror-vampiro.jpg", "Drácula", "Dracula"), ("figura-leonardo-da-vinci.jpg", "Leonardo da Vinci", "Leonardo da Vinci"),
        ("fachada-entrada-museo.jpg", "Entrada", "Entrance"), ("banner-calle-museo.jpg", "Calle 1ª, Zona Centro", "Calle 1ª, Downtown"),
    ]
    masonry = '<div class="pv-masonry mct-reveal">' + "".join(
        f'<a href="{IMG}{im}" data-lightbox data-caption="{e(es)}">{img(im, es + " - Museo de Cera de Tijuana")}{t("span", es, en)}</a>' for im, es, en in gal) + "</div>"
    galeria = f'''{page_hero("figura-maria-felix.jpg", "Galería", "Gallery", "Galería", "Gallery",
                             "Un vistazo a la <em>magia de la cera</em>", "A glimpse of the <em>magic of wax</em>",
                             "Recorre con la mirada nuestras salas y personajes antes de vivirlos en persona. Toca una foto para ampliarla.",
                             "Take a visual tour of our halls and characters before experiencing them in person. Tap a photo to enlarge it.", short=True, pos="center 30%")}
<section class="pv-section"><div class="mct-container">{masonry}</div></section>
<section class="pv-section pv-tight"><div class="mct-container"><div class="mct-glass pv-center mct-reveal-3d" style="padding:60px 30px">
  {t("p", "Comparte tu visita", "Share your visit", "mct-kicker")}
  {t("h2", "Etiquétanos con <em>#MuseoDeCeraTijuana</em>", "Tag us with <em>#MuseoDeCeraTijuana</em>")}
  {t("p", "Tus fotos con Cantinflas, María Félix o el Hombre Lobo pueden aparecer en nuestras redes sociales.", "Your photos with Cantinflas, María Félix or the Wolf Man could be featured on our social media.", "mct-lead")}
</div></div></section>'''
    page("galeria.html", "Galería · Museo de Cera", "Gallery · Wax Museum", "Galería de fotos del Museo de Cera de Tijuana.", "galeria.html", galeria)

    # ------------------------------------------------ VISITA
    faq = [
        ("¿Dónde se encuentra el Museo de Cera de Tijuana?", "Where is the Tijuana Wax Museum?",
         "En la Calle 1ª (Artículo 123) #8281, esquina con Av. Madero, Zona Centro, Tijuana, B.C. 22000, a unas cuadras de la Avenida Revolución.",
         "At Calle 1ª (Artículo 123) #8281, corner of Av. Madero, Downtown Tijuana (Zona Centro), B.C. 22000, a few blocks from Avenida Revolución."),
        ("¿Cuál es el horario?", "What are the opening hours?",
         "En temporada de verano: lunes a viernes de 10:00 a 18:00 h y sábado y domingo de 10:00 a 19:00 h. En temporada de invierno: lunes a viernes de 10:00 a 17:00 h y sábado y domingo de 10:00 a 18:00 h.",
         "Summer season: Monday to Friday 10am–6pm, Saturday and Sunday 10am–7pm. Winter season: Monday to Friday 10am–5pm, Saturday and Sunday 10am–6pm."),
        ("¿Cuánto dura el recorrido?", "How long does the tour take?",
         "La mayoría de los visitantes disfruta el recorrido completo en aproximadamente una hora.", "Most visitors enjoy the full tour in about an hour."),
        ("¿Es apto para niños?", "Is it suitable for children?",
         "Sí, es un museo para toda la familia. La Mazmorra del Terror es oscura y puede asustar a los más pequeños; recórrela de su mano.",
         "Yes, it is a museum for the whole family. The Horror Dungeon is dark and may scare little ones; hold their hand."),
        ("¿Atienden grupos escolares?", "Do you welcome school groups?",
         "Sí. Escuelas, agencias y empresas pueden solicitar su visita desde la página de Grupos y Escuelas o al (664) 688 2478.",
         "Yes. Schools, agencies and companies can request a visit from the Groups & Schools page or at +52 (664) 688 2478."),
        ("¿Cómo llego desde San Diego?", "How do I get there from San Diego?",
         "Cruza por San Ysidro o El Chaparral y toma un taxi o transporte por aplicación a la Zona Centro; es un trayecto corto. Lleva identificación vigente para tu regreso.",
         "Cross at San Ysidro or El Chaparral and take a taxi or rideshare to Downtown (Zona Centro); it is a short ride. Bring valid ID for your return."),
    ]
    faq_html = '<div class="pv-faq mct-reveal">' + "".join(
        f'<details>{t("summary", q_es, q_en)}{t("p", a_es, a_en)}</details>' for q_es, q_en, a_es, a_en in faq) + "</div>"
    prices = [("Admisión general", "General admission", "$100", "Adultos · MXN", "Adults · MXN", True),
              ("Niños", "Kids", "$60", "De 3 a 11 años · MXN", "Ages 3 to 11 · MXN", False),
              ("Estudiantes · INAPAM", "Students · Seniors", "$70", "Con credencial vigente", "With valid ID", False),
              ("Grupos escolares", "School groups", "$50", "Por alumno · con reserva", "Per student · booking required", False)]
    price_html = '<div class="pv-grid pv-grid-4 mct-stagger">' + "".join(
        f'''<div class="mct-glass pv-price mct-tilt{' is-featured' if f else ''}">{t("span", "Más popular", "Most popular", "pv-badge") if f else ""}{t("p", a, b, "mct-kicker")}<b>{c}</b>{t("p", d, e_)}</div>'''
        for a, b, c, d, e_, f in prices) + "</div>"
    visita = f'''{page_hero("banner-calle-museo.jpg", "Visítanos", "Visit", "Planea tu visita", "Plan your visit",
                            "Horarios, tarifas y <em>cómo llegar</em>", "Hours, tickets and <em>directions</em>",
                            "Todo lo que necesitas para disfrutar el Museo de Cera de Tijuana en el corazón de la Zona Centro.",
                            "Everything you need to enjoy the Tijuana Wax Museum in the heart of Downtown.")}
<section class="pv-section" id="horarios">
  <div class="mct-container">
    <div class="pv-head mct-reveal">{t("p", "Horario de servicios", "Opening hours", "mct-kicker")}{t("h2", "Abierto <em>todos los días</em>", "Open <em>every day</em>")}</div>
    <div class="pv-hours mct-stagger">
      <div class="mct-glass">{t("span", "Temporada de verano", "Summer season", "pv-season")}{t("h3", "Días más largos", "Longer days")}
        <table><tr>{t("td", "Lunes a viernes", "Monday to Friday")}<td>10:00 – 18:00</td></tr><tr>{t("td", "Sábado y domingo", "Saturday and Sunday")}<td>10:00 – 19:00</td></tr></table></div>
      <div class="mct-glass">{t("span", "Temporada de invierno", "Winter season", "pv-season pv-season--winter")}{t("h3", "Horario de invierno", "Winter hours")}
        <table><tr>{t("td", "Lunes a viernes", "Monday to Friday")}<td>10:00 – 17:00</td></tr><tr>{t("td", "Sábado y domingo", "Saturday and Sunday")}<td>10:00 – 18:00</td></tr></table></div>
    </div>
  </div>
</section>
<section class="pv-section pv-tight" id="tarifas">
  <div class="mct-container">
    <div class="pv-head mct-reveal">{t("p", "Tarifas", "Tickets", "mct-kicker")}{t("h2", "Elige tu <em>boleto</em>", "Choose your <em>ticket</em>")}</div>
    {price_html}
    {t("p", "Precios de ejemplo en pesos mexicanos: el museo debe confirmar las tarifas vigentes.", "Sample prices in Mexican pesos: the museum must confirm current rates.", "pv-flag")}
  </div>
</section>
<section class="pv-section" id="como-llegar">
  <div class="mct-container pv-row">
    <div class="mct-reveal-left">
      {t("p", "Cómo llegar", "How to get here", "mct-kicker")}
      {t("h2", "En el corazón de la <em>Zona Centro</em>", "In the heart of <em>Downtown</em>")}
      {block("<p>Busca el edificio con <strong>torre de reloj</strong> en la Calle 1ª #8281, esquina con Av. Madero, a unas cuadras de la <strong>Avenida Revolución</strong>.</p><ul><li><strong>Desde San Diego:</strong> cruza por San Ysidro o El Chaparral y toma un taxi o transporte por aplicación.</li><li><strong>En auto:</strong> hay estacionamientos públicos en las calles del Centro.</li><li><strong>Caminando:</strong> ideal si ya paseas por la Avenida Revolución.</li></ul>",
             "<p>Look for the <strong>clock-tower</strong> building at Calle 1ª #8281, corner of Av. Madero, a few blocks from <strong>Avenida Revolución</strong>.</p><ul><li><strong>From San Diego:</strong> cross at San Ysidro or El Chaparral and take a taxi or rideshare.</li><li><strong>By car:</strong> there are public parking lots on Downtown streets.</li><li><strong>On foot:</strong> perfect if you are already strolling down Avenida Revolución.</li></ul>")}
      <div class="pv-btns">{t("a", "Abrir en Google Maps", "Open in Google Maps", "mct-btn", f'href="{MAPS}" target="_blank" rel="noopener"')}</div>
    </div>
    <div class="mct-zoom mct-mask-reveal">{img("fachada-torre-reloj.jpg", "Torre de reloj del Museo de Cera de Tijuana")}</div>
  </div>
</section>
<section class="pv-section pv-tight" id="faq">
  <div class="mct-container" style="max-width:900px">
    <div class="pv-head mct-reveal">{t("p", "Preguntas frecuentes", "FAQ", "mct-kicker")}{t("h2", "Resolvemos <em>tus dudas</em>", "We answer <em>your questions</em>")}</div>
    {faq_html}
  </div>
</section>
{cta("figura-cantinflas.jpg")}'''
    page("visita.html", "Visítanos · Museo de Cera", "Visit · Wax Museum", "Horario por temporada, tarifas y cómo llegar al Museo de Cera de Tijuana.", "visita.html", visita)

    # ------------------------------------------------ GRUPOS
    def field(fid, typ, es, en, req=True, full=False, ph_es="", ph_en=""):
        ph = (' placeholder="%s" data-en-attr="placeholder|%s"' % (e(ph_es), e(ph_en))) if ph_es else ""
        ctl = ('<textarea id="%s" name="%s"%s%s></textarea>' if typ == "textarea" else '<input id="%s" name="%s" type="' + typ + '"%s%s>') % (fid, fid, " required" if req else "", ph)
        return f'<label class="{"full" if full else ""}" for="{fid}">{t("span", es, en)}{ctl}</label>'
    grupos = f'''{page_hero("sala-historia-prehispanica.jpg", "Grupos y escuelas", "Groups & schools", "Grupos y escuelas", "Groups & schools",
                            "La clase de historia <em>más memorable</em>", "The most <em>memorable</em> history lesson",
                            "Visitas para escuelas, agencias de viaje, empresas y grupos organizados. Aprender nunca fue tan emocionante.",
                            "Visits for schools, tour operators, companies and organized groups. Learning has never been this exciting.")}
<section class="pv-section">
  <div class="mct-container">
    <div class="pv-head mct-reveal">{t("p", "Beneficios", "Benefits", "mct-kicker")}{t("h2", "Diseñado para <em>aprender y convivir</em>", "Designed to <em>learn and connect</em>")}</div>
    <div class="pv-grid pv-grid-4 mct-stagger">
      <div class="mct-glass mct-feature">{icon("book")}{t("h3", "Ligado al programa escolar", "Linked to the curriculum")}{t("p", "Época prehispánica, Independencia y Revolución: historia de México que se ve y se recuerda.", "Pre-Hispanic era, Independence and Revolution: Mexican history you can see and remember.")}</div>
      <div class="mct-glass mct-feature">{icon("tag")}{t("h3", "Tarifas preferenciales", "Special rates")}{t("p", "Precios especiales para grupos escolares y organizados con reserva previa.", "Special prices for school and organized groups with advance booking.")}</div>
      <div class="mct-glass mct-feature">{icon("bus")}{t("h3", "Agencias y tours", "Agencies & tours")}{t("p", "Una parada ideal en recorridos turísticos por el Centro de Tijuana.", "An ideal stop on Downtown Tijuana sightseeing tours.")}</div>
      <div class="mct-glass mct-feature">{icon("star")}{t("h3", "Empresas", "Companies")}{t("p", "Una actividad de integración diferente para equipos de trabajo.", "A different team-building activity for your staff.")}</div>
    </div>
  </div>
</section>
<section class="pv-section pv-tight">
  <div class="mct-container pv-row pv-row--top">
    <div class="mct-reveal-left">
      {t("p", "Solicita tu visita", "Request your visit", "mct-kicker")}
      {t("h2", "Reserva para tu <em>grupo</em>", "Book for your <em>group</em>")}
      {t("p", "Completa el formulario y te contactaremos para confirmar fecha, horario y tarifa. También puedes llamarnos al <strong>(664) 688 2478</strong>.", "Fill out the form and we will contact you to confirm date, time and rate. You can also call us at <strong>+52 (664) 688 2478</strong>.")}
      <div class="mct-zoom" style="margin-top:26px">{img("figura-miguel-hidalgo.jpg", "Figura de cera de Miguel Hidalgo")}</div>
    </div>
    <form class="pv-form mct-glass mct-reveal-right" novalidate>
      {field("g-name", "text", "Responsable", "Contact name")}
      {field("g-inst", "text", "Escuela o empresa", "School or company")}
      {field("g-email", "email", "Correo", "Email")}
      {field("g-phone", "tel", "Teléfono / WhatsApp", "Phone / WhatsApp")}
      {field("g-date", "date", "Fecha deseada", "Preferred date")}
      {field("g-people", "number", "Número de personas", "Number of people")}
      {field("g-msg", "textarea", "Comentarios", "Comments", False, True, "Edades, horario preferido, necesidades especiales…", "Ages, preferred time, special needs…")}
      {t("button", "Enviar solicitud", "Send request", "mct-btn", 'type="submit"')}
    </form>
  </div>
</section>'''
    page("grupos.html", "Grupos y escuelas · Museo de Cera", "Groups & schools · Wax Museum", "Visitas escolares y de grupo al Museo de Cera de Tijuana.", "visita.html", grupos)

    # ------------------------------------------------ BLOG + artículos
    blog = f'''{page_hero("figura-leonardo-da-vinci.jpg", "Blog", "Blog", "Blog", "Blog",
                          "Historias, guías y <em>secretos del museo</em>", "Stories, guides and <em>museum secrets</em>",
                          "Qué hacer en Tijuana, historia de México, detrás de escena y consejos para tu visita.",
                          "Things to do in Tijuana, Mexican history, behind the scenes and tips for your visit.", short=True)}
<section class="pv-section"><div class="mct-container">{post_cards(POSTS)}</div></section>'''
    page("blog.html", "Blog · Museo de Cera", "Blog · Wax Museum", "Blog del Museo de Cera de Tijuana.", "blog.html", blog)
    cat = {g: (es[0], en[0]) for g, es, en in CATEGORIAS}
    for p in POSTS:
        c_es, c_en = cat[p["cat"]]
        related = [q for q in POSTS if q is not p][:3]
        art = f'''<section class="pv-hero" style="background-position:center 35%">
  <div class="pv-hero__bg" style="background-image:url('{IMG}{BLOG_IMG[p["group"]]}');background-position:center 35%"></div>
  <div class="mct-container mct-reveal-3d">
    <div class="pv-crumbs"><a href="index.html" data-en="Home">Inicio</a> / <a href="blog.html">Blog</a></div>
    <div class="pv-meta">{t("span", c_es, c_en)}<span>{p["date"][:10]}</span>{t("span", "5 min de lectura", "5 min read")}</div>
    {t("h1", p["es"]["title"], p["en"]["title"], attrs='style="max-width:20ch;margin-top:16px"')}
  </div>
</section>
<article class="pv-article">
  {block(fix_links(p["es"]["content"].strip()), fix_links(p["en"]["content"].strip()))}
  <aside class="mct-glass pv-center" style="padding:40px 30px;margin-top:50px">
    {t("p", "Vive la experiencia", "Live the experience", "mct-kicker")}
    {t("h2", "Más de 80 personajes te esperan", "More than 80 characters await you", attrs='style="margin-top:0"')}
    <div class="pv-btns">{t("a", "Planea tu visita", "Plan your visit", "mct-btn", 'href="visita.html"')}</div>
  </aside>
</article>
<section class="pv-section pv-tight"><div class="mct-container">
  <div class="pv-head">{t("p", "Sigue leyendo", "Keep reading", "mct-kicker")}</div>
  {post_cards(related)}
</div></section>'''
        page(post_file(p), p["es"]["title"], p["en"]["title"], p["es"]["rm_desc"], "blog.html", art)

    # ------------------------------------------------ CONTACTO
    contacto = f'''{page_hero("fachada-entrada-museo.jpg", "Contacto", "Contact", "Contacto", "Contact",
                              "Hablemos de <em>tu visita</em>", "Let's talk about <em>your visit</em>",
                              "¿Preguntas sobre horarios, tarifas o visitas grupales? Escríbenos y con gusto te atendemos.",
                              "Questions about hours, tickets or group visits? Write to us and we will be happy to help.", short=True)}
<section class="pv-section">
  <div class="mct-container pv-row pv-row--top">
    <div class="mct-reveal-left">
      {t("p", "Información de contacto", "Contact information", "mct-kicker")}
      {t("h2", "Museo de Cera <em>de Tijuana</em>", "Tijuana <em>Wax Museum</em>")}
      {contact_list()}
      <div style="margin-top:20px">{maplink()}</div>
    </div>
    <form class="pv-form mct-glass mct-reveal-right" novalidate>
      {field("c-name", "text", "Nombre", "Name")}
      {field("c-email", "email", "Correo electrónico", "Email")}
      {field("c-phone", "tel", "Teléfono", "Phone", False)}
      {field("c-subject", "text", "Asunto", "Subject")}
      {field("c-msg", "textarea", "Mensaje", "Message", True, True, "¿En qué podemos ayudarte?", "How can we help you?")}
      {t("button", "Enviar mensaje", "Send message", "mct-btn", 'type="submit"')}
    </form>
  </div>
</section>'''
    page("contacto.html", "Contacto · Museo de Cera", "Contact · Wax Museum", "Contacto del Museo de Cera de Tijuana.", "contacto.html", contacto)

    # ------------------------------------------------ PRIVACIDAD
    priv = f'''<section class="pv-section" style="padding-top:calc(var(--mct-header-h) + 80px)"><div class="pv-article" style="padding-top:0">
  {t("p", "Legal", "Legal", "mct-kicker")}{t("h1", "Aviso de privacidad", "Privacy policy", attrs='style="font-size:clamp(2rem,5vw,3.2rem)"')}
  {block("<p><strong>Museo de Cera de Tijuana</strong>, con domicilio en Calle 1ª (Artículo 123) #8281, Zona Centro, Tijuana, B.C., C.P. 22000, es responsable del uso y protección de sus datos personales, conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares.</p><h2>Datos que recabamos</h2><p>Nombre, correo electrónico, teléfono, institución y la información que nos proporcione en los formularios de este sitio.</p><h2>Finalidades</h2><p>Atender solicitudes de información, gestionar reservas de grupos y enviar información del museo cuando usted lo autorice.</p><h2>Derechos ARCO</h2><p>Puede acceder, rectificar, cancelar u oponerse al uso de sus datos escribiendo a info@museodeceratijuana.com.</p><h2>Cookies</h2><p>Este sitio puede usar cookies para mejorar la navegación y obtener estadísticas de uso.</p>",
         "<p><strong>Museo de Cera de Tijuana</strong>, located at Calle 1ª (Artículo 123) #8281, Zona Centro, Tijuana, B.C. 22000, Mexico, is responsible for the use and protection of your personal data under Mexico's Federal Law on the Protection of Personal Data Held by Private Parties.</p><h2>Data we collect</h2><p>Name, email, phone, institution and any information you provide through the forms on this site.</p><h2>Purposes</h2><p>To answer requests, manage group bookings and send museum information when you authorize it.</p><h2>Your rights</h2><p>You may access, rectify, cancel or object to the use of your data by writing to info@museodeceratijuana.com.</p><h2>Cookies</h2><p>This site may use cookies to improve browsing and obtain usage statistics.</p>")}
</div></section>'''
    page("aviso-de-privacidad.html", "Aviso de privacidad · Museo de Cera", "Privacy policy · Wax Museum", "Aviso de privacidad del Museo de Cera de Tijuana.", "", priv)

    print("Páginas:", sorted(f for f in os.listdir(OUT) if f.endswith(".html")))


if __name__ == "__main__":
    build()
