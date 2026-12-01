# -*- coding: utf-8 -*-
"""Páginas del sitio en Español (predeterminado) e Inglés, construidas para Elementor."""
from elementor import (con, heading, kicker, text, button, image, html, shortcode, counter,
                       icon_box, icon_list, slider, gmap, gallery, accordion, posts, form,
                       spacer, pad)

SLUGS = {
    "home": ("inicio", "home"),
    "historia": ("nosotros", "about"),
    "salas": ("salas", "exhibits"),
    "galeria": ("galeria", "gallery"),
    "visita": ("visita", "visit"),
    "grupos": ("grupos-y-escuelas", "groups-and-schools"),
    "blog": ("blog", "wax-museum-blog"),
    "contacto": ("contacto", "contact"),
    "privacidad": ("aviso-de-privacidad", "privacy-policy"),
}

ADDRESS = "Calle 1ª (Artículo 123) #8281, esq. Av. Madero, Zona Centro, Tijuana, B.C. 22000"
MAP_Q = "Museo de Cera de Tijuana, Calle 1a 8281, Zona Centro, 22000 Tijuana, B.C."
PHONE = "(664) 688 2478"
TEL = "tel:+526646882478"
EMAIL = "info@museodeceratijuana.com"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Museo+de+Cera+Tijuana+Calle+1a+8281"


def U(group, lang, anchor=""):
    slug = SLUGS[group][0 if lang == "es" else 1]
    if group == "home":
        base = "/" if lang == "es" else "/en/"
    else:
        base = ("/" if lang == "es" else "/en/") + slug + "/"
    return base + anchor


def section_head(k, title, lead=None, center=True):
    items = [kicker(k, "center" if center else None), heading(title, "h2", "mct-title", "center" if center else None)]
    if lead:
        items.append(text("<p>%s</p>" % lead, "mct-lead" + (" mct-center" if center else "")))
    return con(*items, cls="mct-reveal" + (" mct-center" if center else ""), boxed=False, gap=6,
               align="center" if center else None)


def page_hero(bg, k, title, lead, min_h=78):
    return con(
        kicker(k),
        heading(title, "h1", "mct-title"),
        text("<p>%s</p>" % lead, "mct-lead"),
        cls="mct-page-hero mct-reveal-3d", bg=bg, min_h=min_h, justify="flex-end",
        pad_=pad(190, 24, 90, 24), parallax=True, gap=8,
    )


def cta_band(lang, bg="fachada-centro-tijuana.jpg"):
    L = (lambda es, en: es if lang == "es" else en)
    return con(
        con(
            kicker(L("Te esperamos en el Centro", "See you Downtown"), "center"),
            heading(L("Tu próxima gran historia empieza <em>en el Centro de Tijuana</em>",
                      "Your next great story starts <em>in Downtown Tijuana</em>"), "h2", "mct-title", "center"),
            text("<p>" + L("Más de 80 figuras, diez salas y una mazmorra que te pondrá a prueba. Ven en familia, con amigos o con tu escuela.",
                           "More than 80 figures, ten halls and a dungeon that will test you. Come with family, friends or your school.") + "</p>", "mct-lead mct-center"),
            con(button(L("Planea tu visita", "Plan your visit"), U("visita", lang)),
                button(L("Cómo llegar", "Get directions"), MAPS_URL, "mct-btn--ghost", external=True),
                row=True, boxed=False, gap=14, justify="center", extra={"flex_direction_mobile": "row", "flex_wrap": "wrap"}),
            cls="mct-reveal-3d mct-center", gap=10, align="center",
        ),
        cls="mct-page-hero", bg=bg, min_h=70, justify="center", pad_=pad(120, 24), parallax=True,
    )


SALAS_ES = [
    ("historia", "figura-miguel-hidalgo.jpg", "01", "Sala de Historia",
     "Del esplendor prehispánico a la Independencia: Hidalgo, Cuauhtémoc, Hernán Cortés y los protagonistas que forjaron México."),
    ("politica", "figura-venustiano-carranza.jpg", "02", "Sala de Política",
     "Líderes que cambiaron el rumbo de su tiempo: Venustiano Carranza, Mahatma Gandhi, Barack Obama y más."),
    ("celebridades", "figura-cantinflas.jpg", "03", "Sala de Celebridades",
     "Cantinflas, María Félix, Lola Beltrán, Ramón Ayala y estrellas de Hollywood para la foto perfecta."),
    ("terror", "sala-terror-hombre-lobo.jpg", "04", "Mazmorra del Terror",
     "Casi a oscuras te esperan Drácula, el Hombre Lobo y Freddy Krueger. Solo para valientes."),
]
SALAS_EN = [
    ("historia", "figura-miguel-hidalgo.jpg", "01", "History Hall",
     "From pre-Hispanic splendor to Independence: Hidalgo, Cuauhtémoc, Hernán Cortés and the protagonists who forged Mexico."),
    ("politica", "figura-venustiano-carranza.jpg", "02", "Politics Hall",
     "Leaders who changed the course of their time: Venustiano Carranza, Mahatma Gandhi, Barack Obama and more."),
    ("celebridades", "figura-cantinflas.jpg", "03", "Celebrities Hall",
     "Cantinflas, María Félix, Lola Beltrán, Ramón Ayala and Hollywood stars for the perfect photo."),
    ("terror", "sala-terror-hombre-lobo.jpg", "04", "Horror Dungeon",
     "In near darkness, Dracula, the Wolf Man and Freddy Krueger await. For the brave only."),
]


def sala_cards(lang):
    salas = SALAS_ES if lang == "es" else SALAS_EN
    cards = []
    for anchor, bg, num, title, desc in salas:
        cards.append(con(
            html("<span class='mct-card__num'>%s</span>" % ("SALA " + num if lang == "es" else "HALL " + num)),
            heading(title, "h3", "mct-card__title"),
            text("<p>%s</p>" % desc),
            cls="mct-card mct-tilt", bg=bg, width=23.5, boxed=False, justify="flex-end",
            href=U("salas", lang, "#" + anchor), pad_=pad(30), gap=4,
        ))
    return con(*cards, cls="mct-stagger", row=True, wrap=True, boxed=False, gap=24)


