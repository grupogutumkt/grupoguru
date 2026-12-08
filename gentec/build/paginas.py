# -*- coding: utf-8 -*-
"""Páginas del sitio GENTEC México en Español (predeterminado) e Inglés, construidas para Elementor Pro."""
from elementor import (con, heading, kicker, text, button, image, html, shortcode, counter,
                       icon_box as _icon_box, icon_list, slider, gmap, accordion, posts, form, spacer, pad)

SLUGS = {
    "home": ("inicio", "home"),
    "nosotros": ("nosotros", "about-us"),
    "catalogo": ("catalogo", "catalog"),
    "servicios": ("servicios", "services"),
    "blog": ("blog", "blog-en"),
    "contacto": ("contacto", "contact"),
    "privacidad": ("aviso-de-privacidad", "privacy-policy"),
}
LINE_SLUGS = {
    "medicinal": ("gases-medicinales", "medical-gases"),
    "industrial": ("gases-industriales", "industrial-gases"),
    "especiales": ("gases-especiales", "specialty-gases"),
    "criogenia": ("criogenia", "cryogenics"),
}

ADDRESS = "Calle Vista del Rey 2371, Otay Vista, 22450 Tijuana, B.C., México"
MAP_Q = "Calle Vista del Rey 2371, Otay Vista, 22450 Tijuana, Baja California"
PHONE = "664 599 5242"
PHONE2 = "664 815 5423"
TEL = "tel:+526645995242"
TEL2 = "tel:+526648155423"
EMAIL = "contacto@specialgasaccesories.com"
EMAIL_SALES = "abraham@gentec.mx"
WA = "https://wa.me/5216645995242"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Calle+Vista+del+Rey+2371+Otay+Vista+Tijuana"


def icon_box(icon, title, desc, width=31.5):
    """Icon box dentro de un contenedor de ancho fijo (3 por fila en escritorio)."""
    return con(_icon_box(icon, title, desc, cls="gtc-feature"), width=width, boxed=False, cls="gtc-glass gtc-feature-wrap")


def U(group, lang, anchor=""):
    pre = "/" if lang == "es" else "/en/"
    if group == "home":
        return pre + anchor
    if group in LINE_SLUGS:
        return pre + "catalogo/" + LINE_SLUGS[group][0 if lang == "es" else 1] + "/" + anchor
    return pre + SLUGS[group][0 if lang == "es" else 1] + "/" + anchor


def section_head(k, title, lead=None, center=True):
    items = [kicker(k, "center" if center else None), heading(title, "h2", "gtc-title", "center" if center else None)]
    if lead:
        items.append(text("<p>%s</p>" % lead, "gtc-lead" + (" gtc-center" if center else "")))
    return con(*items, cls="gtc-reveal" + (" gtc-center" if center else ""), boxed=False, gap=6,
               align="center" if center else None)


def page_hero(bg, k, title, lead, min_h=70):
    return con(
        kicker(k),
        heading(title, "h1", "gtc-title"),
        text("<p>%s</p>" % lead, "gtc-lead"),
        cls="gtc-page-hero gtc-reveal-3d", bg=bg, min_h=min_h, justify="flex-end",
        pad_=pad(170, 24, 90, 24), parallax=True, gap=8,
    )


def molecules():
    return html("<canvas class='gtc-molecules' aria-hidden='true'></canvas>")


def cta_band(lang):
    L = (lambda es, en: es if lang == "es" else en)
    return con(
        con(
            con(kicker(L("Cotización en menos de 24 h", "Quote in under 24 hours")),
                heading(L("¿Listo para equipar tu <em>hospital, planta o laboratorio</em>?",
                          "Ready to equip your <em>hospital, plant or laboratory</em>?"), "h2", "gtc-title"),
                width=62, boxed=False, gap=6),
            con(button(L("Solicitar cotización", "Request a quote"), U("contacto", lang, "#cotizar"), "gtc-btn--red"),
                button("WhatsApp " + PHONE, WA, "gtc-btn--ghost", external=True),
                row=True, boxed=False, gap=12, wrap=True, justify="flex-end",
                extra={"flex_direction_mobile": "row"}),
            row=True, boxed=False, cls="gtc-cta-band gtc-reveal-3d", align="center", justify="space-between", gap=30,
        ),
        pad_=pad(40, 24, 110, 24),
    )


def stats(lang):
    L = (lambda es, en: es if lang == "es" else en)
    return con(
        con(counter(240, "+", L("Productos en catálogo", "Catalog products")), cls="gtc-stat", boxed=False),
        con(counter(4, "", L("Líneas especializadas", "Specialized lines")), cls="gtc-stat", boxed=False),
        con(counter(32, "", L("Estados con envío", "States we ship to")), cls="gtc-stat", boxed=False),
        con(counter(5, L(" años", " yrs"), L("Garantía en flujómetros", "Flowmeter warranty")), cls="gtc-stat", boxed=False),
        cls="gtc-stats", row=True, boxed=False, gap=20, wrap=True, extra={"flex_direction_mobile": "row"},
    )


def faq_home(lang):
    if lang == "es":
        return [
            ("¿Qué productos vende GENTEC México?",
             "Distribuimos equipos para gases medicinales, industriales, especiales y criogénicos de la marca GENTEC®: flujómetros, reguladores, manifolds, tomas murales, cajas de seccionamiento, alarmas, válvulas criogénicas, equipos de oxicorte, conexiones CGA y más de 240 productos."),
            ("¿Hacen envíos a toda la República Mexicana?",
             "Sí. Enviamos desde Tijuana, Baja California, a los 32 estados de México por paquetería asegurada. Para proyectos hospitalarios e industriales coordinamos entregas programadas."),
            ("¿Los equipos para gases medicinales cumplen la normatividad?",
             "Los equipos GENTEC® se fabrican en plantas certificadas ISO 9001 e ISO 13485 y están diseñados conforme a NFPA 99 y CGA. Te ayudamos a integrar tu instalación bajo la NOM-016-SSA3 para establecimientos de atención médica."),
            ("¿Cómo solicito una cotización?",
             "Escríbenos por WhatsApp al 664 599 5242, llena el formulario de contacto o envía tu lista de materiales a contacto@specialgasaccesories.com. Respondemos en menos de 24 horas hábiles."),
            ("¿Instalan redes de gases medicinales y manifolds?",
             "Sí. Además del suministro de equipos, ofrecemos instalación de tubería de cobre para gases medicinales, centrales de manifold, compresores y bombas de vacío, pruebas de hermeticidad y mantenimiento preventivo."),
            ("¿Qué garantía tienen los productos?",
             "Todos los productos cuentan con garantía de fábrica; los flujómetros GENTEC® tienen 5 años de garantía. Como distribuidor autorizado te damos soporte directo en México."),
        ]
    return [
        ("What products does GENTEC México sell?",
         "We distribute GENTEC® medical, industrial, specialty and cryogenic gas equipment: flowmeters, regulators, manifolds, wall outlets, zone valve boxes, alarms, cryogenic valves, oxy-fuel outfits, CGA fittings and more than 240 products."),
        ("Do you ship nationwide in Mexico?",
         "Yes. We ship from Tijuana, Baja California, to all 32 Mexican states with insured courier service. For hospital and industrial projects we coordinate scheduled deliveries."),
        ("Does your medical gas equipment meet regulations?",
         "GENTEC® equipment is manufactured in ISO 9001 and ISO 13485 certified plants and designed according to NFPA 99 and CGA standards. We help you integrate your installation under Mexico's NOM-016-SSA3."),
        ("How do I request a quote?",
         "Message us on WhatsApp at +52 664 599 5242, fill out the contact form or email your bill of materials to contacto@specialgasaccesories.com. We reply within 24 business hours."),
        ("Do you install medical gas pipelines and manifolds?",
         "Yes. Besides equipment supply, we install medical gas copper piping, manifold plants, compressors and vacuum pumps, perform leak testing and preventive maintenance."),
        ("What warranty do the products have?",
         "All products carry a factory warranty; GENTEC® flowmeters have a 5-year warranty. As an authorized distributor we provide direct support in Mexico."),
    ]