# =====================================================================  INICIO
def page_home(lang):
    L = (lambda es, en: es if lang == "es" else en)
    slides = [
        dict(img="fachada-museo-de-cera-tijuana.jpg", thumb=L("El museo", "The museum"), focus="center top",
             kicker=L("Desde 1993 · Centro de Tijuana", "Since 1993 · Downtown Tijuana"),
             title=L("Museo de Cera de <em>Tijuana</em>", "Tijuana <em>Wax Museum</em>"),
             text=L("El segundo museo de cera más importante de Latinoamérica: más de 80 figuras de héroes, líderes, estrellas y monstruos te esperan.",
                    "The second most important wax museum in Latin America: more than 80 figures of heroes, leaders, stars and monsters await you."),
             btn=L("Planea tu visita", "Plan your visit"), url=U("visita", lang),
             btn2=L("Explora las salas", "Explore the halls"), url2=U("salas", lang)),
        dict(img="figura-miguel-hidalgo.jpg", thumb=L("Historia", "History"), focus="center top",
             kicker=L("Sala 01 · Historia de México", "Hall 01 · Mexican History"),
             title=L("Héroes que forjaron <em>una nación</em>", "Heroes who forged <em>a nation</em>"),
             text=L("Miguel Hidalgo toca la campana de Dolores. Cuauhtémoc, Hernán Cortés y el México prehispánico completan el recorrido.",
                    "Miguel Hidalgo rings the bell of Dolores. Cuauhtémoc, Hernán Cortés and pre-Hispanic Mexico complete the tour."),
             btn=L("Descubre la sala", "Discover the hall"), url=U("salas", lang, "#historia")),
        dict(img="figura-cantinflas.jpg", thumb=L("Celebridades", "Celebrities"), focus="center top",
             kicker=L("Sala 03 · Celebridades", "Hall 03 · Celebrities"),
             title=L("Estrellas que <em>nunca se apagan</em>", "Stars that <em>never fade</em>"),
             text=L("Cantinflas, María Félix, Lola Beltrán y Ramón Ayala: posa junto a las leyendas del cine y la música.",
                    "Cantinflas, María Félix, Lola Beltrán and Ramón Ayala: pose next to legends of film and music."),
             btn=L("Ver celebridades", "See the celebrities"), url=U("salas", lang, "#celebridades")),
        dict(img="figura-maria-felix.jpg", thumb=L("La Doña", "La Doña"), focus="center top",
             kicker=L("Época de oro del cine mexicano", "Golden age of Mexican cinema"),
             title=L("La mirada de <em>María Félix</em>", "The gaze of <em>María Félix</em>"),
             text=L("Cada figura es un retrato tridimensional: la mirada, los gestos y el vestuario de una época irrepetible.",
                    "Every figure is a three-dimensional portrait: the gaze, the gestures and the wardrobe of an unrepeatable era."),
             btn=L("Ver la galería", "See the gallery"), url=U("galeria", lang)),
        dict(img="sala-terror-hombre-lobo.jpg", thumb=L("Terror", "Horror"),
             kicker=L("Sala 04 · Solo para valientes", "Hall 04 · For the brave only"),
             title=L("¿Te atreves a entrar a <em>la mazmorra</em>?", "Do you dare to enter <em>the dungeon</em>?"),
             text=L("Casi a oscuras te esperan Drácula, el Hombre Lobo y Freddy Krueger. Tu valor está a punto de ponerse a prueba.",
                    "In near darkness, Dracula, the Wolf Man and Freddy Krueger await. Your courage is about to be tested."),
             btn=L("Entra si te atreves", "Enter if you dare"), url=U("salas", lang, "#terror")),
    ]
    intro = con(
        con(image("visita-familiar.jpg", "mct-zoom mct-mask-reveal", tilt=True), width=48, boxed=False),
        con(
            kicker(L("Museo de Cera de Tijuana", "Tijuana Wax Museum")),
            heading(L("El segundo museo de cera más importante de <em>Latinoamérica</em>",
                      "The second most important wax museum in <em>Latin America</em>"), "h2"),
            text(L("<p>Inaugurado en <strong>1993</strong>, el <strong>Museo de Cera de Tijuana</strong> reúne más de <strong>80 réplicas</strong> de personajes históricos, artistas y leyendas del cine y la televisión. Un recorrido donde la historia de México y del mundo se puede mirar de frente.</p><p>Es un museo en el que tanto niños como mayores se divierten buscando el parecido de las figuras con sus modelos, o viendo representaciones en tres dimensiones de los habitantes del pasado.</p>",
                   "<p>Opened in <strong>1993</strong>, the <strong>Tijuana Wax Museum</strong> brings together more than <strong>80 replicas</strong> of historical figures, artists and film and television legends. A tour where the history of Mexico and the world can be seen face to face.</p><p>It is a museum where kids and adults alike have fun spotting the resemblance between the figures and their models, or seeing three-dimensional portrayals of the people of the past.</p>")),
            con(counter(1993, "", L("Año de apertura", "Opening year")),
                counter(80, "+", L("Figuras de cera", "Wax figures")),
                counter(10, "", L("Salas", "Halls")),
                counter(4, "", L("Áreas temáticas", "Themed areas")),
                cls="mct-stats", row=True, boxed=False, gap=20, wrap=True,
                extra={"flex_direction_mobile": "row"}),
            button(L("Conoce nuestra historia", "Discover our story"), U("historia", lang)),
            width=48, boxed=False, gap=14, cls="mct-reveal-right",
        ),
        row=True, gap=60, align="center", pad_=pad(130, 24), cls="mct-section",
    )
    salas = con(
        section_head(L("Recorrido", "The tour"), L("Cuatro mundos, <em>diez salas</em>", "Four worlds, <em>ten halls</em>"),
                     L("Época prehispánica, misiones de Baja California, leyendas e historias y héroes de México, más los ídolos del espectáculo y un rincón para pasar miedo.",
                       "Pre-Hispanic Mexico, Baja California missions, legends and stories and heroes of Mexico, plus showbiz icons and a corner made for chills.")),
        spacer(30), sala_cards(lang),
        con(button(L("Ver todas las salas", "See all halls"), U("salas", lang), "mct-btn--ghost", "center"), boxed=False, pad_=pad(30, 0, 0, 0)),
        pad_=pad(40, 24, 130, 24), gap=10,
    )
    mazmorra = con(
        con(
            html("<p class='mct-kicker mct-flicker'>%s</p>" % L("Solo para valientes", "For the brave only")),
            heading(L("La Mazmorra del <em>Terror</em>", "The Horror <em>Dungeon</em>"), "h2", "mct-title mct-flicker", "center"),
            text("<p>" + L("En una mazmorra casi a oscuras se esconden los personajes clásicos del terror: Drácula, Freddy Krueger y el Hombre Lobo. Mueve tu linterna… si te atreves.",
                           "In an almost pitch-dark dungeon hide the classic horror characters: Dracula, Freddy Krueger and the Wolf Man. Move your flashlight… if you dare.") + "</p>", "mct-lead mct-center"),
            button(L("Entra si te atreves", "Enter if you dare"), U("salas", lang, "#terror"), "mct-btn--red", "center"),
            cls="mct-linterna__content mct-center", gap=10, align="center",
        ),
        cls="mct-linterna", bg="hero-mazmorra-terror.jpg", min_h=92, justify="center", pad_=pad(120, 24), boxed=True,
    )
    por_que = con(
        section_head(L("¿Por qué te gustará?", "Why you will love it"),
                     L("Una experiencia que <em>se queda contigo</em>", "An experience that <em>stays with you</em>")),
        spacer(20),
        con(
            icon_box("fas fa-users", L("Diversión en familia", "Family fun"),
                     L("Niños y adultos juegan a descubrir el parecido de cada figura con su modelo.", "Kids and adults play at spotting each figure's resemblance to its model.")),
            icon_box("fas fa-landmark", L("Historia en 3D", "History in 3D"),
                     L("Del México prehispánico a la Revolución: aprende mirando a los protagonistas a los ojos.", "From pre-Hispanic Mexico to the Revolution: learn by looking the protagonists in the eye.")),
            icon_box("fas fa-camera-retro", L("Fotos inolvidables", "Unforgettable photos"),
                     L("Posa junto a héroes, estrellas y monstruos. Tus redes sociales te lo agradecerán.", "Pose with heroes, stars and monsters. Your social feed will thank you.")),
            icon_box("fas fa-map-marker-alt", L("En el corazón del Centro", "In the heart of Downtown"),
                     L("A unas cuadras de la Avenida Revolución, ideal para combinar con comida y compras.", "A few blocks from Avenida Revolución, perfect to combine with food and shopping.")),
            row=True, wrap=True, boxed=False, gap=24, cls="mct-stagger",
            extra={"flex_direction_mobile": "column"},
        ),
        pad_=pad(130, 24), gap=10,
    )
    # cada icon-box ocupa 1/4
    for el in por_que["elements"][2]["elements"]:
        el["settings"]["_flex_size"] = "custom"
        el["settings"]["_element_custom_width"] = {"unit": "%", "size": 23}
        el["settings"]["_element_width"] = "initial"
        el["settings"]["_element_custom_width_tablet"] = {"unit": "%", "size": 47}
        el["settings"]["_element_custom_width_mobile"] = {"unit": "%", "size": 100}
    visita = con(
        con(
            kicker(L("Planea tu visita", "Plan your visit")),
            heading(L("Te esperamos en la <em>Zona Centro</em>", "See you in <em>Downtown Tijuana</em>"), "h2"),
            icon_list([
                ("fas fa-map-marker-alt", ADDRESS, MAPS_URL),
                ("fas fa-clock", L("Verano: L–V 10–18 h, S–D 10–19 h · Invierno: L–V 10–17 h, S–D 10–18 h", "Summer: Mon–Fri 10am–6pm, Sat–Sun 10am–7pm · Winter: Mon–Fri 10am–5pm, Sat–Sun 10am–6pm"), ""),
                ("fas fa-phone", PHONE, TEL),
                ("fas fa-envelope", EMAIL, "mailto:" + EMAIL),
            ]),
            con(button(L("Horarios y tarifas", "Hours & tickets"), U("visita", lang, "#tarifas")),
                button(L("Grupos y escuelas", "Groups & schools"), U("grupos", lang), "mct-btn--ghost"),
                row=True, boxed=False, gap=14, extra={"flex_direction_mobile": "row", "flex_wrap": "wrap"}),
            width=42, boxed=False, gap=14, cls="mct-reveal-left",
        ),
        con(gmap(MAP_Q, 480), width=55, boxed=False, cls="mct-reveal-right mct-zoom"),
        row=True, gap=50, align="center", pad_=pad(40, 24, 130, 24),
    )
    blog = con(
        section_head("Blog", L("Historias, guías y <em>secretos del museo</em>", "Stories, guides and <em>museum secrets</em>")),
        spacer(20), posts(lang, 3),
        con(button(L("Ver el blog", "Visit the blog"), U("blog", lang), "mct-btn--ghost", "center"), boxed=False, pad_=pad(30, 0, 0, 0)),
        pad_=pad(40, 24, 130, 24), gap=10,
    )
    els = [
        con(slider(slides, L("Desliza para explorar", "Scroll to explore")), boxed=False, pad_=pad(0)),
        con(shortcode("[mct_marquee]"), boxed=False, pad_=pad(0)),
        intro, salas, mazmorra, por_que, visita, blog, cta_band(lang),
    ]
    return dict(
        group="home",
        title=L("Inicio", "Home"),
        rm_title=L("Museo de Cera de Tijuana | +80 Figuras de Cera desde 1993",
                   "Tijuana Wax Museum | 80+ Wax Figures Since 1993"),
        rm_desc=L("Visita el Museo de Cera de Tijuana en la Zona Centro: más de 80 figuras de héroes de México, estrellas del cine y la mazmorra del terror. ¡Planea tu visita!",
                  "Visit the Tijuana Wax Museum in Downtown Tijuana: 80+ wax figures of Mexican heroes, movie stars and a horror dungeon. Plan your visit today!"),
        kw=L("museo de cera tijuana,museo de cera,qué hacer en tijuana,museos en tijuana",
             "tijuana wax museum,wax museum tijuana mexico,things to do in tijuana,tijuana attractions"),
        featured="hero-gran-salon.jpg", elements=els, pillar=True,
    )


# =====================================================================  HISTORIA
def page_historia(lang):
    L = (lambda es, en: es if lang == "es" else en)
    timeline = L(
        "<div class='mct-timeline'>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>1993</div><h3>Abre sus puertas</h3><p>El Museo de Cera de Tijuana se inaugura en la Zona Centro, en la Calle 1ª esquina con Av. Madero.</p></div>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>+80</div><h3>Una colección que crece</h3><p>Más de 80 réplicas de personajes históricos, artistas y leyendas del cine y la televisión.</p></div>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>10 salas</div><h3>Cuatro áreas temáticas</h3><p>Época prehispánica, periodo misionero de Baja California e historia de Tijuana, leyendas e historias y héroes de México.</p></div>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>Hoy</div><h3>Un clásico de Tijuana</h3><p>Considerado el segundo museo de cera de su tipo en Latinoamérica, recibe a familias, escuelas y viajeros de todo el mundo.</p></div>"
        "</div>",
        "<div class='mct-timeline'>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>1993</div><h3>Doors open</h3><p>The Tijuana Wax Museum opens in Downtown Tijuana, on Calle 1ª at the corner of Av. Madero.</p></div>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>80+</div><h3>A growing collection</h3><p>More than 80 replicas of historical figures, artists and film and television legends.</p></div>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>10 halls</div><h3>Four themed areas</h3><p>Pre-Hispanic Mexico, the missionary period of Baja California and Tijuana history, legends and stories, and heroes of Mexico.</p></div>"
        "<div class='mct-timeline__item mct-reveal'><div class='mct-timeline__year'>Today</div><h3>A Tijuana classic</h3><p>Considered the second wax museum of its kind in Latin America, welcoming families, schools and travelers from around the world.</p></div>"
        "</div>")
    els = [
        page_hero("fachada-torre-reloj.jpg", L("Nuestra historia", "Our history"),
                  L("Más de tres décadas dando <em>vida a la historia</em>", "Over three decades bringing <em>history to life</em>"),
                  L("Desde 1993, el Museo de Cera de Tijuana es el lugar donde héroes, leyendas y estrellas se encuentran contigo.",
                    "Since 1993, the Tijuana Wax Museum has been the place where heroes, legends and stars come face to face with you.")),
        con(
            con(
                kicker(L("Historia", "History")),
                heading(L("Un museo único en <em>la frontera</em>", "A one-of-a-kind museum <em>on the border</em>"), "h2"),
                text(L("<p>Inaugurado en <strong>1993</strong>, el Museo de Cera de Tijuana está considerado como el <strong>segundo de su tipo en toda Latinoamérica</strong>, con más de <strong>80 réplicas</strong> de personajes históricos, artistas y leyendas del cine y la televisión.</p><p>Cuenta con <strong>diez salas distribuidas en cuatro áreas temáticas</strong>: Época prehispánica de México; Periodo misionero de Baja California e historia de Tijuana; Leyendas e historias; y Héroes de México. En ellas pueden verse réplicas de personajes como Hidalgo, Moctezuma, Zapata, J.F. Kennedy, Gandhi o Juan Pablo II, y también de ídolos del espectáculo: Cantinflas, Marilyn Monroe, Pedro Infante, Elvis Presley…</p><p>Y no falta un rincón para pasar miedo: en una mazmorra, casi a oscuras, se encuentran los personajes clásicos del terror, como Drácula, Freddy Krueger y el Hombre Lobo.</p>",
                       "<p>Opened in <strong>1993</strong>, the Tijuana Wax Museum is considered the <strong>second of its kind in all of Latin America</strong>, with more than <strong>80 replicas</strong> of historical figures, artists and film and television legends.</p><p>It has <strong>ten halls across four themed areas</strong>: Pre-Hispanic Mexico; the Missionary Period of Baja California and Tijuana history; Legends &amp; Stories; and Heroes of Mexico. There you can see replicas of figures such as Hidalgo, Moctezuma, Zapata, J.F. Kennedy, Gandhi and Pope John Paul II, as well as showbiz icons: Cantinflas, Marilyn Monroe, Pedro Infante, Elvis Presley…</p><p>And there is always a corner for a good scare: in an almost pitch-dark dungeon you will find the classic horror characters, such as Dracula, Freddy Krueger and the Wolf Man.</p>")),
                width=52, boxed=False, gap=12, cls="mct-reveal-left",
            ),
            con(html(timeline), width=42, boxed=False),
            row=True, gap=60, pad_=pad(130, 24),
        ),
        con(
            section_head(L("¿Por qué te gustará?", "Why you will love it"),
                         L("Diversión y aprendizaje <em>para todas las edades</em>", "Fun and learning <em>for all ages</em>"),
                         L("Es un museo en el que tanto niños como mayores se divertirán buscando el parecido de las figuras con sus modelos, o viendo representaciones en tres dimensiones de los habitantes del pasado.",
                           "It is a museum where kids and adults alike will have fun spotting the resemblance between the figures and their models, or seeing three-dimensional portrayals of the people of the past.")),
            spacer(20),
            con(
                icon_box("fas fa-child", L("Para niños", "For kids"), L("Aprenden historia jugando y descubriendo personajes.", "They learn history through play and discovery.")),
                icon_box("fas fa-graduation-cap", L("Para estudiantes", "For students"), L("Un complemento visual para las clases de historia de México.", "A visual complement to Mexican history classes.")),
                icon_box("fas fa-globe-americas", L("Para viajeros", "For travelers"), L("Una puerta de entrada a la historia de México y Baja California.", "A gateway to the history of Mexico and Baja California.")),
                icon_box("fas fa-ghost", L("Para valientes", "For the brave"), L("La mazmorra del terror pondrá a prueba tus nervios.", "The horror dungeon will put your nerves to the test.")),
                row=True, wrap=True, boxed=False, gap=24, cls="mct-stagger",
            ),
            anchor="por-que", pad_=pad(40, 24, 130, 24), gap=10,
        ),
        con(
            con(image("taller-escultor-cera.jpg", "mct-zoom mct-mask-reveal", tilt=True), width=50, boxed=False),
            con(
                kicker(L("El arte de la cera", "The art of wax")),
                heading(L("Cada figura es una <em>obra de arte</em>", "Every figure is a <em>work of art</em>"), "h2"),
                text(L("<p>Detrás de cada réplica hay un proceso artesanal minucioso: investigación, escultura, moldes, vaciado en cera, cabello colocado hebra por hebra y capas de pintura que imitan la piel humana. El resultado son retratos tridimensionales que parecen a punto de hablar.</p>",
                       "<p>Behind every replica is a meticulous handcrafted process: research, sculpting, molds, wax casting, hair inserted strand by strand and layers of paint that mimic human skin. The result: three-dimensional portraits that seem about to speak.</p>")),
                button(L("Descubre cómo se hace", "See how it is made"),
                       L("/como-se-hace-una-figura-de-cera/", "/en/how-is-a-wax-figure-made/"), "mct-btn--ghost"),
                width=46, boxed=False, gap=12, cls="mct-reveal-right",
            ),
            row=True, gap=60, align="center", anchor="arte", pad_=pad(40, 24, 130, 24),
        ),
        cta_band(lang),
    ]
    return dict(
        group="historia",
        title=L("Nosotros", "About us"),
        rm_title=L("Historia del Museo de Cera de Tijuana | Desde 1993", "History of the Tijuana Wax Museum | Since 1993"),
        rm_desc=L("Inaugurado en 1993, el Museo de Cera de Tijuana es el segundo de su tipo en Latinoamérica, con más de 80 figuras en 10 salas y 4 áreas temáticas.",
                  "Opened in 1993, the Tijuana Wax Museum is the second of its kind in Latin America, with 80+ wax figures in 10 halls and 4 themed areas."),
        kw=L("historia museo de cera tijuana,museo de cera tijuana 1993,museos en tijuana",
             "tijuana wax museum history,wax museum tijuana,museums in tijuana"),
        featured="hero-gran-salon.jpg", elements=els,
    )