# =====================================================================  INICIO
def page_home(lang):
    L = (lambda es, en: es if lang == "es" else en)
    slides = [
        dict(img="hero-gases-medicinales-hospital.jpg", thumb=L("Medicinal", "Medical"),
             kicker=L("Línea 01 · Gases Medicinales", "Line 01 · Medical Gases"),
             title=L("Equipos para <em>gases medicinales</em> que salvan vidas", "Medical gas <em>equipment</em> that saves lives"),
             text=L("Flujómetros, tomas murales, cajas de seccionamiento, alarmas y manifolds GENTEC® para hospitales y clínicas de todo México.",
                    "GENTEC® flowmeters, wall outlets, zone valve boxes, alarms and manifolds for hospitals and clinics across Mexico."),
             btn=L("Ver gases medicinales", "View medical gases"), url=U("medicinal", lang),
             btn2=L("Cotizar ahora", "Get a quote"), url2=U("contacto", lang, "#cotizar")),
        dict(img="hero-oxicorte-industrial.jpg", thumb=L("Industrial", "Industrial"),
             kicker=L("Línea 02 · Gases Industriales", "Line 02 · Industrial Gases"),
             title=L("Precisión y potencia para <em>oxicorte y soldadura</em>", "Precision and power for <em>cutting and welding</em>"),
             text=L("Reguladores industriales, antorchas, boquillas, arrestaflamas y equipos de oxicorte listos para el trabajo pesado.",
                    "Industrial regulators, torches, tips, flashback arrestors and oxy-fuel outfits built for heavy-duty work."),
             btn=L("Ver gases industriales", "View industrial gases"), url=U("industrial", lang),
             btn2=L("Hablar con un asesor", "Talk to an expert"), url2=WA),
        dict(img="hero-gases-especiales-alta-pureza.jpg", thumb=L("Alta pureza", "High purity"),
             kicker=L("Línea 03 · Gases Especiales", "Line 03 · Specialty Gases"),
             title=L("Alta pureza para <em>laboratorios y semiconductores</em>", "High purity for <em>labs and semiconductors</em>"),
             text=L("Reguladores de ultra alta pureza en acero inoxidable 316L, paneles de gas y manifolds para procesos críticos.",
                    "Ultra-high purity 316L stainless steel regulators, gas panels and manifolds for critical processes."),
             btn=L("Ver gases especiales", "View specialty gases"), url=U("especiales", lang),
             btn2=L("Ver catálogo completo", "Full catalog"), url2=U("catalogo", lang)),
        dict(img="hero-criogenia.jpg", thumb=L("Criogenia", "Cryogenics"),
             kicker=L("Línea 04 · Criogenia", "Line 04 · Cryogenics"),
             title=L("Control total a <em>-196 °C</em>", "Total control at <em>-196 °C</em>"),
             text=L("Válvulas criogénicas, reguladores para termos Dewar, manómetros y accesorios GNL para LN₂, LO₂, LAr y CO₂.",
                    "Cryogenic valves, Dewar regulators, gauges and LNG accessories for LN₂, LO₂, LAr and CO₂."),
             btn=L("Ver criogenia", "View cryogenics"), url=U("criogenia", lang),
             btn2=L("Cotizar ahora", "Get a quote"), url2=U("contacto", lang, "#cotizar")),
        dict(img="hero-manifold-oxigeno.jpg", thumb=L("Manifolds", "Manifolds"),
             kicker=L("Suministro continuo · Centrales de gases", "Continuous supply · Gas plants"),
             title=L("Manifolds automáticos <em>sin interrupciones</em>", "Automatic manifolds <em>with zero downtime</em>"),
             text=L("Diseñamos, suministramos e instalamos centrales de oxígeno, aire medicinal y gases industriales con cambio automático de banco.",
                    "We design, supply and install oxygen, medical air and industrial gas plants with automatic bank changeover."),
             btn=L("Nuestros servicios", "Our services"), url=U("servicios", lang),
             btn2=L("Ver manifolds", "View manifolds"), url2=U("medicinal", lang)),
    ]
    els = [
        con(slider(slides, L("Desliza", "Scroll")), boxed=False, pad_=pad(0)),
        # Intro
        con(
            con(
                kicker(L("GENTEC México · Distribuidor autorizado", "GENTEC México · Authorized distributor")),
                heading(L("Tecnología GENTEC® para <em>gases medicinales, industriales y criogénicos</em>",
                          "GENTEC® technology for <em>medical, industrial and cryogenic gases</em>"), "h2", "gtc-title"),
                text(L(
                    "<p>Somos <strong>GENTEC México</strong>, distribuidor autorizado de <strong>Genstar Technologies</strong> con sede en Tijuana, Baja California. Suministramos <strong>equipos para gases medicinales</strong>, reguladores industriales, manifolds, equipos de alta pureza y criogenia con precios directos, existencia local y asesoría técnica especializada.</p><p>Desde una toma mural para una clínica hasta la central de gases completa de un hospital o una planta industrial: te ayudamos a elegir, instalar y mantener la solución correcta.</p>",
                    "<p>We are <strong>GENTEC México</strong>, an authorized <strong>Genstar Technologies</strong> distributor based in Tijuana, Baja California. We supply <strong>medical gas equipment</strong>, industrial regulators, manifolds, high-purity and cryogenic equipment with direct pricing, local stock and expert technical advice.</p><p>From a single wall outlet for a clinic to a hospital's complete gas plant or an industrial facility: we help you choose, install and maintain the right solution.</p>"), "gtc-lead"),
                con(button(L("Conoce GENTEC", "About GENTEC"), U("nosotros", lang)),
                    button(L("Explorar catálogo", "Explore catalog"), U("catalogo", lang), "gtc-btn--line"),
                    row=True, boxed=False, gap=12, wrap=True, extra={"flex_direction_mobile": "row"}),
                stats(lang),
                width=54, boxed=False, gap=16, cls="gtc-reveal-left",
            ),
            con(image("seccion-instalacion-red-gases.jpg", "gtc-img-frame gtc-mask-reveal", "full", tilt=True),
                width=42, boxed=False, cls="gtc-reveal-right"),
            row=True, gap=60, align="center", pad_=pad(120, 24), cls="gtc-section",
        ),
        # Líneas
        con(
            molecules(),
            section_head(L("Catálogo GENTEC®", "GENTEC® Catalog"),
                         L("Cuatro líneas, <em>una sola fuente</em> confiable", "Four lines, <em>one trusted</em> source"),
                         L("Más de 240 productos organizados por aplicación. Elige tu línea y encuentra el equipo exacto para tu instalación.",
                           "More than 240 products organized by application. Choose your line and find the exact equipment for your installation.")),
            shortcode("[gtc_lineas]"),
            con(shortcode("[gtc_buscador]"), boxed=False, align="center", cls="gtc-reveal"),
            cls="gtc-dark gtc-section", pad_=pad(120, 24), gap=46,
        ),
        # Por qué GENTEC
        con(
            section_head(L("Por qué elegirnos", "Why choose us"),
                         L("Seguridad certificada en <em>cada conexión</em>", "Certified safety in <em>every connection</em>")),
            con(
                icon_box("fas fa-certificate", L("Distribuidor autorizado", "Authorized distributor"),
                         L("Representamos a Genstar Technologies en México: productos originales GENTEC® con garantía de fábrica y trazabilidad completa.",
                           "We represent Genstar Technologies in Mexico: genuine GENTEC® products with factory warranty and full traceability.")),
                icon_box("fas fa-hospital", L("Calidad hospitalaria", "Hospital grade"),
                         L("Equipos fabricados en plantas ISO 13485 e ISO 9001, diseñados bajo NFPA 99 y CGA para instalaciones críticas.",
                           "Equipment built in ISO 13485 and ISO 9001 plants, designed to NFPA 99 and CGA standards for critical facilities.")),
                icon_box("fas fa-truck-fast", L("Envío a todo México", "Nationwide shipping"),
                         L("Existencia en Tijuana y envíos asegurados a los 32 estados. Entregas programadas para proyectos.",
                           "Stock in Tijuana and insured shipping to all 32 states. Scheduled deliveries for projects.")),
                icon_box("fas fa-user-gear", L("Asesoría de ingeniería", "Engineering support"),
                         L("Te ayudamos a seleccionar presiones, conexiones CGA/DISS y configuraciones de manifold para tu aplicación.",
                           "We help you select pressures, CGA/DISS connections and manifold configurations for your application.")),
                icon_box("fas fa-screwdriver-wrench", L("Instalación y mantenimiento", "Installation & maintenance"),
                         L("Instalamos redes de gases medicinales, centrales de manifold, compresores y bombas de vacío.",
                           "We install medical gas pipelines, manifold plants, compressors and vacuum pumps.")),
                icon_box("fas fa-tags", L("Precio directo", "Direct pricing"),
                         L("Precios competitivos de distribuidor y cotizaciones por volumen para hospitales, gaseras e integradores.",
                           "Competitive distributor pricing and volume quotes for hospitals, gas distributors and integrators.")),
                row=True, wrap=True, boxed=False, gap=24, cls="gtc-stagger",
                extra={"flex_direction_mobile": "column"},
            ),
            pad_=pad(120, 24), gap=46, cls="gtc-section gtc-ice gtc-grid-bg",
        ),
        # Destacados
        con(
            section_head(L("Productos destacados", "Featured products"),
                         L("Los equipos <em>más solicitados</em>", "Our <em>most requested</em> equipment")),
            shortcode("[gtc_productos destacados='1' limit='8']"),
            con(button(L("Ver todo el catálogo", "View full catalog"), U("catalogo", lang)), boxed=False, align="center"),
            pad_=pad(120, 24), gap=40,
        ),
        con(shortcode("[gtc_marquee]"), boxed=False, pad_=pad(0)),
        # Servicios split
        con(
            con(image("seccion-compresores-medicinales.jpg", "gtc-img-frame gtc-zoom", "full", tilt=True),
                width=46, boxed=False, cls="gtc-reveal-left"),
            con(
                kicker(L("Servicios integrales", "Turnkey services")),
                heading(L("Instalación de <em>redes de gases medicinales</em> llave en mano",
                          "Turnkey <em>medical gas pipeline</em> installation"), "h2", "gtc-title"),
                text(L("<p>Diseñamos y ejecutamos instalaciones completas: tubería de cobre tipo K/L limpia para oxígeno, cajas de seccionamiento, tomas, alarmas, centrales de manifold, compresores de aire medicinal y bombas de vacío.</p>",
                       "<p>We design and build complete installations: oxygen-clean type K/L copper piping, zone valve boxes, outlets, alarms, manifold plants, medical air compressors and vacuum pumps.</p>"), "gtc-lead"),
                icon_list([
                    ("fas fa-check", L("Ingeniería y cálculo de demanda", "Engineering and demand calculation"), ""),
                    ("fas fa-check", L("Pruebas de hermeticidad, pureza y conexiones cruzadas", "Leak, purity and cross-connection testing"), ""),
                    ("fas fa-check", L("Pólizas de mantenimiento preventivo", "Preventive maintenance contracts"), ""),
                    ("fas fa-check", L("Capacitación al personal de biomédica", "Training for biomedical staff"), ""),
                ]),
                button(L("Ver servicios", "View services"), U("servicios", lang)),
                width=50, boxed=False, gap=14, cls="gtc-reveal-right",
            ),
            row=True, gap=60, align="center", pad_=pad(120, 24), cls="gtc-section",
        ),
        # Proceso
        con(
            molecules(),
            section_head(L("Cómo trabajamos", "How we work"),
                         L("De la cotización a la <em>puesta en marcha</em>", "From quote to <em>commissioning</em>")),
            con(
                con(heading(L("Diagnóstico", "Assessment"), "h3"), text(L("<p>Nos cuentas tu aplicación, gases, presiones y volumen de consumo.</p>", "<p>Tell us your application, gases, pressures and consumption.</p>")), cls="gtc-step gtc-glass", width=23.5, boxed=False),
                con(heading(L("Propuesta", "Proposal"), "h3"), text(L("<p>Seleccionamos equipos y te enviamos una cotización clara en menos de 24 h.</p>", "<p>We select the equipment and send a clear quote within 24 hours.</p>")), cls="gtc-step gtc-glass", width=23.5, boxed=False),
                con(heading(L("Entrega", "Delivery"), "h3"), text(L("<p>Despachamos desde Tijuana a todo México con empaque protegido.</p>", "<p>We ship from Tijuana anywhere in Mexico with protective packaging.</p>")), cls="gtc-step gtc-glass", width=23.5, boxed=False),
                con(heading(L("Soporte", "Support"), "h3"), text(L("<p>Instalación, arranque, garantía y mantenimiento con técnicos especializados.</p>", "<p>Installation, start-up, warranty and maintenance by specialized technicians.</p>")), cls="gtc-step gtc-glass", width=23.5, boxed=False),
                row=True, wrap=True, boxed=False, gap=20, cls="gtc-steps gtc-stagger",
            ),
            cls="gtc-dark gtc-section", pad_=pad(120, 24), gap=46,
        ),
        # FAQ
        con(
            con(section_head(L("Preguntas frecuentes", "FAQ"),
                             L("Resolvemos tus <em>dudas</em>", "We answer your <em>questions</em>"), center=False),
                text(L("<p>¿No encuentras tu respuesta? Escríbenos por WhatsApp y un asesor te atiende de inmediato.</p>",
                       "<p>Can't find your answer? Message us on WhatsApp and an advisor will help you right away.</p>"), "gtc-lead"),
                button("WhatsApp", WA, "gtc-btn--red", external=True),
                width=36, boxed=False, gap=14),
            con(accordion(faq_home(lang)), width=60, boxed=False, cls="gtc-reveal"),
            row=True, gap=50, pad_=pad(120, 24), cls="gtc-section gtc-ice",
        ),
        # Blog
        con(
            section_head(L("Blog técnico", "Technical blog"),
                         L("Guías y noticias sobre <em>gases</em>", "Guides and news about <em>gases</em>")),
            posts(lang, 3),
            pad_=pad(120, 24, 40, 24), gap=40,
        ),
    ]
    return dict(
        group="home",
        title=L("Inicio", "Home"),
        rm_title=L("Equipos para Gases Medicinales e Industriales | GENTEC",
                   "Medical & Industrial Gas Equipment | GENTEC México"),
        rm_desc=L("Distribuidor autorizado GENTEC® en México: flujómetros, reguladores, manifolds, tomas medicinales, alta pureza y criogenia. Envío a todo México. ¡Cotiza hoy!",
                  "Authorized GENTEC® distributor in Mexico: flowmeters, regulators, manifolds, gas outlets, high purity and cryogenics. Nationwide shipping. Get a quote today!"),
        kw=L("equipos para gases medicinales,gentec méxico,reguladores industriales,manifold oxígeno,válvulas criogénicas",
             "medical gas equipment,gentec mexico,industrial regulators,oxygen manifold,cryogenic valves"),
        featured="hero-gases-medicinales-hospital.jpg", elements=els, faq=faq_home(lang),
    )