# =====================================================================  SALAS
def page_salas(lang):
    L = (lambda es, en: es if lang == "es" else en)
    salas = SALAS_ES if lang == "es" else SALAS_EN
    long = {
        "historia": L("<p>Del esplendor de Tenochtitlan al grito de Independencia. Aquí conviven la <strong>época prehispánica</strong>, el <strong>periodo misionero de Baja California</strong>, la <strong>historia de Tijuana</strong> y los <strong>héroes de México</strong>: Miguel Hidalgo, Cuauhtémoc, Hernán Cortés, Moctezuma y Emiliano Zapata.</p>",
                      "<p>From the splendor of Tenochtitlan to the cry of Independence. Here you will find <strong>pre-Hispanic Mexico</strong>, the <strong>missionary period of Baja California</strong>, <strong>Tijuana history</strong> and the <strong>heroes of Mexico</strong>: Miguel Hidalgo, Cuauhtémoc, Hernán Cortés, Moctezuma and Emiliano Zapata.</p>"),
        "politica": L("<p>Líderes que marcaron su tiempo, de la Revolución Mexicana a la política mundial: <strong>Venustiano Carranza</strong>, <strong>Mahatma Gandhi</strong>, <strong>Barack Obama</strong>, <strong>J.F. Kennedy</strong> y <strong>Juan Pablo II</strong>. Figuras para conversar sobre paz, liderazgo y fe.</p>",
                      "<p>Leaders who left their mark, from the Mexican Revolution to world politics: <strong>Venustiano Carranza</strong>, <strong>Mahatma Gandhi</strong>, <strong>Barack Obama</strong>, <strong>J.F. Kennedy</strong> and <strong>Pope John Paul II</strong>. Figures that spark conversations about peace, leadership and faith.</p>"),
        "celebridades": L("<p>Luces, cámara… ¡cera! <strong>Cantinflas</strong>, <strong>María Félix</strong>, <strong>Lola Beltrán</strong>, <strong>Ramón Ayala</strong>, <strong>Pedro Infante</strong>, <strong>Harrison Ford</strong>, <strong>Leonardo da Vinci</strong>, <strong>Marilyn Monroe</strong> y <strong>Elvis Presley</strong>: ídolos del cine, la música y la cultura, listos para tu mejor foto.</p>",
                          "<p>Lights, camera… wax! <strong>Cantinflas</strong>, <strong>María Félix</strong>, <strong>Lola Beltrán</strong>, <strong>Ramón Ayala</strong>, <strong>Pedro Infante</strong>, <strong>Harrison Ford</strong>, <strong>Leonardo da Vinci</strong>, <strong>Marilyn Monroe</strong> and <strong>Elvis Presley</strong>: icons of film, music and culture, ready for your best photo.</p>"),
        "terror": L("<p>No falta un rincón para pasar miedo. En una mazmorra, casi a oscuras, se encuentran los personajes clásicos del terror: <strong>Drácula</strong>, el <strong>Hombre Lobo</strong> y <strong>Freddy Krueger</strong>. ¿Te atreves a recorrerla?</p>",
                    "<p>There is always a corner for a good scare. In an almost pitch-dark dungeon you will find the classic horror characters: <strong>Dracula</strong>, the <strong>Wolf Man</strong> and <strong>Freddy Krueger</strong>. Do you dare to walk through it?</p>"),
    }
    main_img = {"historia": "sala-historia-prehispanica.jpg", "politica": "figura-mahatma-gandhi.jpg",
                "celebridades": "sala-celebridades.jpg", "terror": "sala-terror-hombre-lobo.jpg"}
    extra_imgs = {"historia": ["figura-miguel-hidalgo.jpg", "figura-venustiano-carranza.jpg"],
                  "celebridades": ["figura-maria-felix.jpg", "figura-lola-beltran.jpg", "figura-ramon-ayala.jpg", "figura-harrison-ford.jpg"]}
    els = [
        page_hero("sala-celebridades.jpg", L("10 salas · 4 áreas temáticas", "10 halls · 4 themed areas"),
                  L("Salas del <em>Museo de Cera</em>", "Museum <em>Exhibits</em>"),
                  L("Un recorrido de la época prehispánica a las estrellas de Hollywood, con más de 80 figuras de cera y un rincón para pasar miedo.",
                    "A journey from pre-Hispanic times to Hollywood stars, with more than 80 wax figures and a corner made for chills.")),
        con(sala_cards(lang), pad_=pad(110, 24, 40, 24)),
    ]
    for i, (anchor, bg, num, title, desc) in enumerate(salas):
        if anchor == "terror":
            els.append(con(
                con(html("<p class='mct-kicker mct-flicker'>%s %s</p>" % (L("Sala", "Hall"), num)),
                    heading(title, "h2", "mct-title mct-flicker", "center"),
                    text(long[anchor], "mct-lead mct-center"),
                    button(L("Planea tu visita", "Plan your visit"), U("visita", lang), "mct-btn--red", "center"),
                    cls="mct-linterna__content mct-center", gap=10, align="center"),
                cls="mct-linterna", bg=bg, min_h=92, justify="center", pad_=pad(120, 24), anchor=anchor))
            continue
        img_col = con(image(main_img[anchor], "mct-zoom mct-mask-reveal", tilt=True), width=52, boxed=False)
        txt_col = con(kicker("%s %s" % (L("Sala", "Hall"), num)), heading(title, "h2"), text(long[anchor]),
                      width=42, boxed=False, gap=10, cls="mct-reveal-right" if i % 2 == 0 else "mct-reveal-left")
        cols = [img_col, txt_col] if i % 2 == 0 else [txt_col, img_col]
        els.append(con(*cols, row=True, gap=60, align="center", anchor=anchor, pad_=pad(100, 24)))
        if anchor in extra_imgs:
            els.append(con(*[con(image(n, "mct-zoom", "medium_large"), width=23.5 if len(extra_imgs[anchor]) > 2 else 48, boxed=False)
                             for n in extra_imgs[anchor]], row=True, wrap=True, gap=20, cls="mct-stagger", pad_=pad(0, 24, 40, 24)))
    els.append(cta_band(lang, "hero-gran-salon.jpg"))
    return dict(
        group="salas",
        title=L("Salas del Museo de Cera", "Wax Museum Exhibits"),
        rm_title=L("Salas del Museo de Cera de Tijuana | Héroes, Leyendas y Terror", "Tijuana Wax Museum Exhibits | Heroes, Legends & Horror"),
        rm_desc=L("Recorre las salas del Museo de Cera de Tijuana: historia de México, política, celebridades como Cantinflas y María Félix, y la mazmorra del terror.",
                  "Tour the halls of the Tijuana Wax Museum: Mexican history, politics, celebrities like Cantinflas and María Félix, and the horror dungeon."),
        kw=L("salas museo de cera tijuana,figuras de cera,celebridades de cera,mazmorra del terror",
             "tijuana wax museum exhibits,wax figures,heroes of mexico,horror dungeon"),
        featured="hero-prehispanico.jpg", elements=els, pillar=True,
    )


# =====================================================================  GALERÍA
def page_galeria(lang):
    L = (lambda es, en: es if lang == "es" else en)
    imgs = ["fachada-museo-de-cera-tijuana.jpg", "figura-cantinflas.jpg", "figura-mahatma-gandhi.jpg",
            "sala-terror-hombre-lobo.jpg", "figura-maria-felix.jpg", "sala-historia-prehispanica.jpg",
            "figura-ramon-ayala.jpg", "figura-lola-beltran.jpg", "figura-miguel-hidalgo.jpg",
            "sala-celebridades.jpg", "figura-venustiano-carranza.jpg", "figura-harrison-ford.jpg",
            "sala-terror-vampiro.jpg", "figura-leonardo-da-vinci.jpg", "fachada-entrada-museo.jpg"]
    els = [
        page_hero("sala-idolos-espectaculo.jpg", L("Galería", "Gallery"),
                  L("Un vistazo a la <em>magia de la cera</em>", "A glimpse of the <em>magic of wax</em>"),
                  L("Recorre con la mirada nuestras salas, personajes y rincones antes de vivirlos en persona.",
                    "Take a visual tour of our halls, characters and corners before experiencing them in person."), 68),
        con(section_head(L("Galería de fotos", "Photo gallery"), L("Salas, personajes y <em>escenarios</em>", "Halls, characters and <em>settings</em>")),
            spacer(20), con(gallery(imgs, 3), boxed=False, cls="mct-reveal"),
            pad_=pad(110, 24), gap=10),
        con(
            kicker(L("Comparte tu visita", "Share your visit"), "center"),
            heading(L("Etiquétanos con <em>#MuseoDeCeraTijuana</em>", "Tag us with <em>#MuseoDeCeraTijuana</em>"), "h2", "mct-title", "center"),
            text("<p>" + L("Tus fotos con Moctezuma, Pedro Infante o Drácula pueden aparecer en nuestras redes sociales.",
                           "Your photos with Moctezuma, Pedro Infante or Dracula could be featured on our social media.") + "</p>", "mct-lead mct-center"),
            cls="mct-glass mct-center mct-reveal-3d", align="center", gap=8, pad_=pad(60, 30),
            extra={"margin": {"unit": "px", "top": "0", "right": "24", "bottom": "120", "left": "24", "isLinked": False}},
        ),
    ]
    return dict(
        group="galeria",
        title=L("Galería", "Gallery"),
        rm_title=L("Galería de Fotos | Museo de Cera de Tijuana", "Photo Gallery | Tijuana Wax Museum"),
        rm_desc=L("Mira la galería de fotos del Museo de Cera de Tijuana: figuras de cera de héroes, estrellas del cine, la época prehispánica y la mazmorra del terror.",
                  "See the Tijuana Wax Museum photo gallery: wax figures of heroes, movie stars, pre-Hispanic Mexico and the horror dungeon."),
        kw=L("fotos museo de cera tijuana,galería museo de cera,figuras de cera fotos",
             "tijuana wax museum photos,wax museum gallery,wax figures photos"),
        featured="sala-idolos-espectaculo.jpg", elements=els,
    )