# =====================================================================  NOSOTROS
def page_nosotros(lang):
    L = (lambda es, en: es if lang == "es" else en)
    els = [
        page_hero("seccion-almacen-distribucion.jpg", L("Nosotros", "About us"),
                  L("Expertos en <em>tecnología para gases</em>", "Experts in <em>gas technology</em>"),
                  L("GENTEC México es el puente entre la ingeniería de Genstar Technologies y los hospitales, industrias y laboratorios de México.",
                    "GENTEC México bridges Genstar Technologies engineering with hospitals, industries and laboratories across Mexico.")),
        con(
            con(
                kicker(L("Quiénes somos", "Who we are")),
                heading(L("Special Gas Accessories: <em>GENTEC® en México</em>", "Special Gas Accessories: <em>GENTEC® in Mexico</em>"), "h2", "gtc-title"),
                text(L(
                    "<p><strong>Special Gas Accessories</strong> opera la marca comercial <strong>GENTEC México</strong> desde Tijuana, Baja California. Como <strong>distribuidor autorizado de Genstar Technologies Co., Inc.</strong>, fabricante californiano con más de 30 años de experiencia, ponemos al alcance de México una de las líneas más completas de equipos para el control de gases.</p><p>Atendemos hospitales públicos y privados, clínicas, gaseras, talleres de soldadura, plantas manufactureras, laboratorios de análisis y la industria de semiconductores y aeroespacial de la frontera.</p>",
                    "<p><strong>Special Gas Accessories</strong> operates the <strong>GENTEC México</strong> brand from Tijuana, Baja California. As an <strong>authorized distributor of Genstar Technologies Co., Inc.</strong>, a California manufacturer with more than 30 years of experience, we bring one of the most complete gas control equipment lines to Mexico.</p><p>We serve public and private hospitals, clinics, gas distributors, welding shops, manufacturing plants, analytical laboratories and the border's semiconductor and aerospace industry.</p>")),
                stats(lang),
                width=54, boxed=False, gap=16, cls="gtc-reveal-left",
            ),
            con(image("certificado-distribuidor-autorizado-genstar.jpg", "gtc-img-frame gtc-float", "full", tilt=True),
                width=40, boxed=False, cls="gtc-reveal-right"),
            row=True, gap=60, align="center", pad_=pad(120, 24),
        ),
        con(
            molecules(),
            section_head(L("Misión, visión y valores", "Mission, vision & values"),
                         L("Lo que nos <em>mueve</em>", "What <em>drives</em> us")),
            con(
                icon_box("fas fa-bullseye", L("Misión", "Mission"),
                         L("Suministrar equipos para gases seguros, certificados y de alto desempeño, con asesoría técnica honesta y servicio ágil.",
                           "Supply safe, certified, high-performance gas equipment with honest technical advice and agile service.")),
                icon_box("fas fa-eye", L("Visión", "Vision"),
                         L("Ser el referente nacional en soluciones para gases medicinales, industriales y especiales.",
                           "Be the national benchmark for medical, industrial and specialty gas solutions.")),
                icon_box("fas fa-shield-heart", L("Valores", "Values"),
                         L("Seguridad, calidad, responsabilidad y compromiso con la vida de los pacientes y la productividad de nuestros clientes.",
                           "Safety, quality, responsibility and commitment to patients' lives and our clients' productivity.")),
                row=True, wrap=True, boxed=False, gap=24, cls="gtc-stagger",
            ),
            cls="gtc-dark gtc-section", pad_=pad(120, 24), gap=46,
        ),
        con(
            con(
                kicker(L("Certificaciones y normas", "Certifications & standards")),
                heading(L("Calidad que puedes <em>comprobar</em>", "Quality you can <em>verify</em>"), "h2", "gtc-title"),
                text(L("<p>Los productos GENTEC® se fabrican bajo sistemas de gestión de calidad certificados y se prueban al 100 % antes de salir de planta: pruebas de fuga con helio, limpieza para servicio de oxígeno y calibración individual.</p>",
                       "<p>GENTEC® products are manufactured under certified quality management systems and 100% tested before leaving the plant: helium leak testing, oxygen-service cleaning and individual calibration.</p>"), "gtc-lead"),
                html("<div class='gtc-certs-row'><span>ISO 9001</span><span>ISO 13485</span><span>NFPA 99</span><span>CGA</span><span>CE</span><span>NOM-016-SSA3</span></div>"),
                width=52, boxed=False, gap=14, cls="gtc-reveal-left",
            ),
            con(image("equipos-gases-medicinales-hospital-2.jpg", "gtc-img-frame gtc-zoom", "full"),
                width=42, boxed=False, cls="gtc-reveal-right"),
            row=True, gap=60, align="center", pad_=pad(120, 24), cls="gtc-ice",
        ),
    ]
    return dict(
        group="nosotros",
        title=L("Nosotros", "About us"),
        rm_title=L("Nosotros | GENTEC México · Distribuidor autorizado Genstar", "About us | GENTEC México · Authorized Genstar Distributor"),
        rm_desc=L("Conoce GENTEC México (Special Gas Accessories): distribuidor autorizado de Genstar Technologies en Tijuana. Equipos certificados para gases y asesoría técnica.",
                  "Meet GENTEC México (Special Gas Accessories): authorized Genstar Technologies distributor in Tijuana. Certified gas equipment and technical advice."),
        kw=L("distribuidor genstar méxico,gentec tijuana,special gas accessories", "genstar distributor mexico,gentec tijuana,special gas accessories"),
        featured="seccion-almacen-distribucion.jpg", elements=els,
    )