# =====================================================================  VISITA
def faq_items(lang):
    L = (lambda es, en: es if lang == "es" else en)
    return [
        (L("¿Dónde se encuentra el Museo de Cera de Tijuana?", "Where is the Tijuana Wax Museum located?"),
         L("Estamos en la Calle 1ª (Artículo 123) #8281, esquina con Av. Madero, Zona Centro, Tijuana, B.C., C.P. 22000, a unas cuadras de la Avenida Revolución.",
           "We are at Calle 1ª (Artículo 123) #8281, corner of Av. Madero, Zona Centro (Downtown), Tijuana, B.C. 22000, a few blocks from Avenida Revolución.")),
        (L("¿Cuál es el horario del museo?", "What are the museum's opening hours?"),
         L("En temporada de verano abrimos de lunes a viernes de 10:00 a 18:00 h y sábado y domingo de 10:00 a 19:00 h. En temporada de invierno, de lunes a viernes de 10:00 a 17:00 h y sábado y domingo de 10:00 a 18:00 h.",
           "In summer season we are open Monday to Friday 10am–6pm and Saturday–Sunday 10am–7pm. In winter season, Monday to Friday 10am–5pm and Saturday–Sunday 10am–6pm.")),
        (L("¿Cuánto dura el recorrido?", "How long does the tour take?"),
         L("La mayoría de los visitantes disfruta el recorrido completo por las diez salas en aproximadamente una hora, aunque puedes tomarte el tiempo que quieras para las fotos.",
           "Most visitors enjoy the full tour of the ten halls in about an hour, but you can take as long as you like for photos.")),
        (L("¿El museo es apto para niños?", "Is the museum suitable for children?"),
         L("¡Sí! Es un museo pensado para toda la familia. Solo ten en cuenta que la Mazmorra del Terror es oscura y puede asustar a los más pequeños; recórrela de su mano.",
           "Yes! The museum is designed for the whole family. Just keep in mind that the Horror Dungeon is dark and may scare little ones; hold their hand as you go through it.")),
        (L("¿Atienden grupos escolares y turísticos?", "Do you welcome school and tour groups?"),
         L("Sí. Escuelas, agencias y empresas pueden solicitar su visita grupal desde la página de Grupos y Escuelas o escribiendo a info@museodeceratijuana.com.",
           "Yes. Schools, tour operators and companies can request a group visit from our Groups & Schools page or by emailing info@museodeceratijuana.com.")),
        (L("¿Cómo llego desde San Diego?", "How do I get there from San Diego?"),
         L("Cruza por la garita de San Ysidro o El Chaparral y toma un taxi o transporte por aplicación hacia la Zona Centro; el trayecto es corto. Recuerda llevar identificación vigente para tu regreso.",
           "Cross at the San Ysidro or El Chaparral port of entry and take a taxi or rideshare to Zona Centro (Downtown); it is a short ride. Remember to bring valid ID for your return.")),
    ]


def price_card(name, amount, note, featured=False, badge=""):
    extra = {}
    cls = "mct-glass mct-price mct-tilt"
    if featured:
        cls += " mct-price--featured"
    c = con(
        kicker(name, "center"),
        heading(amount, "p", "mct-price__amount", "center"),
        text("<p>%s</p>" % note, "mct-center"),
        cls=cls, width=23.5, boxed=False, gap=6, align="center", pad_=pad(40, 28), extra=extra,
    )
    if badge:
        c["settings"]["_attributes"] = "data-badge|" + badge
    return c


def page_visita(lang):
    L = (lambda es, en: es if lang == "es" else en)
    els = [
        page_hero("fachada-centro-tijuana.jpg", L("Planea tu visita", "Plan your visit"),
                  L("Horarios, tarifas y <em>cómo llegar</em>", "Hours, tickets and <em>directions</em>"),
                  L("Todo lo que necesitas saber para disfrutar el Museo de Cera de Tijuana en el corazón de la Zona Centro.",
                    "Everything you need to know to enjoy the Tijuana Wax Museum in the heart of Downtown.")),
        con(
            section_head(L("Tarifas", "Tickets"), L("Elige tu <em>boleto</em>", "Choose your <em>ticket</em>"),
                         L("Precios en pesos mexicanos. Consulta promociones vigentes en taquilla.", "Prices in Mexican pesos. Ask about current promotions at the box office.")),
            spacer(20),
            con(
                price_card(L("Admisión general", "General admission"), "$100", L("Adultos · MXN", "Adults · MXN"), True, L("Más popular", "Most popular")),
                price_card(L("Niños", "Kids"), "$60", L("De 3 a 11 años · MXN", "Ages 3 to 11 · MXN")),
                price_card(L("Estudiantes · INAPAM", "Students · Seniors"), "$70", L("Con credencial vigente · MXN", "With valid ID · MXN")),
                price_card(L("Grupos escolares", "School groups"), L("Desde $50", "From $50"), L("Por alumno · reserva previa", "Per student · booking required")),
                row=True, wrap=True, boxed=False, gap=20, cls="mct-stagger",
            ),
            con(
                icon_list([("fas fa-clock", L("Verano: L–V 10–18 h, S–D 10–19 h · Invierno: L–V 10–17 h, S–D 10–18 h", "Summer: Mon–Fri 10am–6pm, Sat–Sun 10am–7pm · Winter: Mon–Fri 10am–5pm, Sat–Sun 10am–6pm"), ""),
                           ("fas fa-hourglass-half", L("Duración aproximada del recorrido: 1 hora", "Approximate tour length: 1 hour"), ""),
                           ("fas fa-phone", L("Informes: ", "Info: ") + PHONE, TEL)]),
                boxed=False, align="center", pad_=pad(40, 0, 0, 0),
            ),
            anchor="tarifas", pad_=pad(110, 24), gap=10,
        ),
        con(
            con(
                kicker(L("Cómo llegar", "How to get here")),
                heading(L("En el corazón de la <em>Zona Centro</em>", "In the heart of <em>Downtown</em>"), "h2"),
                text(L("<p>El museo se ubica en la <strong>Calle 1ª #8281, esquina con Av. Madero</strong>, a unas cuadras de la emblemática <strong>Avenida Revolución</strong>.</p><ul><li><strong>Desde San Diego:</strong> cruza por San Ysidro o El Chaparral y toma un taxi o transporte por aplicación a la Zona Centro.</li><li><strong>En auto:</strong> hay estacionamientos públicos en las calles cercanas del Centro.</li><li><strong>Caminando:</strong> ideal si ya estás paseando por la Avenida Revolución.</li></ul>",
                       "<p>The museum is located at <strong>Calle 1ª #8281, corner of Av. Madero</strong>, a few blocks from iconic <strong>Avenida Revolución</strong>.</p><ul><li><strong>From San Diego:</strong> cross at San Ysidro or El Chaparral and take a taxi or rideshare to Zona Centro (Downtown).</li><li><strong>By car:</strong> there are public parking lots on nearby Downtown streets.</li><li><strong>On foot:</strong> perfect if you are already strolling down Avenida Revolución.</li></ul>")),
                button(L("Abrir en Google Maps", "Open in Google Maps"), MAPS_URL, external=True),
                width=42, boxed=False, gap=12, cls="mct-reveal-left",
            ),
            con(gmap(MAP_Q, 500), width=55, boxed=False, cls="mct-reveal-right mct-zoom"),
            row=True, gap=50, align="center", anchor="como-llegar", pad_=pad(60, 24, 110, 24),
        ),
        con(
            con(
                kicker(L("Tips para tu visita", "Visitor tips")),
                heading(L("Aprovecha al máximo <em>tu recorrido</em>", "Make the most of <em>your visit</em>"), "h2"),
                icon_list([
                    ("fas fa-camera", L("Trae tu celular con batería: las fotos con las figuras son el mejor recuerdo.", "Bring a charged phone: photos with the figures are the best souvenir."), ""),
                    ("fas fa-users", L("¿Vienes con más de 15 personas? Solicita tarifa de grupo.", "Coming with more than 15 people? Ask for a group rate."), U("grupos", lang)),
                    ("fas fa-ghost", L("Deja la Mazmorra del Terror para el final… si te atreves.", "Save the Horror Dungeon for last… if you dare."), ""),
                    ("fas fa-utensils", L("Combina tu visita con la gastronomía del Centro y la Avenida Revolución.", "Combine your visit with Downtown food and Avenida Revolución."), ""),
                ]),
                width=46, boxed=False, gap=12, cls="mct-reveal-left",
            ),
            con(image("visita-familiar.jpg", "mct-zoom mct-mask-reveal", tilt=True), width=48, boxed=False),
            row=True, gap=60, align="center", pad_=pad(40, 24, 110, 24),
        ),
        con(
            section_head(L("Preguntas frecuentes", "FAQ"), L("Resolvemos <em>tus dudas</em>", "We answer <em>your questions</em>")),
            spacer(20), con(accordion(faq_items(lang)), boxed=False, cls="mct-reveal"),
            anchor="faq", pad_=pad(40, 24, 120, 24), gap=10,
        ),
        cta_band(lang, "hero-heroes-de-mexico.jpg"),
    ]
    return dict(
        group="visita",
        title=L("Visítanos: horarios, tarifas y cómo llegar", "Visit: Hours, Tickets & Directions"),
        rm_title=L("Horarios y Precios del Museo de Cera de Tijuana | Cómo llegar", "Tijuana Wax Museum Hours & Ticket Prices | Directions"),
        rm_desc=L("Horario del Museo de Cera de Tijuana, precios de entrada, ubicación en la Zona Centro y cómo llegar desde San Diego. Planea tu visita y resuelve tus dudas.",
                  "Tijuana Wax Museum hours, ticket prices, Downtown location and how to get there from San Diego. Plan your visit and get answers to common questions."),
        kw=L("horario museo de cera tijuana,precio museo de cera tijuana,cómo llegar museo de cera tijuana",
             "tijuana wax museum hours,tijuana wax museum tickets,how to get to tijuana wax museum"),
        featured="fachada-centro-tijuana.jpg", elements=els, faq=faq_items(lang),
    )