# =====================================================================  CATÁLOGO
def page_catalogo(lang):
    L = (lambda es, en: es if lang == "es" else en)
    els = [
        page_hero("hero-manifold-oxigeno.jpg", L("Catálogo de productos", "Product catalog"),
                  L("Catálogo <em>GENTEC®</em> completo", "Complete <em>GENTEC®</em> catalog"),
                  L("Más de 240 equipos para gases medicinales, industriales, especiales y criogénicos. Busca por nombre, modelo o serie.",
                    "More than 240 medical, industrial, specialty and cryogenic gas products. Search by name, model or series."), 62),
        con(shortcode("[gtc_buscador]"), boxed=True, align="center", pad_=pad(50, 24, 0, 24), cls="gtc-reveal"),
        con(
            section_head(L("Líneas de producto", "Product lines"),
                         L("Elige tu <em>aplicación</em>", "Choose your <em>application</em>")),
            shortcode("[gtc_lineas]"),
            pad_=pad(80, 24), gap=40,
        ),
    ]
    for g, (es_t, en_t) in [("medicinal", ("Gases medicinales", "Medical gases")), ("industrial", ("Gases industriales", "Industrial gases")),
                            ("especiales", ("Gases especiales y alta pureza", "Specialty & high-purity gases")), ("criogenia", ("Criogenia", "Cryogenics"))]:
        els.append(con(
            con(con(kicker(L("Línea", "Line")), heading(L(es_t, en_t), "h2", "gtc-title"), boxed=False, gap=4),
                button(L("Ver línea completa", "View full line"), U(g, lang), "gtc-btn--line"),
                row=True, boxed=False, justify="space-between", align="flex-end", extra={"flex_direction_mobile": "column"}),
            shortcode("[gtc_categorias linea='%s']" % g),
            pad_=pad(60, 24), gap=30, cls="gtc-reveal" + (" gtc-ice" if g in ("industrial", "criogenia") else ""),
        ))
    return dict(
        group="catalogo",
        title=L("Catálogo", "Catalog"),
        rm_title=L("Catálogo GENTEC® | Equipos para Gases · GENTEC México", "GENTEC® Catalog | Gas Equipment · GENTEC México"),
        rm_desc=L("Catálogo completo GENTEC®: flujómetros, tomas, reguladores, manifolds, válvulas criogénicas, alta pureza, oxicorte y conexiones CGA. Envío a todo México.",
                  "Complete GENTEC® catalog: flowmeters, outlets, regulators, manifolds, cryogenic valves, high purity, oxy-fuel and CGA fittings. Quotes with nationwide shipping."),
        kw=L("catálogo gentec,equipos para gases,reguladores de gas,flujómetros", "gentec catalog,gas equipment,gas regulators,flowmeters"),
        featured="hero-manifold-oxigeno.jpg", elements=els,
    )


# =====================================================================  SERVICIOS
def page_servicios(lang):
    L = (lambda es, en: es if lang == "es" else en)
    svc = [
        ("instalacion", "seccion-instalacion-red-gases.jpg",
         L("Instalación de redes de gases medicinales", "Medical gas pipeline installation"),
         L("Diseño, cálculo y montaje de tubería de cobre limpia para oxígeno, aire medicinal, vacío, óxido nitroso y nitrógeno. Integración de cajas de seccionamiento, tomas murales, paneles de cabecera y alarmas, con pruebas de hermeticidad, pureza y conexiones cruzadas según NFPA 99 y NOM-016-SSA3.",
           "Design, calculation and installation of oxygen-clean copper piping for oxygen, medical air, vacuum, nitrous oxide and nitrogen. Integration of zone valve boxes, wall outlets, headwalls and alarms, with leak, purity and cross-connection testing per NFPA 99 and NOM-016-SSA3.")),
        ("manifolds", "hero-manifold-oxigeno.jpg",
         L("Centrales de manifold y suministro de gases", "Manifold plants and gas supply"),
         L("Suministro e instalación de manifolds automáticos, semiautomáticos y de alta pureza para hospitales, plantas industriales y laboratorios. Cambio de banco sin interrupción, alarmas remotas y barras de cabecera dimensionadas a tu consumo.",
           "Supply and installation of automatic, semi-automatic and high-purity manifolds for hospitals, industrial plants and laboratories. Uninterrupted bank changeover, remote alarms and header bars sized to your consumption.")),
        ("compresores", "seccion-compresores-medicinales.jpg",
         L("Compresores de aire medicinal y bombas de vacío", "Medical air compressors and vacuum pumps"),
         L("Selección, instalación y arranque de compresores de aire grado médico, secadores, filtración y bombas de vacío clínico, con monitoreo de punto de rocío y CO.",
           "Selection, installation and start-up of medical-grade air compressors, dryers, filtration and clinical vacuum pumps, with dew point and CO monitoring.")),
        ("mantenimiento", "equipos-gases-medicinales-hospital-3.jpg",
         L("Mantenimiento preventivo y correctivo", "Preventive and corrective maintenance"),
         L("Pólizas de mantenimiento para reguladores, flujómetros, tomas, manifolds y alarmas. Calibración, reemplazo de refacciones originales GENTEC® y reportes para auditorías de COFEPRIS.",
           "Maintenance contracts for regulators, flowmeters, outlets, manifolds and alarms. Calibration, genuine GENTEC® spare parts and reports for health authority audits.")),
    ]
    els = [
        page_hero("seccion-instalacion-red-gases.jpg", L("Servicios", "Services"),
                  L("Instalación y mantenimiento de <em>sistemas de gases</em>", "Gas system <em>installation & maintenance</em>"),
                  L("Proyectos llave en mano para hospitales, industrias y laboratorios: ingeniería, suministro, instalación, pruebas y soporte.",
                    "Turnkey projects for hospitals, industries and laboratories: engineering, supply, installation, testing and support.")),
    ]
    for i, (anchor, bg, title, desc) in enumerate(svc):
        left = i % 2 == 0
        img_c = con(image(bg, "gtc-img-frame gtc-zoom", "full", tilt=True), width=46, boxed=False,
                    cls="gtc-reveal-left" if left else "gtc-reveal-right")
        txt_c = con(html("<span class='gtc-card__num'>0%d</span>" % (i + 1)), heading(title, "h2", "gtc-title"),
                    text("<p>%s</p>" % desc, "gtc-lead"),
                    button(L("Solicitar visita técnica", "Request a site visit"), U("contacto", lang, "#cotizar")),
                    width=48, boxed=False, gap=14, cls="gtc-reveal-right" if left else "gtc-reveal-left")
        els.append(con(*( [img_c, txt_c] if left else [txt_c, img_c]), row=True, gap=60, align="center",
                       pad_=pad(100, 24), anchor=anchor, cls="gtc-ice" if i % 2 else ""))
    faq = [
        (L("¿Cuánto tarda la instalación de una red de gases medicinales?", "How long does a medical gas pipeline installation take?"),
         L("Depende del número de tomas y gases. Una clínica con 10–20 tomas suele completarse en 2 a 4 semanas incluyendo pruebas; un hospital se planifica por etapas.",
           "It depends on the number of outlets and gases. A clinic with 10–20 outlets typically takes 2 to 4 weeks including testing; a hospital is planned in stages.")),
        (L("¿Trabajan fuera de Baja California?", "Do you work outside Baja California?"),
         L("Sí. Suministramos a todo México y coordinamos proyectos de instalación en otros estados con nuestro equipo técnico.",
           "Yes. We supply all of Mexico and coordinate installation projects in other states with our technical team.")),
        (L("¿Entregan documentación para auditorías?", "Do you provide documentation for audits?"),
         L("Entregamos memoria técnica, planos, reportes de pruebas y certificados de los equipos instalados.",
           "We deliver technical reports, drawings, test reports and certificates for the installed equipment.")),
    ]
    els.append(con(section_head(L("Preguntas frecuentes", "FAQ"), L("Sobre nuestros <em>servicios</em>", "About our <em>services</em>")),
                   accordion(faq), pad_=pad(110, 24), gap=30, extra={"boxed_width": {"unit": "px", "size": 900}}))
    return dict(
        group="servicios",
        title=L("Servicios", "Services"),
        rm_title=L("Instalación de Gases Medicinales y Manifolds | GENTEC México", "Medical Gas Installation & Manifolds | GENTEC México"),
        rm_desc=L("Instalación de redes de gases medicinales, centrales de manifold, compresores de aire medicinal y mantenimiento preventivo. Llave en mano en todo México.",
                  "Medical gas pipeline installation, manifold plants, medical air compressors and preventive maintenance. Turnkey projects across Mexico."),
        kw=L("instalación de gases medicinales,instalación manifold oxígeno,mantenimiento gases medicinales",
             "medical gas installation,oxygen manifold installation,medical gas maintenance"),
        featured="seccion-instalacion-red-gases.jpg", elements=els, faq=faq,
    )