# =====================================================================  GRUPOS
def page_grupos(lang):
    L = (lambda es, en: es if lang == "es" else en)
    fields = [
        ("name", "text", L("Nombre del responsable", "Contact name"), L("Nombre y apellido", "Full name"), True, 50),
        ("institution", "text", L("Escuela, agencia o empresa", "School, agency or company"), "", True, 50),
        ("email", "email", L("Correo electrónico", "Email"), "", True, 50),
        ("phone", "tel", L("Teléfono / WhatsApp", "Phone / WhatsApp"), "", True, 50),
        ("date", "date", L("Fecha deseada", "Preferred date"), "", True, 50),
        ("people", "number", L("Número de personas", "Number of people"), "", True, 50),
        ("message", "textarea", L("Comentarios", "Comments"), L("Edades, horario preferido, necesidades especiales…", "Ages, preferred time, special needs…"), False, 100),
    ]
    els = [
        page_hero("visita-familiar.jpg", L("Grupos y escuelas", "Groups & schools"),
                  L("La clase de historia <em>más memorable</em>", "The most <em>memorable</em> history lesson"),
                  L("Visitas para escuelas, agencias de viaje, empresas y grupos organizados. Aprender nunca fue tan emocionante.",
                    "Visits for schools, tour operators, companies and organized groups. Learning has never been this exciting.")),
        con(
            section_head(L("Beneficios", "Benefits"), L("Diseñado para <em>aprender y convivir</em>", "Designed to <em>learn and connect</em>")),
            spacer(20),
            con(
                icon_box("fas fa-book-open", L("Vinculado al programa escolar", "Linked to the curriculum"),
                         L("Época prehispánica, misiones, Independencia y Revolución: historia de México que se ve y se recuerda.", "Pre-Hispanic era, missions, Independence and Revolution: Mexican history you can see and remember.")),
                icon_box("fas fa-tags", L("Tarifas preferenciales", "Special rates"),
                         L("Precios especiales para grupos escolares y organizados con reserva previa.", "Special prices for school and organized groups with advance booking.")),
                icon_box("fas fa-route", L("Agencias y tours", "Agencies & tours"),
                         L("Una parada ideal en recorridos turísticos por el Centro de Tijuana.", "An ideal stop on Downtown Tijuana sightseeing tours.")),
                icon_box("fas fa-briefcase", L("Empresas", "Companies"),
                         L("Una actividad de integración diferente para equipos de trabajo.", "A different team-building activity for your staff.")),
                row=True, wrap=True, boxed=False, gap=24, cls="mct-stagger",
            ),
            pad_=pad(110, 24, 60, 24), gap=10,
        ),
        con(
            con(
                kicker(L("Solicita tu visita", "Request your visit")),
                heading(L("Reserva para tu <em>grupo</em>", "Book for your <em>group</em>"), "h2"),
                text(L("<p>Completa el formulario y nos pondremos en contacto contigo para confirmar fecha, horario y tarifa. También puedes llamarnos al <strong>(664) 688 2478</strong>.</p>",
                       "<p>Fill out the form and we will get back to you to confirm the date, time and rate. You can also call us at <strong>+52 (664) 688 2478</strong>.</p>")),
                image("hero-heroes-de-mexico.jpg", "mct-zoom mct-mask-reveal"),
                width=44, boxed=False, gap=12, cls="mct-reveal-left",
            ),
            con(form(lang, L("Reserva de grupo", "Group booking"), fields, L("Enviar solicitud", "Send request"),
                     L("Solicitud de visita grupal - sitio web", "Group visit request - website"),
                     L("¡Gracias! Recibimos tu solicitud y te contactaremos muy pronto.", "Thank you! We received your request and will contact you shortly.")),
                width=52, boxed=False, cls="mct-glass mct-reveal-right", pad_=pad(40, 34)),
            row=True, gap=50, pad_=pad(60, 24, 120, 24),
        ),
    ]
    return dict(
        group="grupos",
        title=L("Grupos y Escuelas", "Groups & Schools"),
        rm_title=L("Visitas Escolares y Grupos | Museo de Cera de Tijuana", "School & Group Visits | Tijuana Wax Museum"),
        rm_desc=L("Organiza visitas escolares y de grupo al Museo de Cera de Tijuana: historia de México en 3D, tarifas preferenciales y atención para agencias y empresas.",
                  "Plan school and group visits to the Tijuana Wax Museum: Mexican history in 3D, special rates and service for tour operators and companies."),
        kw=L("visitas escolares tijuana,excursiones escolares tijuana,museo de cera tijuana grupos",
             "school field trips tijuana,group tours tijuana,tijuana wax museum groups"),
        featured="visita-familiar.jpg", elements=els,
    )


# =====================================================================  BLOG
def page_blog(lang):
    L = (lambda es, en: es if lang == "es" else en)
    els = [
        page_hero("taller-escultor-cera.jpg", "Blog",
                  L("Historias, guías y <em>secretos del museo</em>", "Stories, guides and <em>museum secrets</em>"),
                  L("Qué hacer en Tijuana, historia de México, detrás de escena y todo lo que necesitas para tu visita.",
                    "Things to do in Tijuana, Mexican history, behind the scenes and everything you need for your visit."), 64),
        con(posts(lang, 9, True), pad_=pad(100, 24, 120, 24)),
    ]
    return dict(
        group="blog",
        title="Blog",
        rm_title=L("Blog del Museo de Cera de Tijuana | Guías e Historia", "Tijuana Wax Museum Blog | Guides & History"),
        rm_desc=L("Guías de qué hacer en Tijuana, historia de México, curiosidades de las figuras de cera y consejos para visitar el Museo de Cera de Tijuana.",
                  "Guides on things to do in Tijuana, Mexican history, wax figure trivia and tips for visiting the Tijuana Wax Museum."),
        kw=L("blog museo de cera tijuana,qué hacer en tijuana,turismo tijuana",
             "tijuana wax museum blog,things to do in tijuana,tijuana travel"),
        featured="taller-escultor-cera.jpg", elements=els,
    )