# =====================================================================  BLOG
def page_blog(lang):
    L = (lambda es, en: es if lang == "es" else en)
    els = [
        page_hero("hero-gases-especiales-alta-pureza.jpg", L("Blog", "Blog"),
                  L("Blog técnico de <em>gases</em>", "Technical <em>gas</em> blog"),
                  L("Guías prácticas sobre gases medicinales, reguladores, manifolds, alta pureza y criogenia escritas por especialistas.",
                    "Practical guides on medical gases, regulators, manifolds, high purity and cryogenics written by specialists."), 60),
        con(posts(lang, 9, True), pad_=pad(100, 24)),
    ]
    return dict(
        group="blog",
        title="Blog",
        rm_title=L("Blog de Gases Medicinales e Industriales | GENTEC México", "Medical & Industrial Gas Blog | GENTEC México"),
        rm_desc=L("Guías técnicas sobre flujómetros, reguladores, manifolds, normatividad de gases medicinales, alta pureza y criogenia. Aprende con los expertos de GENTEC México.",
                  "Technical guides on flowmeters, regulators, manifolds, medical gas regulations, high purity and cryogenics. Learn from GENTEC México experts."),
        kw=L("blog gases medicinales,guía reguladores de gas,normatividad gases medicinales", "medical gas blog,gas regulator guide,medical gas standards"),
        featured="hero-gases-especiales-alta-pureza.jpg", elements=els,
    )


# =====================================================================  CONTACTO
def page_contacto(lang):
    L = (lambda es, en: es if lang == "es" else en)
    fields = [
        ("name", "text", L("Nombre", "Name"), L("Tu nombre", "Your name"), True, 50),
        ("company", "text", L("Empresa / Institución", "Company / Institution"), "", False, 50),
        ("email", "email", L("Correo electrónico", "Email"), L("tucorreo@empresa.com", "you@company.com"), True, 50),
        ("phone", "tel", L("Teléfono / WhatsApp", "Phone / WhatsApp"), "", True, 50),
        ("producto", "text", L("Producto o modelo", "Product or model"), L("Ej. Flujómetro FM197B", "E.g. FM197B Flowmeter"), False, 100),
        ("message", "textarea", L("Mensaje", "Message"), L("Cantidades, gas, conexión, ciudad de entrega…", "Quantities, gas, connection, delivery city…"), True, 100),
    ]
    els = [
        page_hero("hero-gases-medicinales-hospital.jpg", L("Contacto y cotizaciones", "Contact & quotes"),
                  L("Cotiza tu equipo <em>hoy mismo</em>", "Get your equipment <em>quoted today</em>"),
                  L("Respondemos en menos de 24 horas hábiles. Envíanos tu lista de materiales o el modelo que necesitas.",
                    "We reply within 24 business hours. Send us your bill of materials or the model you need."), 60),
        con(
            con(
                kicker(L("Información de contacto", "Contact information")),
                heading(L("GENTEC <em>México</em>", "GENTEC <em>México</em>"), "h2", "gtc-title"),
                icon_list([
                    ("fas fa-location-dot", ADDRESS, MAPS_URL),
                    ("fas fa-phone", PHONE + " · " + PHONE2, TEL),
                    ("fab fa-whatsapp", "WhatsApp " + PHONE, WA),
                    ("fas fa-envelope", EMAIL, "mailto:" + EMAIL),
                    ("fas fa-envelope-open-text", L("Ventas: ", "Sales: ") + EMAIL_SALES, "mailto:" + EMAIL_SALES),
                    ("fas fa-clock", L("Lunes a viernes 8:00–18:00 h · Sábado 8:00–13:00 h", "Mon–Fri 8am–6pm · Sat 8am–1pm"), ""),
                ]),
                button(L("Escríbenos por WhatsApp", "Message us on WhatsApp"), WA, "gtc-btn--red", external=True),
                width=40, boxed=False, gap=14, cls="gtc-reveal-left",
            ),
            con(form(lang, L("Cotización", "Quote request"), fields, L("Enviar solicitud", "Send request"),
                     L("Nueva solicitud de cotización · gentec.mx", "New quote request · gentec.mx"),
                     L("¡Gracias! Recibimos tu solicitud y un asesor te contactará en menos de 24 horas hábiles.",
                       "Thank you! We received your request and an advisor will contact you within 24 business hours.")),
                width=56, boxed=False, cls="gtc-glass gtc-reveal-right", pad_=pad(40, 34), anchor="cotizar"),
            row=True, gap=50, pad_=pad(110, 24),
        ),
        con(gmap(MAP_Q, 480), boxed=False, pad_=pad(0), cls="gtc-reveal"),
    ]
    return dict(
        group="contacto",
        title=L("Contacto", "Contact"),
        rm_title=L("Contacto y Cotizaciones | GENTEC México · 664 599 5242", "Contact & Quotes | GENTEC México · +52 664 599 5242"),
        rm_desc=L("Cotiza equipos para gases medicinales e industriales con GENTEC México. Tijuana, B.C. · Tel. 664 599 5242 · WhatsApp · contacto@specialgasaccesories.com",
                  "Get quotes for medical and industrial gas equipment from GENTEC México. Tijuana, B.C. · Phone +52 664 599 5242 · WhatsApp · contacto@specialgasaccesories.com"),
        kw=L("cotizar equipos gases medicinales,gentec tijuana teléfono,contacto gentec méxico", "medical gas equipment quote,gentec tijuana phone,gentec mexico contact"),
        featured="hero-gases-medicinales-hospital.jpg", elements=els,
    )


# =====================================================================  PRIVACIDAD
def page_privacidad(lang):
    L = (lambda es, en: es if lang == "es" else en)
    body = L(
        "<p><strong>Special Gas Accessories (GENTEC México)</strong>, con domicilio en Calle Vista del Rey 2371, Otay Vista, Tijuana, Baja California, C.P. 22450, es responsable del uso y protección de sus datos personales, conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares.</p>"
        "<h2>Datos que recabamos</h2><p>Nombre, empresa o institución, correo electrónico, teléfono y la información que usted nos proporcione voluntariamente mediante los formularios, WhatsApp o correo electrónico.</p>"
        "<h2>Finalidades</h2><p>Atender solicitudes de cotización e información, dar seguimiento a pedidos, envíos y garantías, y enviarle información comercial cuando usted lo autorice.</p>"
        "<h2>Transferencias</h2><p>Sus datos no se venden ni se comparten con terceros, salvo con empresas de paquetería para la entrega de pedidos o cuando lo requiera una autoridad competente.</p>"
        "<h2>Derechos ARCO</h2><p>Puede acceder, rectificar, cancelar u oponerse al uso de sus datos enviando una solicitud a <a href='mailto:contacto@specialgasaccesories.com'>contacto@specialgasaccesories.com</a>.</p>"
        "<h2>Cookies</h2><p>Este sitio utiliza cookies y tecnologías similares para mejorar la navegación y obtener estadísticas de uso. Puede deshabilitarlas desde la configuración de su navegador.</p>"
        "<h2>Marcas</h2><p>GENTEC® es marca registrada de Genstar Technologies Co., Inc. Las demás marcas mencionadas pertenecen a sus respectivos titulares y se citan solo con fines de compatibilidad.</p>"
        "<h2>Cambios al aviso</h2><p>Cualquier modificación a este aviso será publicada en esta página.</p>",
        "<p><strong>Special Gas Accessories (GENTEC México)</strong>, located at Calle Vista del Rey 2371, Otay Vista, Tijuana, Baja California 22450, Mexico, is responsible for the use and protection of your personal data in accordance with Mexico's Federal Law on the Protection of Personal Data Held by Private Parties.</p>"
        "<h2>Data we collect</h2><p>Name, company or institution, email, phone and any information you voluntarily provide through our forms, WhatsApp or email.</p>"
        "<h2>Purposes</h2><p>To answer quote and information requests, follow up on orders, shipments and warranties, and send commercial information when you authorize it.</p>"
        "<h2>Transfers</h2><p>Your data is not sold or shared with third parties, except courier companies for order delivery or when required by a competent authority.</p>"
        "<h2>Your rights</h2><p>You may access, rectify, cancel or object to the use of your data by sending a request to <a href='mailto:contacto@specialgasaccesories.com'>contacto@specialgasaccesories.com</a>.</p>"
        "<h2>Cookies</h2><p>This website uses cookies and similar technologies to improve browsing and obtain usage statistics. You can disable them in your browser settings.</p>"
        "<h2>Trademarks</h2><p>GENTEC® is a registered trademark of Genstar Technologies Co., Inc. Other brands mentioned belong to their respective owners and are cited for compatibility purposes only.</p>"
        "<h2>Changes</h2><p>Any changes to this policy will be published on this page.</p>",
    )
    els = [
        con(kicker(L("Legal", "Legal")), heading(L("Aviso de privacidad", "Privacy policy"), "h1"),
            pad_=pad(160, 24, 30, 24), gap=6),
        con(text(body, "gtc-legal"), pad_=pad(20, 24, 120, 24), extra={"boxed_width": {"unit": "px", "size": 860}}),
    ]
    return dict(
        group="privacidad",
        title=L("Aviso de privacidad", "Privacy policy"),
        rm_title=L("Aviso de Privacidad | GENTEC México", "Privacy Policy | GENTEC México"),
        rm_desc=L("Aviso de privacidad de GENTEC México (Special Gas Accessories): datos que recabamos, finalidades y cómo ejercer tus derechos ARCO.",
                  "GENTEC México (Special Gas Accessories) privacy policy: data we collect, purposes and how to exercise your rights."),
        kw="", featured="", elements=els,
    )


PAGES = [page_home, page_nosotros, page_catalogo, page_servicios, page_blog, page_contacto, page_privacidad]