# =====================================================================  CONTACTO
def page_contacto(lang):
    L = (lambda es, en: es if lang == "es" else en)
    fields = [
        ("name", "text", L("Nombre", "Name"), L("Tu nombre", "Your name"), True, 50),
        ("email", "email", L("Correo electrónico", "Email"), L("tucorreo@ejemplo.com", "you@example.com"), True, 50),
        ("phone", "tel", L("Teléfono", "Phone"), "", False, 50),
        ("subject", "text", L("Asunto", "Subject"), "", True, 50),
        ("message", "textarea", L("Mensaje", "Message"), L("¿En qué podemos ayudarte?", "How can we help you?"), True, 100),
    ]
    els = [
        page_hero("fachada-centro-tijuana.jpg", L("Contacto", "Contact"),
                  L("Hablemos de <em>tu visita</em>", "Let's talk about <em>your visit</em>"),
                  L("¿Tienes preguntas sobre horarios, tarifas o visitas grupales? Escríbenos y con gusto te atendemos.",
                    "Questions about hours, tickets or group visits? Write to us and we will be happy to help."), 64),
        con(
            con(
                kicker(L("Información de contacto", "Contact information")),
                heading(L("Museo de Cera <em>de Tijuana</em>", "Tijuana <em>Wax Museum</em>"), "h2"),
                icon_list([
                    ("fas fa-map-marker-alt", ADDRESS, MAPS_URL),
                    ("fas fa-phone", PHONE, TEL),
                    ("fas fa-envelope", EMAIL, "mailto:" + EMAIL),
                    ("fas fa-clock", L("Verano: L–V 10–18 h, S–D 10–19 h · Invierno: L–V 10–17 h, S–D 10–18 h", "Summer: Mon–Fri 10am–6pm, Sat–Sun 10am–7pm · Winter: Mon–Fri 10am–5pm, Sat–Sun 10am–6pm"), ""),
                ]),
                width=40, boxed=False, gap=14, cls="mct-reveal-left",
            ),
            con(form(lang, L("Contacto", "Contact"), fields, L("Enviar mensaje", "Send message"),
                     L("Nuevo mensaje desde el sitio web", "New message from the website"),
                     L("¡Gracias por escribirnos! Te responderemos a la brevedad.", "Thanks for reaching out! We will reply shortly.")),
                width=56, boxed=False, cls="mct-glass mct-reveal-right", pad_=pad(40, 34)),
            row=True, gap=50, pad_=pad(110, 24),
        ),
        con(gmap(MAP_Q, 480), boxed=False, pad_=pad(0), cls="mct-reveal"),
    ]
    return dict(
        group="contacto",
        title=L("Contacto", "Contact"),
        rm_title=L("Contacto | Museo de Cera de Tijuana · (664) 688 2478", "Contact | Tijuana Wax Museum · +52 664 688 2478"),
        rm_desc=L("Contacta al Museo de Cera de Tijuana: Calle 1ª #8281, Zona Centro. Teléfono (664) 688 2478, correo info@museodeceratijuana.com. ¡Te esperamos!",
                  "Contact the Tijuana Wax Museum: Calle 1ª #8281, Downtown Tijuana. Phone +52 664 688 2478, email info@museodeceratijuana.com. We look forward to seeing you!"),
        kw=L("contacto museo de cera tijuana,teléfono museo de cera tijuana,dirección museo de cera tijuana",
             "tijuana wax museum contact,tijuana wax museum phone,tijuana wax museum address"),
        featured="fachada-centro-tijuana.jpg", elements=els,
    )


# =====================================================================  PRIVACIDAD
def page_privacidad(lang):
    L = (lambda es, en: es if lang == "es" else en)
    body = L(
        "<p><strong>Museo de Cera de Tijuana</strong>, con domicilio en Calle 1ª (Artículo 123) #8281, Zona Centro, Tijuana, B.C., C.P. 22000, es responsable del uso y protección de sus datos personales, conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares.</p>"
        "<h2>Datos que recabamos</h2><p>Nombre, correo electrónico, teléfono, institución y la información que usted nos proporcione voluntariamente a través de los formularios de este sitio.</p>"
        "<h2>Finalidades</h2><p>Atender solicitudes de información, gestionar reservas de grupos y visitas, y enviar información sobre el museo cuando usted lo autorice.</p>"
        "<h2>Derechos ARCO</h2><p>Usted puede acceder, rectificar, cancelar u oponerse al uso de sus datos personales enviando una solicitud a <a href='mailto:info@museodeceratijuana.com'>info@museodeceratijuana.com</a>.</p>"
        "<h2>Cookies</h2><p>Este sitio puede utilizar cookies y tecnologías similares para mejorar la experiencia de navegación y obtener estadísticas de uso. Puede deshabilitarlas desde la configuración de su navegador.</p>"
        "<h2>Cambios al aviso</h2><p>Cualquier modificación a este aviso de privacidad será publicada en esta página.</p>",
        "<p><strong>Museo de Cera de Tijuana</strong>, located at Calle 1ª (Artículo 123) #8281, Zona Centro, Tijuana, B.C. 22000, Mexico, is responsible for the use and protection of your personal data in accordance with Mexico's Federal Law on the Protection of Personal Data Held by Private Parties.</p>"
        "<h2>Data we collect</h2><p>Name, email, phone number, institution and any information you voluntarily provide through the forms on this website.</p>"
        "<h2>Purposes</h2><p>To answer information requests, manage group bookings and visits, and send information about the museum when you authorize it.</p>"
        "<h2>Your rights</h2><p>You may access, rectify, cancel or object to the use of your personal data by sending a request to <a href='mailto:info@museodeceratijuana.com'>info@museodeceratijuana.com</a>.</p>"
        "<h2>Cookies</h2><p>This website may use cookies and similar technologies to improve your browsing experience and obtain usage statistics. You can disable them in your browser settings.</p>"
        "<h2>Changes</h2><p>Any changes to this privacy policy will be published on this page.</p>",
    )
    els = [
        con(kicker(L("Legal", "Legal")), heading(L("Aviso de privacidad", "Privacy policy"), "h1"),
            pad_=pad(180, 24, 30, 24), gap=6),
        con(text(body), pad_=pad(20, 24, 120, 24), extra={"boxed_width": {"unit": "px", "size": 860}}),
    ]
    return dict(
        group="privacidad",
        title=L("Aviso de privacidad", "Privacy policy"),
        rm_title=L("Aviso de Privacidad | Museo de Cera de Tijuana", "Privacy Policy | Tijuana Wax Museum"),
        rm_desc=L("Aviso de privacidad del Museo de Cera de Tijuana: datos que recabamos, finalidades y cómo ejercer tus derechos ARCO.",
                  "Tijuana Wax Museum privacy policy: data we collect, purposes and how to exercise your rights."),
        kw="", featured="", elements=els, noindex=False,
    )


PAGES = [page_home, page_historia, page_salas, page_galeria, page_visita, page_grupos, page_blog, page_contacto, page_privacidad]
