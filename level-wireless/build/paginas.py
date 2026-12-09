# -*- coding: utf-8 -*-
"""Páginas del sitio Level Wireless (Español) construidas con contenedores de Elementor.

Cada función devuelve: group, title, rm_title, rm_desc, kw, featured, faq, service y elements.
Textos: sin comillas dobles ni saltos de línea dentro de una misma cadena (ver elementor.py).
"""
from elementor import (con, heading, kicker, text, button, image, html, shortcode, counter, icon,
                       icon_box, icon_list, slider, gmap, accordion, posts, form, pad)

SLUGS = {
    "home": "inicio",
    "empresa": "empresa",
    "servicios": "servicios",
    "internet-dedicado": "internet-dedicado-empresarial",
    "fibra-optica": "internet-fibra-optica-empresarial",
    "microondas": "enlaces-por-microondas",
    "satelital": "internet-satelital-empresarial",
    "telefonia-ip": "telefonia-ip-sip-empresas",
    "soluciones": "soluciones-empresariales",
    "beneficios": "beneficios",
    "cobertura": "cobertura-nacional",
    "blog": "blog",
    "contacto": "contacto",
    "privacidad": "aviso-de-privacidad",
}


def U(group):
    return "/" if group == "home" else "/%s/" % SLUGS[group]


ADDRESS = "Blvd. Gustavo Díaz Ordaz 12415, Int. 4M-6ª, Fracc. El Paraíso, 22106 Tijuana, B.C., México"
PHONE = "+52 (664) 641 0640"
TEL = "tel:+526646410640"
EMAIL = "info@levelwireless.mx"
WA = "https://wa.me/526646410640?text=" + "Hola%20Level%20Wireless%2C%20quiero%20cotizar%20internet%20para%20mi%20empresa."
COTIZAR = U("contacto") + "#cotizar"


# ================================================================== bloques reutilizables
def page_hero(bg, crumb, kick, h1, lead, ctas=None, chips=None):
    crumbs = "<p><a href='/'>Inicio</a> &nbsp;/&nbsp; %s</p>" % crumb
    kids = [
        text(crumbs, "lvw-crumbs lvw-reveal"),
        kicker(kick),
        heading(h1, "h1", "lvw-title lvw-reveal"),
        text("<p>%s</p>" % lead, "lvw-lead lvw-reveal"),
    ]
    if chips:
        kids.append(html("<ul class='lvw-hero__chips'>%s</ul>" % "".join("<li>%s</li>" % c for c in chips), "lvw-reveal"))
    ctas = ctas if ctas is not None else [("¡Cotiza ahora!", COTIZAR, ""), ("Llamar: " + PHONE, TEL, "lvw-btn--ghost")]
    if ctas:
        kids.append(con(*[button(t, u, s) for t, u, s in ctas], row=True, gap=14, cls="lvw-reveal",
                        extra={"flex_direction_mobile": "row", "flex_wrap": "wrap"}))
    return con(*kids, cls="lvw-page-hero lvw-net", bg=bg, gap=18, parallax=True, justify="center")


def section_head(kick, title, lead=None, center=True):
    kids = [kicker(kick, center), heading(title, "h2", "lvw-title", "center" if center else None)]
    if lead:
        kids.append(text("<p>%s</p>" % lead, "lvw-lead" + (" lvw-center" if center else "")))
    return con(*kids, gap=14, cls="lvw-reveal", align="center" if center else None)


def cta_band(title="Conecta tu empresa con un internet que no se detiene",
             lead="Prueba nuestro servicio sin costo, instálalo en 24 a 72 horas y respáldalo con un SLA de 99.85% y soporte técnico 24/7.",
             btn="¡Solicita tu prueba gratis!"):
    return con(
        con(
            con(
                kicker("Level Wireless"),
                heading(title, "h2", "lvw-title"),
                text("<p>%s</p>" % lead),
                width=62, gap=14,
            ),
            con(
                button(btn, COTIZAR, align="right"),
                button("Llamar ahora", TEL, "lvw-btn--ghost", align="right"),
                width=38, gap=14, justify="center", align="flex-end",
            ),
            row=True, gap=40, cls="lvw-cta-band lvw-reveal-3d", align="center",
        ),
        cls="lvw-section lvw-section--tight",
    )


def faq_section(items, title="Preguntas frecuentes", kick="Resolvemos tus dudas", light=False):
    return con(
        con(
            con(kicker(kick), heading(title, "h2", "lvw-title"),
                text("<p>¿No encuentras tu respuesta? Escríbenos a <a href='mailto:%s'>%s</a> o llámanos al <a href='%s'>%s</a>.</p>" % (EMAIL, EMAIL, TEL, PHONE), "lvw-lead"),
                button("Hablar con un asesor", COTIZAR),
                width=38, gap=16, cls="lvw-reveal-left"),
            con(accordion(items), width=62, cls="lvw-reveal-right"),
            row=True, gap=50,
        ),
        cls="lvw-section" + (" lvw-light" if light else " lvw-section--alt"), anchor="faq",
    )


def contact_block(title="Solicita tu cotización sin compromiso", kick="Cotiza en minutos"):
    info = html(
        "<div class='lvw-contact-item'><svg viewBox='0 0 24 24'><path d='M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.2 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6a1 1 0 0 1-.3 1l-2.2 2.2Z'/></svg><div><b>Teléfono</b><a href='%s'>%s</a></div></div>"
        "<div class='lvw-contact-item' style='margin-top:18px'><svg viewBox='0 0 24 24'><path d='M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2Zm0 4-8 5-8-5V6l8 5 8-5v2Z'/></svg><div><b>Correo electrónico</b><a href='mailto:%s'>%s</a></div></div>"
        "<div class='lvw-contact-item' style='margin-top:18px'><svg viewBox='0 0 24 24'><path d='M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z'/></svg><div><b>Oficinas</b><span>%s</span></div></div>"
        "<div class='lvw-contact-item' style='margin-top:18px'><svg viewBox='0 0 24 24'><path d='M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.2 14.2L11 13V7h1.5v5.2l4.5 2.7-.8 1.3Z'/></svg><div><b>Horario de atención</b><span>Lunes a viernes, 9:00 a 18:00 h · Soporte técnico 24/7</span></div></div>"
        % (TEL, PHONE, EMAIL, EMAIL, ADDRESS)
    )
    return con(
        con(
            con(kicker(kick), heading(title, "h2", "lvw-title"),
                text("<p>Cuéntanos cómo opera tu empresa y un ingeniero de Level Wireless diseñará la solución de conectividad ideal: tecnología, ancho de banda y presupuesto. <strong>Te respondemos en menos de 24 horas hábiles.</strong></p>", "lvw-lead"),
                info, width=42, gap=18, cls="lvw-reveal-left"),
            con(form(), width=58, cls="lvw-glass lvw-gradient-border lvw-reveal-right"),
            row=True, gap=50,
        ),
        cls="lvw-section lvw-section--glow", anchor="cotizar",
    )


def stats_row():
    return con(
        con(counter(350, "+", "Proyectos completados"), width=25, width_tablet=50),
        con(counter(250, "+", "Clientes satisfechos"), width=25, width_tablet=50),
        con(counter(10, "+", "Años de experiencia"), width=25, width_tablet=50),
        con(counter(99.85, "%", "Garantía SLA"), width=25, width_tablet=50),
        row=True, wrap=True, cls="lvw-stats lvw-reveal-3d",
        extra={"flex_direction_mobile": "row"},
    )


def svc_card(img_, ic, title, desc, url, width=33):
    return con(
        icon(ic),
        heading(title, "h3", "lvw-card__title"),
        text("<p>%s</p>" % desc),
        text("<p>Conocer más</p>", "lvw-card__more"),
        cls="lvw-card lvw-tilt", bg=img_, href=url, width=width, gap=12,
    )


SERVICES = [
    ("centro-de-datos-internet-dedicado.jpg", "fas fa-server", "Internet dedicado y simétrico",
     "Ancho de banda exclusivo para tu empresa, misma velocidad de subida y bajada, IP pública fija y SLA de 99.85%.", "internet-dedicado"),
    ("internet-por-fibra-optica-empresas.jpg", "fas fa-network-wired", "Internet por fibra óptica",
     "Conectividad de alta densidad, escalable y con latencia ultra baja para aplicaciones críticas y la nube.", "fibra-optica"),
    ("enlace-por-microondas-torre-tijuana.jpg", "fas fa-broadcast-tower", "Enlaces por microondas",
     "Internet empresarial de alta disponibilidad donde no llega la fibra, instalado en días, no en meses.", "microondas"),
    ("internet-satelital-empresarial-mexico.jpg", "fas fa-satellite", "Internet satelital",
     "La tecnología satelital más avanzada: alta velocidad y baja latencia en cualquier punto de México.", "satelital"),
    ("telefonia-ip-sip-oficina-empresarial.jpg", "fas fa-phone-volume", "Telefonía IP (SIP)",
     "Troncales SIP, conmutador en la nube y números locales que aumentan la productividad de tu equipo.", "telefonia-ip"),
    ("videovigilancia-ip-empresas-tijuana.jpg", "fas fa-shield-alt", "Redes, Wi-Fi y videovigilancia",
     "Cableado estructurado, Smart Wi-Fi, videovigilancia IP y enlaces a la nube para operar sin límites.", "soluciones"),
]


# Carrusel de servicios (inicio): mismos datos que lvw_services_list() en inc/shortcodes.php
SERVICES_CAROUSEL = [
    ("centro-de-datos-internet-dedicado.jpg", "Internet dedicado y simétrico", "Ancho de banda exclusivo, misma velocidad de subida y bajada, IP fija y SLA de 99.85%.", "internet-dedicado"),
    ("internet-por-fibra-optica-empresas.jpg", "Internet por fibra óptica", "Conectividad escalable y de latencia ultra baja para aplicaciones críticas y la nube.", "fibra-optica"),
    ("enlace-por-microondas-torre-tijuana.jpg", "Enlaces por microondas", "Alta disponibilidad donde no llega la fibra, instalado en días, no en meses.", "microondas"),
    ("internet-satelital-empresarial-mexico.jpg", "Internet satelital", "Alta velocidad y baja latencia en cualquier punto de la República Mexicana.", "satelital"),
    ("telefonia-ip-sip-oficina-empresarial.jpg", "Telefonía IP (SIP)", "Troncales SIP, conmutador en la nube y números locales para tu equipo.", "telefonia-ip"),
    ("videovigilancia-ip-empresas-tijuana.jpg", "Redes, Wi-Fi y videovigilancia", "Cableado estructurado, Smart Wi-Fi y videovigilancia IP para operar sin límites.", "soluciones"),
]


def services_grid(exclude=None):
    cards = [svc_card(i, ic, t, d, U(g)) for i, ic, t, d, g in SERVICES if g != exclude]
    return con(*cards, row=True, wrap=True, gap=26, cls="lvw-stagger", extra={"flex_direction_mobile": "column"})


BENEFITS = [
    ("fas fa-flask", "Pruebas totalmente gratuitas", "Comprueba la velocidad y estabilidad del servicio en tu empresa antes de contratar."),
    ("fas fa-bolt", "Instalación en 24 a 72 horas", "Instalación gratuita e inmediata con técnicos certificados, sin frenar tu operación."),
    ("fas fa-headset", "Soporte técnico 24/7", "Ingenieros reales atienden tus incidencias a cualquier hora, los 365 días del año."),
    ("fas fa-file-signature", "Sin contratos forzosos", "Te quedas por la calidad del servicio, no por una cláusula de permanencia."),
    ("fas fa-tags", "Precio competitivo", "Planes empresariales con el mejor costo-beneficio del mercado y sin cargos ocultos."),
    ("fas fa-shield-alt", "Garantía SLA 99.85%", "Acuerdo de nivel de servicio por escrito que respalda la disponibilidad de tu enlace."),
    ("fas fa-route", "Fibra óptica y microondas", "Entregamos el servicio por la tecnología que mejor se adapta a tu ubicación."),
    ("fas fa-map-marked-alt", "Cobertura en todo México", "Conectamos oficinas, plantas y sucursales en toda la República Mexicana."),
]


def benefits_grid(items=BENEFITS, light=False):
    return con(*[con(icon_box(ic, t, d), width=25, width_tablet=50) for ic, t, d in items],
               row=True, wrap=True, gap=22, cls="lvw-stagger", extra={"flex_direction_mobile": "column"})


def process_steps():
    steps = [
        ("Diagnóstico sin costo", "Analizamos tu ubicación, número de usuarios y aplicaciones críticas para definir la mejor tecnología."),
        ("Prueba gratuita", "Instalamos un enlace de prueba para que compruebes la velocidad y estabilidad antes de decidir."),
        ("Instalación en 24-72 h", "Nuestros técnicos certificados dejan tu enlace operando y documentado, sin interrumpir tu negocio."),
        ("Monitoreo y soporte 24/7", "Supervisamos tu servicio de forma proactiva y respondemos a cualquier incidencia al instante."),
    ]
    return con(*[con(heading(t, "h3"), text("<p>%s</p>" % d), cls="lvw-step", width=25, width_tablet=50, gap=8) for t, d in steps],
               row=True, wrap=True, gap=26, cls="lvw-steps lvw-stagger", extra={"flex_direction_mobile": "column", "padding": pad(30, 0, 0, 0)})


INDUSTRIES = [
    ("fas fa-industry", "Manufactura y maquiladoras", "Enlaces simétricos para ERP, MES y comunicación con corporativos en el extranjero."),
    ("fas fa-building", "Corporativos y oficinas", "Videoconferencias, nube y telefonía IP sin cortes para equipos de alto rendimiento."),
    ("fas fa-store", "Retail y cadenas", "Conectividad estable para puntos de venta, inventarios y pagos con tarjeta."),
    ("fas fa-hospital", "Salud", "Expedientes clínicos, telemedicina e imagenología con la seguridad de una red dedicada."),
    ("fas fa-graduation-cap", "Educación", "Aulas híbridas, plataformas en línea y Wi-Fi de alto desempeño para campus."),
    ("fas fa-hotel", "Hotelería y turismo", "Smart Wi-Fi para huéspedes y operación hotelera conectada las 24 horas."),
    ("fas fa-truck", "Logística y transporte", "Rastreo, almacenes y centros de distribución siempre en línea."),
    ("fas fa-landmark", "Gobierno y finanzas", "Enlaces privados con alta disponibilidad y protocolos de seguridad estrictos."),
]


# ================================================================== INICIO
def p_home():
    slides = [
        {"img": "internet-empresarial-tijuana-red-de-datos.jpg", "thumb": "Internet empresarial", "kicker": "+10 años conectando empresas en México",
         "title": "Internet <em>empresarial</em> que impulsa tu negocio",
         "text": "Internet dedicado y simétrico para empresas en Tijuana y toda la República Mexicana. Velocidad garantizada, IP fija y un SLA de 99.85% que respalda cada minuto de tu operación.",
         "chips": "Dedicado, Simétrico, SLA 99.85%, Soporte 24/7", "btn": "¡Contrata ahora!", "url": COTIZAR, "btn2": "Ver servicios", "url2": U("servicios")},
        {"img": "internet-por-fibra-optica-empresas.jpg", "thumb": "Fibra óptica", "kicker": "Internet por fibra óptica",
         "title": "La velocidad de la <em>luz</em> en tu empresa",
         "text": "Soluciones de fibra óptica de alta densidad, escalables y con latencia ultra baja para videoconferencias, nube, VoIP y grandes transferencias de datos.",
         "chips": "Latencia ultra baja, Escalable, Alta densidad", "btn": "Cotizar fibra óptica", "url": COTIZAR, "btn2": "Conocer más", "url2": U("fibra-optica")},
        {"img": "enlace-por-microondas-torre-tijuana.jpg", "thumb": "Microondas", "kicker": "Señal por microondas",
         "title": "Conectividad <em>sin límites</em> donde no llega la fibra",
         "text": "Enlaces punto a punto por microondas que llevan internet empresarial de alta disponibilidad a parques industriales, bodegas y zonas remotas en días.",
         "chips": "Punto a punto, Instalación rápida, Alta disponibilidad", "btn": "Cotizar enlace", "url": COTIZAR, "btn2": "Conocer más", "url2": U("microondas")},
        {"img": "internet-satelital-empresarial-mexico.jpg", "thumb": "Satelital", "kicker": "Internet satelital empresarial",
         "title": "Cobertura <em>nacional</em> desde el espacio",
         "text": "La tecnología satelital más avanzada del mundo: internet de alta velocidad y baja latencia para operaciones en cualquier rincón de México.",
         "chips": "Baja latencia, Todo México, Respaldo redundante", "btn": "Cotizar satelital", "url": COTIZAR, "btn2": "Conocer más", "url2": U("satelital")},
        {"img": "telefonia-ip-sip-oficina-empresarial.jpg", "thumb": "Telefonía IP", "kicker": "SIP · Telefonía IP",
         "title": "Comunicaciones que <em>multiplican</em> tu productividad",
         "text": "Telefonía IP con troncales SIP, conmutador virtual y números locales. Une voz e internet en un solo proveedor y reduce tus costos de comunicación.",
         "chips": "Troncales SIP, Conmutador en la nube, Internet + Voz", "btn": "Cotizar telefonía IP", "url": COTIZAR, "btn2": "Conocer más", "url2": U("telefonia-ip")},
        {"img": "centro-de-datos-internet-dedicado.jpg", "thumb": "Alta disponibilidad", "kicker": "Infraestructura de clase mundial",
         "title": "Tu operación <em>siempre</em> en línea",
         "text": "Redes redundantes, monitoreo proactivo y soporte técnico 24/7 para que tu empresa nunca se desconecte. Prueba el servicio sin costo.",
         "chips": "Monitoreo 24/7, Redundancia, Sin contratos forzosos", "btn": "Solicitar prueba gratis", "url": COTIZAR, "btn2": "Ver beneficios", "url2": U("beneficios")},
    ]
    faq = [
        ("¿Qué es el internet dedicado empresarial?", "Es un enlace de internet exclusivo para tu empresa: el ancho de banda contratado no se comparte con otros usuarios, es simétrico (misma velocidad de subida y bajada), incluye IP pública fija y está respaldado por un SLA de disponibilidad de 99.85%."),
        ("¿En cuánto tiempo instalan el servicio?", "En la mayoría de los casos realizamos la instalación de forma gratuita en un plazo de 24 a 72 horas después del estudio de factibilidad, sin interrumpir la operación de tu empresa."),
        ("¿Puedo probar el servicio antes de contratar?", "Sí. Ofrecemos pruebas de servicio totalmente gratuitas para que compruebes la velocidad, la latencia y la estabilidad del enlace en tus propias instalaciones."),
        ("¿Tienen contratos forzosos?", "No. En Level Wireless no manejamos contratos forzosos: nuestros clientes permanecen por la calidad del servicio y el soporte técnico 24/7."),
        ("¿Dónde tienen cobertura?", "Tenemos oficinas en Tijuana, Baja California, y cobertura en toda la República Mexicana mediante fibra óptica, enlaces por microondas e internet satelital."),
        ("¿Ofrecen internet y telefonía IP en un solo paquete?", "Sí. Nuestro plan Telefonía IP + Internet integra troncales SIP, conmutador virtual y conectividad dedicada en una sola factura y con un solo punto de soporte."),
    ]
    els = [
        con(slider(slides), boxed=False, cls="lvw-hero-wrap"),
        con(shortcode("[lvw_marquee]"), boxed=False),
        # Intro + cifras
        con(
            con(
                con(
                    kicker("Somos Level Wireless"),
                    heading("Conecta tu negocio al futuro con un <em>socio estratégico</em> en conectividad", "h2"),
                    icon_list([
                        ("fas fa-check", "<strong>Equipo profesional:</strong> ingenieros certificados que diseñan, instalan y monitorean tu red.", None),
                        ("fas fa-check", "<strong>Cobertura nacional:</strong> tu empresa siempre conectada, desde una oficina hasta cientos de sucursales.", None),
                        ("fas fa-check", "<strong>Garantía por escrito:</strong> SLA de 99.85% y soporte técnico 24/7.", None),
                    ]),
                    con(button("Conócenos", U("empresa")), button("Ver beneficios", U("beneficios"), "lvw-btn--ghost"), row=True, gap=14,
                        extra={"flex_direction_mobile": "row", "flex_wrap": "wrap"}),
                    width=52, gap=20, cls="lvw-reveal-left",
                ),
                con(
                    image("asesor-comercial-level-wireless.jpg", "lvw-img lvw-mask-reveal"),
                    con(heading("99.85%", "p"), text("<p>de disponibilidad garantizada</p>"), cls="lvw-badge"),
                    width=48, cls="lvw-reveal-right",
                ),
                row=True, gap=60, align="center",
            ),
            stats_row(),
            cls="lvw-section lvw-section--glow", gap=80,
        ),
        # Servicios
        con(
            section_head("Conectividad de última generación", "Soluciones de internet y telefonía para <em>cada empresa</em>",
                         "Elegimos contigo la tecnología ideal según tu ubicación, número de usuarios y aplicaciones críticas. Un solo proveedor para internet, voz y redes."),
            shortcode("[lvw_servicios_carrusel]"),
            con(button("¡Ver todos los servicios!", U("servicios"), align="center"), align="center"),
            cls="lvw-section lvw-section--alt lvw-section--grid lvw-section--carrusel", gap=50,
        ),
        # Beneficios (sección clara)
        con(
            section_head("Beneficios exclusivos", "Más que un proveedor de internet: tu <em>aliado</em> en telecomunicaciones",
                         "Diseñamos una experiencia de conexión completa para que aproveches al máximo tu enlace y optimices tus comunicaciones."),
            benefits_grid(),
            cls="lvw-section lvw-light", gap=50,
        ),
        # Proceso
        con(
            section_head("Así de fácil", "Tu empresa conectada en <em>4 pasos</em>", "Un proceso transparente, sin letras chiquitas y con acompañamiento de principio a fin."),
            process_steps(),
            cls="lvw-section lvw-net", gap=60,
        ),
        # Planes
        con(
            section_head("Planes Enlace", "Un plan para cada etapa de tu <em>crecimiento</em>",
                         "Nuestra oferta cubre todas las necesidades de tu empresa o negocio. Te asesoramos para elegir el ancho de banda exacto que necesitas."),
            con(
                con(heading("Conectividad", "p", "lvw-plan__tag"), heading("<strong>Internet</strong> empresarial", "h3", "lvw-plan__name"),
                    text("<p>Plus, avanzado, simétrico y seguro para oficinas y PyMEs.</p>"),
                    icon_list(["Internet simétrico o asimétrico", "Fibra óptica o microondas", "IP pública disponible", "Soporte técnico 24/7"]),
                    button("Cotizar plan", COTIZAR, "lvw-btn--ghost"), cls="lvw-plan lvw-tilt", width=33, gap=16),
                con(heading("Más solicitado", "p", "lvw-plan__tag"), heading("<strong>Telefonía IP</strong> + Internet", "h3", "lvw-plan__name"),
                    text("<p>Productividad total con conexión SIP e internet dedicado en una sola solución.</p>"),
                    icon_list(["Internet dedicado y simétrico", "Troncales SIP y números locales", "Conmutador virtual en la nube", "Una sola factura y un solo soporte"]),
                    button("Cotizar plan", COTIZAR), cls="lvw-plan lvw-plan--hot lvw-tilt lvw-gradient-border", width=33, gap=16),
                con(heading("Misión crítica", "p", "lvw-plan__tag"), heading("<strong>Internet</strong> dedicado", "h3", "lvw-plan__name"),
                    text("<p>Servicio de internet empresarial con conexión segura y máxima disponibilidad.</p>"),
                    icon_list(["Ancho de banda 100% garantizado", "SLA de 99.85% por escrito", "Alta disponibilidad y redundancia", "Monitoreo proactivo"]),
                    button("Cotizar plan", COTIZAR, "lvw-btn--ghost"), cls="lvw-plan lvw-tilt", width=33, gap=16),
                row=True, gap=26, cls="lvw-stagger", align="stretch",
            ),
            cls="lvw-section lvw-section--alt", gap=50, anchor="planes",
        ),
        # Industrias
        con(
            section_head("Sectores que conectamos", "Experiencia en las industrias que <em>mueven a México</em>"),
            con(*[con(icon_box(ic, t, d, "lvw-feature lvw-feature--row"), width=25, width_tablet=50) for ic, t, d in INDUSTRIES],
                row=True, wrap=True, gap=20, cls="lvw-stagger", extra={"flex_direction_mobile": "column"}),
            cls="lvw-section", gap=50,
        ),
        # Cobertura
        con(
            con(
                con(image("cobertura-nacional-desde-tijuana.jpg", "lvw-img lvw-img--mapa"), width=58, cls="lvw-reveal-left"),
                con(
                    kicker("¡Cobertura nacional de alta velocidad!"),
                    heading("Desde Tijuana para <em>toda la República</em>", "h2"),
                    text("<p>Nuestro centro de monitoreo supervisa cada enlace en tiempo real. Combinamos <strong>fibra óptica, microondas y tecnología satelital</strong> para llevar internet empresarial a oficinas, plantas industriales y sucursales en cualquier estado del país.</p>", "lvw-lead"),
                    icon_list(["Oficinas centrales en Tijuana, Baja California", "Enlaces en parques industriales y zonas remotas", "Redundancia con tecnologías complementarias", "Monitoreo proactivo y soporte 24/7"]),
                    button("Consultar cobertura", U("cobertura")),
                    width=42, gap=20, cls="lvw-reveal-right",
                ),
                row=True, gap=60, align="center",
            ),
            cls="lvw-section lvw-section--glow lvw-section--mapa",
        ),
        faq_section(faq),
        # Blog
        con(
            section_head("Blog", "Ideas para una empresa <em>mejor conectada</em>", "Guías, tendencias y consejos de nuestros ingenieros sobre internet empresarial y telefonía IP."),
            posts(3),
            con(button("Ir al blog", U("blog"), "lvw-btn--ghost"), align="center"),
            cls="lvw-section", gap=50,
        ),
        contact_block(),
    ]
    return {
        "group": "home", "title": "Inicio",
        "rm_title": "Internet Empresarial Dedicado en Tijuana | Level Wireless",
        "rm_desc": "Internet dedicado y simétrico para empresas: fibra óptica, microondas, satelital y telefonía IP. SLA 99.85%, soporte 24/7 e instalación en 24-72 h. ¡Cotiza!",
        "kw": "internet empresarial,internet dedicado Tijuana,internet para empresas,internet simétrico,telefonía IP",
        "pillar": True, "featured": "internet-empresarial-tijuana-red-de-datos.jpg", "faq": faq, "elements": els,
    }


# ================================================================== EMPRESA
def p_empresa():
    values = [
        ("fas fa-lightbulb", "Innovación", "Adoptamos tecnología de vanguardia para anticiparnos a las necesidades de conectividad de nuestros clientes."),
        ("fas fa-medal", "Excelencia", "Cuidamos cada detalle técnico y de servicio con estándares de calidad de clase mundial."),
        ("fas fa-heart", "Pasión por el cliente", "Escuchamos, entendemos y resolvemos: tu operación es nuestra prioridad."),
        ("fas fa-user-graduate", "Desarrollo humano", "Formamos talento de excelencia en telecomunicaciones con aprendizaje continuo."),
        ("fas fa-users", "Trabajo en equipo", "Ingeniería, soporte y ventas trabajan como una sola unidad al servicio de tu empresa."),
        ("fas fa-balance-scale", "Integridad", "Actuamos con transparencia: precios claros, sin letras chiquitas ni contratos forzosos."),
    ]
    els = [
        page_hero("asesor-comercial-level-wireless.jpg", "Empresa", "+10 años al servicio de las empresas",
                  "Level Wireless: internet dedicado para empresas",
                  "Somos tu socio estratégico en conectividad empresarial. Desde Tijuana, conectamos a cientos de compañías en México con internet dedicado, fibra óptica, microondas, satelital y telefonía IP."),
        con(
            con(
                con(kicker("Nuestra historia"),
                    heading("Más de una década potenciando el <em>crecimiento</em> de las empresas", "h2"),
                    text("<p>Con más de 10 años de experiencia en la industria de las telecomunicaciones, en <strong>Level Wireless</strong> hemos dedicado nuestra trayectoria a potenciar el crecimiento de las empresas. A través de nuestros servicios de <strong>internet dedicado y simétrico</strong> hemos optimizado las operaciones de cientos de compañías, garantizando una conectividad de alta calidad y un rendimiento excepcional.</p><p>Nacimos en Tijuana, una de las ciudades más dinámicas e industriales del país, y desde aquí llevamos conectividad de misión crítica a manufactura, corporativos, comercio, salud y educación en toda la República Mexicana. Nuestro compromiso es ser tu aliado estratégico en el mundo digital.</p>", "lvw-lead"),
                    width=55, gap=20, cls="lvw-reveal-left"),
                con(image("instalacion-de-redes-cableado-estructurado.jpg", "lvw-img lvw-mask-reveal"),
                    con(heading("+350", "p"), text("<p>proyectos completados</p>"), cls="lvw-badge"),
                    width=45, cls="lvw-reveal-right"),
                row=True, gap=60, align="center",
            ),
            stats_row(),
            cls="lvw-section lvw-section--glow", gap=80,
        ),
        con(
            con(
                con(icon("fas fa-bullseye", "lvw-badge-icon"), heading("Nuestra misión", "h3"),
                    text("<p>Desarrollar talento humano de excelencia en el sector de las telecomunicaciones. A través de una cultura de aprendizaje continuo y desarrollo profesional, fomentamos el crecimiento de nuestros colaboradores, quienes a su vez nos permiten ofrecer soluciones innovadoras y personalizadas que superan las expectativas de nuestros clientes.</p>"),
                    cls="lvw-glass lvw-tilt", width=50, gap=14),
                con(icon("fas fa-rocket", "lvw-badge-icon"), heading("Nuestro objetivo", "h3"),
                    text("<p>Ser el aliado estratégico de nuestros clientes, brindándoles soluciones de telecomunicaciones personalizadas y de alta calidad que superen sus expectativas. A través de una comunicación fluida y transparente, construimos relaciones duraderas basadas en la confianza y la satisfacción del cliente.</p>"),
                    cls="lvw-glass lvw-tilt", width=50, gap=14),
                row=True, gap=26, cls="lvw-stagger",
            ),
            cls="lvw-section lvw-section--alt lvw-section--grid", anchor="mision",
        ),
        con(
            section_head("Nuestros valores", "La cultura que hay detrás de <em>cada conexión</em>"),
            con(*[con(icon_box(ic, t, d), width=33, width_tablet=50) for ic, t, d in values],
                row=True, wrap=True, gap=22, cls="lvw-stagger", extra={"flex_direction_mobile": "column"}),
            cls="lvw-section lvw-light", gap=50, anchor="valores",
        ),
        con(
            con(
                con(kicker("¿Por qué elegirnos?"),
                    heading("Ingeniería local, <em>alcance nacional</em>", "h2"),
                    text("<p>Combinamos la cercanía de un equipo local con la infraestructura de un operador nacional. Cada proyecto lo diseña un ingeniero que conoce tu operación y lo respalda un centro de monitoreo que trabaja las 24 horas.</p>", "lvw-lead"),
                    icon_list(["Equipo altamente cualificado para garantizar resultados óptimos", "Tecnologías complementarias: fibra, microondas, satélite y SIP", "Atención personalizada con un ejecutivo de cuenta asignado", "Soluciones a la medida, desde una PyME hasta cientos de sucursales"]),
                    button("¡Estamos listos para atenderte!", COTIZAR),
                    width=55, gap=20, cls="lvw-reveal-left"),
                con(image("soporte-tecnico-24-7-centro-de-monitoreo.jpg", "lvw-img lvw-mask-reveal"), width=45, cls="lvw-reveal-right"),
                row=True, gap=60, align="center",
            ),
            cls="lvw-section lvw-net",
        ),
        cta_band(),
    ]
    return {
        "group": "empresa", "title": "Empresa",
        "rm_title": "Nosotros: +10 Años en Internet Empresarial | Level Wireless",
        "rm_desc": "Conoce a Level Wireless: más de 10 años y 350 proyectos conectando empresas con internet dedicado, fibra óptica y telefonía IP. Misión, objetivo y valores.",
        "kw": "proveedor de internet empresarial,Level Wireless,empresa de telecomunicaciones Tijuana",
        "featured": "asesor-comercial-level-wireless.jpg", "elements": els,
    }


# ================================================================== SERVICIOS (hub)
def p_servicios():
    extras = [
        ("fas fa-wifi", "Smart Wi-Fi", "Redes inalámbricas administradas en la nube, con portal cautivo, analítica y cobertura total para oficinas, hoteles y comercios."),
        ("fas fa-video", "Videovigilancia", "Cámaras IP, grabación en la nube y monitoreo remoto para proteger tus instalaciones las 24 horas."),
        ("fas fa-cloud", "Cloud Enlace", "Conexiones privadas y seguras hacia tus servicios en la nube y centros de datos."),
        ("fas fa-project-diagram", "Redes empresariales", "Cableado estructurado, switches, VLAN y diseño de red LAN/WAN para tu operación."),
        ("fas fa-random", "Alta disponibilidad", "Enlaces de respaldo con conmutación automática para que tu empresa nunca se desconecte."),
        ("fas fa-sitemap", "Soluciones de valor", "Interconexión de sucursales, VPN y proyectos especiales de telecomunicaciones a la medida."),
    ]
    els = [
        page_hero("internet-empresarial-tijuana-red-de-datos.jpg", "Servicios", "Conectados contigo",
                  "Servicios de internet y telecomunicaciones para empresas",
                  "En Level Wireless tu conexión es nuestra prioridad. Te ofrecemos una amplia gama de servicios de telecomunicaciones diseñados para las necesidades específicas de tu empresa: confiables, rápidos y seguros.",
                  chips=["Internet dedicado", "Fibra óptica", "Microondas", "Satelital", "Telefonía IP"]),
        con(
            section_head("Servicios empresariales", "Elige la tecnología <em>ideal</em> para tu operación",
                         "Con nuestra experiencia y tecnología de vanguardia te garantizamos una conexión confiable, rápida y segura. Nuestro equipo de expertos te brinda un servicio personalizado para que te concentres en lo que realmente importa: tu negocio."),
            services_grid(),
            cls="lvw-section lvw-section--grid", gap=50,
        ),
        con(
            section_head("Comparativa", "¿Qué tecnología necesita <em>tu empresa</em>?"),
            html(
                "<div class='lvw-table-wrap'><table class='lvw-table'><thead><tr><th>Característica</th><th>Fibra óptica</th><th>Microondas</th><th>Satelital</th></tr></thead><tbody>"
                "<tr><td>Ideal para</td><td>Zonas urbanas y corporativos</td><td>Parques industriales y zonas sin fibra</td><td>Sitios remotos y respaldo</td></tr>"
                "<tr><td>Latencia</td><td>Ultra baja</td><td>Baja</td><td>Baja (órbita baja)</td></tr>"
                "<tr><td>Tiempo de instalación</td><td>Según factibilidad de red</td><td>24 a 72 horas</td><td>24 a 72 horas</td></tr>"
                "<tr><td>Internet simétrico</td><td class='yes'>Sí</td><td class='yes'>Sí</td><td>Según plan</td></tr>"
                "<tr><td>Escalabilidad</td><td>Muy alta</td><td>Alta</td><td>Media</td></tr>"
                "<tr><td>Uso como respaldo</td><td>Enlace principal</td><td class='yes'>Excelente</td><td class='yes'>Excelente</td></tr>"
                "</tbody></table></div>", "lvw-reveal-3d"),
            text("<p class='lvw-center'>¿No sabes cuál elegir? Un ingeniero de Level Wireless realiza un <strong>estudio de factibilidad sin costo</strong> y te recomienda la combinación ideal.</p>", "lvw-lead lvw-center"),
            cls="lvw-section lvw-section--alt", gap=40,
        ),
        con(
            section_head("Servicios adicionales", "Todo lo que tu red necesita, <em>en un solo lugar</em>"),
            con(*[con(icon_box(ic, t, d), width=33, width_tablet=50) for ic, t, d in extras],
                row=True, wrap=True, gap=22, cls="lvw-stagger", extra={"flex_direction_mobile": "column"}),
            con(button("Ver soluciones empresariales", U("soluciones")), align="center"),
            cls="lvw-section lvw-light", gap=50,
        ),
        con(
            section_head("Planes Enlace", "Nuestra oferta cubre todas las necesidades de tu <em>empresa o negocio</em>"),
            con(
                con(icon_box("fas fa-globe-americas", "Internet", "Internet empresarial plus, avanzado, simétrico y seguro por fibra óptica, microondas o satélite."), width=33),
                con(icon_box("fas fa-phone-alt", "Telefonía IP + Internet", "Productividad y conexión SIP con internet dedicado en una sola solución y una sola factura."), width=33),
                con(icon_box("fas fa-plus-circle", "Servicios adicionales", "Smart Wi-Fi, videovigilancia, Cloud Enlace y redes para completar tu ecosistema digital."), width=33),
                row=True, gap=22, cls="lvw-stagger",
            ),
            cls="lvw-section lvw-net", gap=50,
        ),
        cta_band(),
    ]
    return {
        "group": "servicios", "title": "Servicios",
        "rm_title": "Servicios de Internet y Telefonía para Empresas | Level Wireless",
        "rm_desc": "Internet dedicado, fibra óptica, enlaces por microondas, internet satelital, telefonía IP, Smart Wi-Fi y videovigilancia para empresas en México. ¡Cotiza hoy!",
        "kw": "servicios de telecomunicaciones para empresas,internet para negocios,paquetes de internet para empresas",
        "featured": "internet-empresarial-tijuana-red-de-datos.jpg", "elements": els,
    }


# ================================================================== plantilla de página de servicio
def service_page(group, bg, crumb, kick, h1, lead, chips, intro_kick, intro_title, intro_html, intro_img, checklist,
                 feats_title, feats, uses_title, uses, faq, side_img=None, extra=None):
    els = [
        page_hero(bg, "<a href='%s'>Servicios</a> &nbsp;/&nbsp; %s" % (U("servicios"), crumb), kick, h1, lead, chips=chips),
        con(
            con(
                con(kicker(intro_kick), heading(intro_title, "h2"), text(intro_html, "lvw-lead"), icon_list(checklist),
                    con(button("¡Cotiza ahora!", COTIZAR), button("Llamar ahora", TEL, "lvw-btn--ghost"), row=True, gap=14,
                        extra={"flex_direction_mobile": "row", "flex_wrap": "wrap"}),
                    width=55, gap=20, cls="lvw-reveal-left"),
                con(image(intro_img, "lvw-img lvw-mask-reveal"),
                    con(heading("99.85%", "p"), text("<p>SLA garantizado</p>"), cls="lvw-badge"),
                    width=45, cls="lvw-reveal-right"),
                row=True, gap=60, align="center",
            ),
            cls="lvw-section lvw-section--glow",
        ),
        con(
            section_head("Características", feats_title),
            con(*[con(icon_box(ic, t, d), width=33, width_tablet=50) for ic, t, d in feats],
                row=True, wrap=True, gap=22, cls="lvw-stagger", extra={"flex_direction_mobile": "column"}),
            cls="lvw-section lvw-section--alt lvw-section--grid", gap=50,
        ),
    ]
    if extra:
        els.append(extra)
    els += [
        con(
            con(
                con(image(side_img or bg, "lvw-img lvw-mask-reveal"), width=45, cls="lvw-reveal-left"),
                con(kicker("Casos de uso"), heading(uses_title, "h2"),
                    icon_list(uses, "lvw-list"),
                    width=55, gap=20, cls="lvw-reveal-right"),
                row=True, gap=60, align="center",
            ),
            cls="lvw-section lvw-net",
        ),
        con(
            section_head("Proceso", "Conectamos tu empresa en <em>4 pasos</em>"),
            process_steps(),
            cls="lvw-section lvw-section--alt", gap=60,
        ),
        faq_section(faq, light=True),
        con(
            section_head("Otros servicios", "Complementa tu conectividad"),
            services_grid(exclude=group),
            cls="lvw-section", gap=50,
        ),
        contact_block("Cotiza tu " + crumb.lower() + " hoy mismo"),
    ]
    return els


# ================================================================== INTERNET DEDICADO
def p_dedicado():
    faq = [
        ("¿Cuál es la diferencia entre internet dedicado e internet compartido?", "En el internet compartido (residencial o PyME básico) el ancho de banda se reparte entre muchos usuarios y la velocidad cae en horas pico. En el internet dedicado el ancho de banda es exclusivo para tu empresa, simétrico y garantizado por un SLA."),
        ("¿Qué significa internet simétrico?", "Que la velocidad de subida es igual a la de bajada. Es indispensable para videoconferencias, respaldos en la nube, VPN, servidores propios y telefonía IP."),
        ("¿El internet dedicado incluye IP pública fija?", "Sí. Nuestros enlaces dedicados incluyen direccionamiento IP público fijo para publicar servidores, VPN, cámaras y aplicaciones de tu empresa."),
        ("¿Qué pasa si se presenta una falla?", "Nuestro centro de monitoreo detecta la incidencia de forma proactiva y el soporte técnico 24/7 la atiende de inmediato, respaldado por un SLA de 99.85% de disponibilidad."),
        ("¿Puedo aumentar el ancho de banda después?", "Sí. Nuestros enlaces son escalables: puedes crecer tu ancho de banda conforme crece tu empresa, normalmente sin cambiar de equipo ni reinstalar."),
    ]
    feats = [
        ("fas fa-tachometer-alt", "Ancho de banda 100% garantizado", "La velocidad contratada es exclusiva para tu empresa, sin saturación en horas pico."),
        ("fas fa-exchange-alt", "Simétrico 1:1", "Misma velocidad de subida y bajada para nube, videollamadas, VPN y servidores."),
        ("fas fa-map-pin", "IP pública fija", "Direccionamiento IP estático para publicar servicios y conectar sucursales de forma segura."),
        ("fas fa-file-contract", "SLA de 99.85%", "Acuerdo de nivel de servicio por escrito que respalda la disponibilidad de tu enlace."),
        ("fas fa-heartbeat", "Monitoreo proactivo", "Supervisamos tu enlace 24/7 y actuamos antes de que una falla afecte tu operación."),
        ("fas fa-layer-group", "Escalable", "Aumenta tu ancho de banda conforme crece tu empresa, sin reinstalaciones."),
    ]
    uses = [
        "<strong>Manufactura y maquiladoras:</strong> ERP, MES y comunicación constante con corporativos en Estados Unidos y Asia.",
        "<strong>Corporativos:</strong> videoconferencias en alta definición, Microsoft 365, Google Workspace y CRM en la nube.",
        "<strong>Centros de contacto:</strong> cientos de llamadas VoIP simultáneas sin cortes ni eco.",
        "<strong>Hospitales y clínicas:</strong> imagenología, expediente clínico electrónico y telemedicina.",
        "<strong>Empresas con servidores propios:</strong> publicación de aplicaciones, VPN y respaldos remotos.",
    ]
    els = service_page(
        "internet-dedicado", "centro-de-datos-internet-dedicado.jpg", "Internet dedicado", "Internet dedicado y simétrico",
        "Internet dedicado para empresas con <em>velocidad garantizada</em>",
        "Ancho de banda exclusivo, simétrico y con IP pública fija para que tu empresa trabaje sin interrupciones. Respaldado por un SLA de 99.85% y soporte técnico 24/7.",
        ["Ancho de banda exclusivo", "Simétrico 1:1", "IP fija", "SLA 99.85%"],
        "Internet empresarial de misión crítica", "La conexión que tu empresa necesita para <em>no detenerse</em>",
        "<p>El <strong>internet dedicado empresarial</strong> de Level Wireless es un enlace exclusivo para tu organización: no compartes ancho de banda con nadie, la velocidad de subida es igual a la de bajada y la disponibilidad está garantizada por contrato.</p><p>Es la solución ideal para empresas que dependen de aplicaciones en la nube, videoconferencias, telefonía IP, servidores propios y transferencias de datos de gran volumen, en Tijuana y en toda la República Mexicana.</p>",
        "router-empresarial-fibra-optica.jpg",
        ["Velocidad simétrica garantizada las 24 horas", "Entrega por fibra óptica o microondas", "Instalación gratuita en 24 a 72 horas", "Pruebas de servicio sin costo"],
        "Todo lo que incluye tu <em>internet dedicado</em>", feats,
        "Diseñado para empresas que <em>no pueden detenerse</em>", uses, faq, side_img="conectividad-parques-industriales-tijuana.jpg",
    )
    return {
        "group": "internet-dedicado", "title": "Internet dedicado empresarial",
        "rm_title": "Internet Dedicado para Empresas | Simétrico con SLA 99.85%",
        "rm_desc": "Internet dedicado y simétrico para empresas en Tijuana y México: ancho de banda exclusivo, IP fija, SLA 99.85% y soporte 24/7. ¡Prueba gratis y cotiza!",
        "kw": "internet dedicado para empresas,internet simétrico,internet dedicado Tijuana,internet empresarial",
        "pillar": True, "featured": "centro-de-datos-internet-dedicado.jpg", "faq": faq,
        "service": {"name": "Internet dedicado empresarial", "type": "Internet dedicado y simétrico", "desc": "Enlace de internet exclusivo y simétrico para empresas con IP pública fija, SLA de 99.85% y soporte técnico 24/7."},
        "elements": els,
    }


# ================================================================== FIBRA ÓPTICA
def p_fibra():
    faq = [
        ("¿Por qué la fibra óptica es ideal para mi empresa?", "Porque ofrece las velocidades más altas, latencia ultra baja y gran estabilidad: es inmune a interferencias electromagnéticas y tormentas eléctricas, y escala fácilmente conforme crece tu negocio."),
        ("¿Tienen fibra óptica en mi zona?", "Contamos con cobertura de fibra en las principales zonas comerciales e industriales. Si tu ubicación aún no tiene fibra, te ofrecemos un enlace por microondas con características empresariales mientras llega la red."),
        ("¿La fibra óptica es más segura?", "Sí. Las señales de luz que viajan por la fibra son muy difíciles de interceptar, lo que protege la información confidencial de tu empresa."),
        ("¿Cuánto tarda la instalación de fibra óptica?", "Depende de la factibilidad de red en tu ubicación. En zonas con infraestructura disponible instalamos en pocos días y te mantenemos informado en cada etapa."),
    ]
    feats = [
        ("fas fa-rocket", "Velocidad y ancho de banda", "Maneja grandes volúmenes de datos, videoconferencias en alta calidad y archivos pesados sin esperas."),
        ("fas fa-shield-alt", "Estabilidad y confiabilidad", "Inmune a interferencias externas y tormentas eléctricas: continuidad total en tu operación."),
        ("fas fa-lock", "Seguridad", "La luz es muy difícil de interceptar, lo que protege tus datos de accesos no autorizados."),
        ("fas fa-expand-arrows-alt", "Escalabilidad", "Crece tu ancho de banda conforme crece tu negocio sin cambiar la infraestructura."),
        ("fas fa-stopwatch", "Latencia ultra baja", "Respuesta inmediata para VoIP, escritorios remotos, ERP y aplicaciones en tiempo real."),
        ("fas fa-tools", "Instalación profesional", "Técnicos especializados instalan y certifican la fibra óptica en tus instalaciones."),
    ]
    uses = [
        "<strong>Cloud computing:</strong> acceso rápido y seguro a datos y aplicaciones en la nube.",
        "<strong>Videoconferencias:</strong> colaboración fluida entre equipos distribuidos geográficamente.",
        "<strong>Redes privadas virtuales (VPN):</strong> comunicaciones remotas seguras entre sucursales.",
        "<strong>Internet de las cosas (IoT):</strong> miles de sensores y dispositivos conectados en planta.",
        "<strong>Imagen profesional:</strong> una conexión de fibra transmite modernidad a clientes y socios.",
    ]
    els = service_page(
        "fibra-optica", "internet-por-fibra-optica-empresas.jpg", "Fibra óptica", "Internet por fibra óptica",
        "Internet por fibra óptica para empresas: la <em>espina dorsal</em> de tu negocio",
        "Soluciones de fibra óptica de alta densidad, escalables y con latencia ultra baja para empresas que necesitan la máxima velocidad y confiabilidad.",
        ["Latencia ultra baja", "Alta densidad", "Simétrico", "Escalable"],
        "Fibra óptica empresarial", "Ventajas inigualables para optimizar tu <em>competitividad</em>",
        "<p>La <strong>fibra óptica</strong> ofrece una serie de ventajas inigualables para las empresas que buscan optimizar sus operaciones. Proporciona velocidades mucho más altas y un ancho de banda superior frente a otras tecnologías, con una estabilidad que mantiene la continuidad de tu negocio.</p><p>En Level Wireless diseñamos <strong>planes de fibra óptica a medida</strong> según el tamaño y los requerimientos de tu empresa, con instalación profesional y soporte técnico 24/7.</p>",
        "internet-por-fibra-optica-empresas.jpg",
        ["Planes de fibra óptica a la medida de tu empresa", "Mayor productividad y mejor toma de decisiones", "Reducción de costos a largo plazo", "Soporte técnico 24/7 altamente capacitado"],
        "¿Por qué la fibra óptica es <em>ideal</em> para tu empresa?", feats,
        "Aplicaciones empresariales de la <em>fibra óptica</em>", uses, faq, side_img="centro-de-datos-internet-dedicado.jpg",
    )
    return {
        "group": "fibra-optica", "title": "Internet por fibra óptica empresarial",
        "rm_title": "Fibra Óptica para Empresas en Tijuana | Level Wireless",
        "rm_desc": "Internet por fibra óptica para empresas: alta velocidad, latencia ultra baja, conexión simétrica y escalable. Planes a la medida en Tijuana y México. ¡Cotiza!",
        "kw": "internet por fibra óptica para empresas,fibra óptica Tijuana,internet fibra óptica empresarial",
        "featured": "internet-por-fibra-optica-empresas.jpg", "faq": faq,
        "service": {"name": "Internet por fibra óptica empresarial", "type": "Internet por fibra óptica", "desc": "Conectividad empresarial por fibra óptica de alta densidad, simétrica, escalable y con latencia ultra baja."},
        "elements": els,
    }


# ================================================================== MICROONDAS
def p_microondas():
    faq = [
        ("¿Qué es un enlace por microondas?", "Es una conexión inalámbrica punto a punto entre antenas con línea de vista. Transporta internet empresarial de alta capacidad sin necesidad de tender cable hasta tu ubicación."),
        ("¿El internet por microondas es estable?", "Sí. Utilizamos equipos de grado carrier, frecuencias licenciadas o de alto desempeño y diseño de enlace profesional, lo que permite ofrecer internet dedicado con SLA de 99.85%."),
        ("¿La lluvia afecta el enlace por microondas?", "Nuestros enlaces se calculan con márgenes de desvanecimiento para las condiciones climáticas de la región, de modo que la lluvia no compromete la disponibilidad del servicio."),
        ("¿Puedo usar microondas como respaldo de mi fibra?", "Sí. Es una de las mejores opciones de redundancia, porque sigue una ruta física distinta a la de la fibra óptica y conmuta automáticamente ante una falla."),
    ]
    feats = [
        ("fas fa-bolt", "Instalación en días", "Sin obra civil ni permisos de canalización: tu enlace opera en 24 a 72 horas."),
        ("fas fa-broadcast-tower", "Punto a punto", "Enlaces dedicados entre torres con línea de vista y capacidad empresarial."),
        ("fas fa-exchange-alt", "Simétrico y dedicado", "Misma velocidad de subida y bajada, sin compartir ancho de banda."),
        ("fas fa-industry", "Ideal en zonas industriales", "Llega a parques industriales, bodegas y predios donde aún no hay fibra óptica."),
        ("fas fa-random", "Redundancia perfecta", "Ruta física independiente para respaldar tu enlace principal de fibra."),
        ("fas fa-satellite-dish", "Equipos de grado carrier", "Radios de alto desempeño, monitoreados 24/7 por nuestro centro de operaciones."),
    ]
    uses = [
        "<strong>Parques industriales:</strong> conectividad inmediata para plantas recién instaladas.",
        "<strong>Bodegas y centros de distribución:</strong> internet estable en zonas periféricas.",
        "<strong>Interconexión de sucursales:</strong> une edificios de tu empresa en una misma red privada.",
        "<strong>Enlace de respaldo:</strong> continuidad de negocio ante cortes de fibra.",
        "<strong>Obras y proyectos temporales:</strong> conectividad rápida mientras dura la operación.",
    ]
    els = service_page(
        "microondas", "enlace-por-microondas-torre-tijuana.jpg", "Enlace por microondas", "Señal por microondas",
        "Internet por microondas: la alternativa <em>perfecta</em> donde no llega la fibra",
        "Impulsa tu empresa con enlaces punto a punto por microondas: internet dedicado, simétrico y de alta disponibilidad instalado en días, no en meses.",
        ["Punto a punto", "Instalación 24-72 h", "Simétrico", "Ideal como respaldo"],
        "Conectividad por microondas", "Internet empresarial de alta disponibilidad <em>sin cables</em>",
        "<p>Los <strong>enlaces por microondas</strong> de Level Wireless llevan internet empresarial a ubicaciones donde la fibra óptica aún no está disponible o tardaría meses en llegar. Mediante radios de grado carrier y un diseño de enlace profesional, entregamos un servicio <strong>dedicado y simétrico</strong> con la misma garantía de disponibilidad que una red cableada.</p><p>Es la solución preferida por parques industriales, bodegas y empresas que necesitan una ruta de respaldo independiente para su enlace principal.</p>",
        "enlace-por-microondas-torre-tijuana.jpg",
        ["Sin obra civil ni permisos de canalización", "Diseño de enlace con línea de vista profesional", "Monitoreo y soporte técnico 24/7", "SLA de 99.85% por escrito"],
        "Ventajas de los <em>enlaces por microondas</em>", feats,
        "¿Cuándo elegir <em>microondas</em>?", uses, faq, side_img="conectividad-parques-industriales-tijuana.jpg",
    )
    return {
        "group": "microondas", "title": "Enlaces por microondas",
        "rm_title": "Internet por Microondas para Empresas | Enlaces Punto a Punto",
        "rm_desc": "Enlaces por microondas punto a punto: internet dedicado y simétrico donde no llega la fibra. Instalación en 24-72 h, SLA 99.85% y soporte 24/7. ¡Cotiza!",
        "kw": "internet por microondas,enlace punto a punto,señal de internet por microondas,internet para parques industriales",
        "featured": "enlace-por-microondas-torre-tijuana.jpg", "faq": faq,
        "service": {"name": "Enlaces por microondas", "type": "Internet por microondas punto a punto", "desc": "Internet empresarial dedicado y simétrico mediante enlaces de microondas punto a punto con instalación en 24 a 72 horas."},
        "elements": els,
    }


# ================================================================== SATELITAL
def p_satelital():
    faq = [
        ("¿El internet satelital sirve para empresas?", "Sí. La nueva generación de satélites de órbita baja ofrece alta velocidad y baja latencia, suficiente para videollamadas, nube y telefonía IP en sitios remotos."),
        ("¿Dónde funciona el internet satelital?", "Prácticamente en cualquier punto de la República Mexicana con vista despejada al cielo: ranchos, minas, obras, carreteras, zonas costeras y rurales."),
        ("¿Puedo usar el internet satelital como respaldo?", "Sí. Es un respaldo ideal porque no depende de la infraestructura terrestre: si falla la fibra o el enlace de microondas, tu empresa sigue conectada."),
        ("¿Incluye instalación y soporte?", "Sí. Nuestros técnicos instalan, orientan y configuran la antena, y nuestro soporte técnico 24/7 te acompaña durante toda la vida del servicio."),
    ]
    feats = [
        ("fas fa-satellite", "Tecnología de órbita baja", "La tecnología satelital más avanzada del mundo con alta velocidad y baja latencia."),
        ("fas fa-globe-americas", "Cobertura en todo México", "Conecta sitios remotos donde no existe infraestructura terrestre."),
        ("fas fa-life-ring", "Respaldo independiente", "Mantén tu operación en línea aunque falle la red terrestre."),
        ("fas fa-truck-moving", "Movilidad", "Ideal para obras, campamentos, eventos y operaciones temporales."),
        ("fas fa-cogs", "Instalación profesional", "Instalamos, orientamos y configuramos el equipo en tu sitio."),
        ("fas fa-headset", "Soporte 24/7", "Ingenieros disponibles a cualquier hora para resolver incidencias."),
    ]
    uses = [
        "<strong>Minería y energía:</strong> conectividad en sitios aislados y operaciones remotas.",
        "<strong>Agroindustria:</strong> ranchos, invernaderos y empacadoras fuera de la mancha urbana.",
        "<strong>Construcción:</strong> oficinas de obra conectadas desde el primer día.",
        "<strong>Turismo:</strong> hoteles y desarrollos en costa y zonas rurales.",
        "<strong>Continuidad de negocio:</strong> respaldo redundante para corporativos y centros de datos.",
    ]
    els = service_page(
        "satelital", "internet-satelital-empresarial-mexico.jpg", "Internet satelital", "Internet satelital empresarial",
        "Internet satelital empresarial con cobertura en <em>todo México</em>",
        "La tecnología satelital más avanzada del mundo: internet de alta velocidad y baja latencia para conectar tu empresa en cualquier lugar, incluso donde no llega ninguna otra red.",
        ["Baja latencia", "Cobertura nacional", "Respaldo redundante", "Movilidad"],
        "Conectividad desde el espacio", "Tu empresa conectada <em>en cualquier lugar</em>",
        "<p>El <strong>internet satelital empresarial</strong> de Level Wireless utiliza constelaciones de nueva generación para ofrecer alta velocidad y baja latencia en sitios remotos de la República Mexicana. Es la solución para operaciones donde no hay fibra óptica ni línea de vista para microondas.</p><p>También es el <strong>respaldo perfecto</strong> para tu enlace principal: al no depender de la infraestructura terrestre, mantiene tu operación en línea ante cualquier eventualidad.</p>",
        "internet-satelital-empresarial-mexico.jpg",
        ["Alta velocidad y baja latencia", "Instalación y configuración profesional", "Ideal como enlace principal o de respaldo", "Soporte técnico 24/7"],
        "Ventajas del <em>internet satelital</em> empresarial", feats,
        "Sectores que confían en el <em>internet satelital</em>", uses, faq, side_img="soporte-tecnico-24-7-centro-de-monitoreo.jpg",
    )
    return {
        "group": "satelital", "title": "Internet satelital empresarial",
        "rm_title": "Internet Satelital Empresarial en México | Level Wireless",
        "rm_desc": "Internet satelital para empresas con alta velocidad y baja latencia en cualquier punto de México. Ideal para sitios remotos y como respaldo. ¡Cotiza hoy!",
        "kw": "internet satelital empresarial,internet satelital para empresas,internet en zonas remotas",
        "featured": "internet-satelital-empresarial-mexico.jpg", "faq": faq,
        "service": {"name": "Internet satelital empresarial", "type": "Internet satelital", "desc": "Internet satelital de alta velocidad y baja latencia para empresas en sitios remotos y como respaldo redundante en México."},
        "elements": els,
    }


# ================================================================== TELEFONÍA IP
def p_telefonia():
    faq = [
        ("¿Qué es una troncal SIP?", "Es una línea telefónica virtual que viaja por internet mediante el protocolo SIP. Sustituye a las líneas analógicas tradicionales y permite manejar múltiples llamadas simultáneas con tu conmutador IP."),
        ("¿Puedo conservar mis números telefónicos actuales?", "Sí. Realizamos la portabilidad de tus números para que tus clientes te sigan llamando al mismo número, ahora con todas las ventajas de la telefonía IP."),
        ("¿Necesito comprar un conmutador?", "No necesariamente. Podemos integrar nuestras troncales SIP con tu conmutador IP actual o entregarte un conmutador virtual en la nube con extensiones, IVR y grabación de llamadas."),
        ("¿Cuánto puedo ahorrar con telefonía IP?", "Las empresas suelen reducir de forma importante su gasto en llamadas de larga distancia y mantenimiento de equipo. Un asesor te prepara un comparativo con tu facturación actual sin costo."),
        ("¿La calidad de voz es buena?", "Sí. Al combinar la telefonía IP con nuestro internet dedicado priorizamos el tráfico de voz (QoS) para llamadas claras, sin cortes ni eco."),
    ]
    feats = [
        ("fas fa-phone-volume", "Troncales SIP", "Múltiples llamadas simultáneas sobre tu internet dedicado, con calidad HD."),
        ("fas fa-cloud", "Conmutador en la nube", "Extensiones, IVR, colas, buzón de voz y grabación sin equipos costosos en sitio."),
        ("fas fa-hashtag", "Números locales y portabilidad", "Conserva tus números o agrega números locales de distintas ciudades."),
        ("fas fa-mobile-alt", "Movilidad", "Atiende llamadas desde tu escritorio, laptop o smartphone, estés donde estés."),
        ("fas fa-piggy-bank", "Ahorro en comunicaciones", "Reduce tus costos de larga distancia y mantenimiento de líneas tradicionales."),
        ("fas fa-sliders-h", "Calidad garantizada (QoS)", "Priorizamos la voz en tu enlace para llamadas claras y sin cortes."),
    ]
    uses = [
        "<strong>Centros de contacto:</strong> colas de atención, grabación y reportes en tiempo real.",
        "<strong>Empresas con sucursales:</strong> extensiones entre oficinas sin costo de llamada.",
        "<strong>Trabajo híbrido:</strong> tu equipo conserva su extensión desde casa o en campo.",
        "<strong>Atención a clientes:</strong> menú de bienvenida (IVR) y desvío inteligente de llamadas.",
        "<strong>Maquiladoras:</strong> comunicación económica con corporativos en Estados Unidos.",
    ]
    els = service_page(
        "telefonia-ip", "telefonia-ip-sip-oficina-empresarial.jpg", "Telefonía IP", "SIP · Telefonía IP",
        "Telefonía IP para empresas: la <em>evolución</em> de tus comunicaciones",
        "Aumenta la productividad de tu equipo con troncales SIP, conmutador en la nube y números locales. Integra voz e internet dedicado con un solo proveedor.",
        ["Troncales SIP", "Conmutador virtual", "Portabilidad", "Internet + Voz"],
        "Telefonía IP (SIP)", "Comunicaciones empresariales <em>más inteligentes</em> y económicas",
        "<p>La <strong>telefonía IP</strong> transforma la manera en que tu empresa se comunica. Con las <strong>troncales SIP</strong> de Level Wireless, tus llamadas viajan sobre tu enlace de internet dedicado con calidad HD, priorización de voz y la flexibilidad de crecer o reducir líneas al instante.</p><p>Elige nuestro plan <strong>Telefonía IP + Internet</strong> y obtén conectividad y voz en una sola solución, una sola factura y un solo equipo de soporte técnico 24/7.</p>",
        "telefonia-ip-sip-oficina-empresarial.jpg",
        ["Calidad de voz HD con priorización QoS", "Portabilidad de tus números actuales", "Integración con tu conmutador IP o PBX en la nube", "Soporte técnico 24/7"],
        "Todo lo que incluye tu <em>telefonía IP</em>", feats,
        "Telefonía IP para cada <em>tipo de empresa</em>", uses, faq, side_img="atencion-a-clientes-soporte-tecnico.jpg",
    )
    return {
        "group": "telefonia-ip", "title": "Telefonía IP para empresas",
        "rm_title": "Telefonía IP y Troncales SIP para Empresas | Level Wireless",
        "rm_desc": "Telefonía IP para empresas: troncales SIP, conmutador en la nube, números locales y portabilidad. Ahorra en llamadas y une voz e internet. ¡Cotiza hoy!",
        "kw": "telefonía IP para empresas,troncal SIP,telefonía IP Tijuana,conmutador en la nube",
        "featured": "telefonia-ip-sip-oficina-empresarial.jpg", "faq": faq,
        "service": {"name": "Telefonía IP para empresas", "type": "Telefonía IP y troncales SIP", "desc": "Troncales SIP, conmutador virtual en la nube, números locales y portabilidad numérica para empresas en México."},
        "elements": els,
    }


# ================================================================== SOLUCIONES (redes, wifi, video, cloud)
def p_soluciones():
    faq = [
        ("¿Instalan cableado estructurado?", "Sí. Diseñamos e instalamos cableado estructurado categoría 6 y 6A, fibra interna, racks y gabinetes, con certificación y documentación de cada nodo."),
        ("¿Qué es Smart Wi-Fi?", "Es una red inalámbrica empresarial administrada en la nube: cobertura total, roaming entre puntos de acceso, red de invitados con portal cautivo y analítica de uso."),
        ("¿Pueden monitorear mis cámaras de forma remota?", "Sí. Nuestras soluciones de videovigilancia IP permiten ver tus cámaras en vivo y consultar grabaciones desde tu computadora o smartphone, de forma segura."),
        ("¿Qué es Cloud Enlace?", "Es un servicio de conectividad privada hacia tus aplicaciones en la nube o centros de datos, con mayor seguridad y desempeño que una conexión por internet pública."),
    ]
    feats = [
        ("fas fa-project-diagram", "Redes empresariales", "Diseño LAN/WAN, switches administrables, VLAN, firewall y segmentación segura."),
        ("fas fa-wifi", "Smart Wi-Fi", "Cobertura total, red de invitados, portal cautivo y administración en la nube."),
        ("fas fa-video", "Videovigilancia IP", "Cámaras de alta definición, grabación y monitoreo remoto las 24 horas."),
        ("fas fa-cloud", "Cloud Enlace", "Conexión privada y segura a la nube y a centros de datos."),
        ("fas fa-random", "Alta disponibilidad", "Doble enlace con conmutación automática para continuidad de negocio."),
        ("fas fa-network-wired", "Cableado estructurado", "Instalación certificada categoría 6/6A y fibra interna con documentación."),
    ]
    uses = [
        "<strong>Oficinas corporativas:</strong> red cableada e inalámbrica de alto desempeño.",
        "<strong>Plantas industriales:</strong> Wi-Fi en naves, cámaras perimetrales y redes segmentadas.",
        "<strong>Hoteles y restaurantes:</strong> Wi-Fi para huéspedes con portal de marca.",
        "<strong>Comercios y cadenas:</strong> videovigilancia centralizada de todas las sucursales.",
        "<strong>Escuelas y universidades:</strong> cobertura total en aulas y áreas comunes.",
    ]
    els = service_page(
        "soluciones", "videovigilancia-ip-empresas-tijuana.jpg", "Soluciones empresariales", "Servicios adicionales",
        "Redes, Smart Wi-Fi y videovigilancia para <em>empresas</em>",
        "Completa tu ecosistema digital con redes empresariales, Smart Wi-Fi, videovigilancia IP y Cloud Enlace. Diseñamos, instalamos y administramos tu infraestructura.",
        ["Redes LAN/WAN", "Smart Wi-Fi", "Videovigilancia", "Cloud Enlace"],
        "Soluciones de valor", "Infraestructura tecnológica <em>llave en mano</em>",
        "<p>Más allá del internet, en Level Wireless diseñamos la <strong>infraestructura completa</strong> que tu empresa necesita para operar con eficiencia y seguridad: desde el cableado estructurado y los switches hasta la red Wi-Fi, las cámaras de seguridad y la conexión privada a la nube.</p><p>Un solo proveedor, un solo punto de soporte y la tranquilidad de que todo tu ecosistema digital trabaja en armonía.</p>",
        "instalacion-de-redes-cableado-estructurado.jpg",
        ["Diagnóstico y diseño de red sin costo", "Instalación certificada y documentada", "Administración y monitoreo remoto", "Soporte técnico 24/7"],
        "Soluciones para una empresa <em>100% conectada</em>", feats,
        "Proyectos que <em>hacemos realidad</em>", uses, faq, side_img="videovigilancia-ip-empresas-tijuana.jpg",
    )
    return {
        "group": "soluciones", "title": "Soluciones empresariales",
        "rm_title": "Redes, Smart Wi-Fi y Videovigilancia | Level Wireless",
        "rm_desc": "Redes empresariales, cableado estructurado, Smart Wi-Fi, videovigilancia IP y Cloud Enlace en Tijuana y México. Diseño, instalación y soporte 24/7.",
        "kw": "redes empresariales,videovigilancia Tijuana,smart wifi empresarial,cableado estructurado Tijuana",
        "featured": "videovigilancia-ip-empresas-tijuana.jpg", "faq": faq,
        "service": {"name": "Redes, Smart Wi-Fi y videovigilancia", "type": "Soluciones de redes empresariales", "desc": "Diseño e instalación de redes empresariales, cableado estructurado, Smart Wi-Fi, videovigilancia IP y conectividad privada a la nube."},
        "elements": els,
    }


# ================================================================== BENEFICIOS
def p_beneficios():
    faq = [
        ("¿Qué es un SLA y qué cubre el de Level Wireless?", "El SLA (acuerdo de nivel de servicio) es el compromiso por escrito de disponibilidad de tu enlace. En Level Wireless garantizamos un 99.85% de disponibilidad para nuestros servicios de internet dedicado."),
        ("¿La instalación tiene costo?", "La instalación es gratuita en la mayoría de nuestros planes y se realiza en un plazo de 24 a 72 horas tras confirmar la factibilidad."),
        ("¿Cómo funciona la prueba gratuita?", "Instalamos un enlace de prueba en tus instalaciones durante un periodo acordado para que evalúes velocidad, latencia y estabilidad sin ningún compromiso."),
        ("¿Por qué no manejan contratos forzosos?", "Porque confiamos en la calidad de nuestro servicio. Queremos que te quedes por los resultados, no por una penalización."),
    ]
    els = [
        page_hero("soporte-tecnico-24-7-centro-de-monitoreo.jpg", "Beneficios", "Ventajas exclusivas",
                  "Descubre las ventajas de estar conectado con Level Wireless",
                  "Queremos ofrecerte mucho más que un servicio de telecomunicaciones: una experiencia de conexión completa y satisfactoria, con beneficios exclusivos para que aproveches al máximo tu enlace.",
                  chips=["Prueba gratis", "Instalación 24-72 h", "SLA 99.85%", "Sin contratos forzosos"]),
        con(
            section_head("Beneficios exclusivos", "Diseñados para que tu empresa <em>gane</em> desde el primer día"),
            benefits_grid(BENEFITS + [
                ("fas fa-phone-volume", "SIP · Telefonía IP", "Integra voz e internet con el mismo proveedor y reduce tus costos de comunicación."),
                ("fas fa-user-tie", "Ejecutivo asignado", "Un asesor que conoce tu cuenta y te acompaña en cada requerimiento."),
                ("fas fa-chart-line", "Escalabilidad inmediata", "Aumenta tu ancho de banda cuando tu empresa lo necesite."),
                ("fas fa-file-invoice-dollar", "Facturación clara", "Una sola factura, precios transparentes y sin cargos ocultos."),
            ]),
            cls="lvw-section lvw-section--glow", gap=50,
        ),
        con(
            con(
                con(kicker("Garantía de servicio"),
                    heading("Un SLA de <em>99.85%</em> por escrito", "h2"),
                    text("<p>Tu operación no puede depender de la suerte. Por eso respaldamos nuestros servicios de internet dedicado con un <strong>acuerdo de nivel de servicio (SLA) de 99.85%</strong>, monitoreo proactivo de cada enlace y un equipo de soporte técnico disponible las 24 horas, los 365 días del año.</p>", "lvw-lead"),
                    icon_list(["Monitoreo de tu enlace en tiempo real", "Tiempos de respuesta definidos por contrato", "Escalamiento directo con ingeniería", "Reportes de disponibilidad para tu área de TI"]),
                    button("Quiero mi prueba gratis", COTIZAR),
                    width=55, gap=20, cls="lvw-reveal-left"),
                con(html("<div class='lvw-signal'><span></span><span></span><span></span><i></i></div>"),
                    heading("99.85%", "p", "lvw-title"), text("<p>Disponibilidad garantizada</p>", "lvw-center"),
                    cls="lvw-glass lvw-gradient-border", width=45, align="center", gap=14),
                row=True, gap=60, align="center",
            ),
            cls="lvw-section lvw-section--alt lvw-net",
        ),
        con(
            section_head("Comparativa", "Level Wireless vs. un <em>internet convencional</em>"),
            html(
                "<div class='lvw-table-wrap'><table class='lvw-table'><thead><tr><th>Característica</th><th>Level Wireless</th><th>Internet convencional</th></tr></thead><tbody>"
                "<tr><td>Ancho de banda</td><td class='yes'>Dedicado y garantizado</td><td>Compartido, baja en horas pico</td></tr>"
                "<tr><td>Velocidad de subida</td><td class='yes'>Simétrica (igual a la bajada)</td><td>Hasta 10 veces menor</td></tr>"
                "<tr><td>SLA de disponibilidad</td><td class='yes'>99.85% por escrito</td><td>Sin garantía</td></tr>"
                "<tr><td>Soporte técnico</td><td class='yes'>24/7 con ingenieros</td><td>Horario limitado, call center</td></tr>"
                "<tr><td>Instalación</td><td class='yes'>Gratuita en 24 a 72 h</td><td>Semanas de espera</td></tr>"
                "<tr><td>Contrato</td><td class='yes'>Sin plazos forzosos</td><td>Permanencia obligatoria</td></tr>"
                "</tbody></table></div>", "lvw-reveal-3d"),
            cls="lvw-section", gap=40,
        ),
        faq_section(faq, light=True),
        cta_band(),
    ]
    return {
        "group": "beneficios", "title": "Beneficios",
        "rm_title": "Prueba Gratis, SLA 99.85% y Soporte 24/7 | Level Wireless",
        "rm_desc": "Prueba gratis, instalación en 24-72 h, soporte técnico 24/7, sin contratos forzosos y SLA de 99.85%. Descubre por qué las empresas eligen Level Wireless.",
        "kw": "internet empresarial con SLA,internet sin contrato forzoso,soporte técnico 24/7 internet",
        "featured": "soporte-tecnico-24-7-centro-de-monitoreo.jpg", "faq": faq, "elements": els,
    }


# ================================================================== COBERTURA
def p_cobertura():
    states = ["Baja California", "Baja California Sur", "Sonora", "Chihuahua", "Coahuila", "Nuevo León", "Tamaulipas", "Sinaloa",
              "Durango", "Jalisco", "Aguascalientes", "Guanajuato", "Querétaro", "San Luis Potosí", "Estado de México", "Ciudad de México",
              "Puebla", "Veracruz", "Yucatán", "Quintana Roo", "y el resto de la República"]
    bc = ["Tijuana", "Mexicali", "Ensenada", "Tecate", "Playas de Rosarito", "San Quintín"]
    cities = "".join("<span class='is-hq'>%s</span>" % c if c == "Tijuana" else "<span>%s</span>" % c for c in bc)
    sts = "".join("<span>%s</span>" % s for s in states)
    faq = [
        ("¿Tienen cobertura en mi ciudad?", "Contamos con cobertura en toda la República Mexicana combinando fibra óptica, enlaces por microondas e internet satelital. Escríbenos tu dirección y te confirmamos la factibilidad en menos de 24 horas hábiles."),
        ("¿Pueden conectar todas mis sucursales?", "Sí. Interconectamos oficinas, plantas y puntos de venta en distintos estados con enlaces dedicados y redes privadas administradas desde un solo punto."),
        ("¿Dónde están sus oficinas?", "Nuestras oficinas centrales están en Blvd. Gustavo Díaz Ordaz 12415, Int. 4M-6ª, Fracc. El Paraíso, Tijuana, Baja California."),
    ]
    els = [
        page_hero("internet-satelital-empresarial-mexico.jpg", "Cobertura", "Cobertura nacional de alta velocidad",
                  "Internet empresarial con cobertura en <em>toda la República Mexicana</em>",
                  "Desde Tijuana, Baja California, conectamos empresas en todo México con fibra óptica, enlaces por microondas e internet satelital. Consulta la factibilidad en tu ubicación sin costo.",
                  chips=["Tijuana", "Baja California", "Todo México"]),
        con(
            con(
                con(kicker("Baja California"), heading("Internet empresarial en <em>Tijuana</em> y todo el estado", "h2"),
                    text("<p>Tijuana es nuestra casa. Conocemos sus parques industriales, corredores comerciales y zonas de crecimiento, y contamos con infraestructura propia de <strong>fibra óptica y microondas</strong> para conectar maquiladoras, corporativos, hospitales, escuelas y comercios en toda Baja California.</p>", "lvw-lead"),
                    html("<div class='lvw-coverage'>%s</div>" % cities, "lvw-stagger"),
                    width=55, gap=20, cls="lvw-reveal-left"),
                con(image("conectividad-parques-industriales-tijuana.jpg", "lvw-img lvw-mask-reveal"), width=45, cls="lvw-reveal-right"),
                row=True, gap=60, align="center",
            ),
            cls="lvw-section lvw-section--glow",
        ),
        con(
            section_head("Cobertura nacional", "Conectamos empresas en <em>todo México</em>",
                         "Con tecnologías complementarias llevamos internet dedicado a cualquier estado del país. Estos son algunos de los estados donde atendemos proyectos empresariales:"),
            html("<div class='lvw-coverage'>%s</div>" % sts, "lvw-stagger"),
            cls="lvw-section lvw-section--alt lvw-net", gap=40,
        ),
        con(
            section_head("Tecnologías", "La red correcta para <em>cada ubicación</em>"),
            con(
                con(icon_box("fas fa-network-wired", "Fibra óptica", "Zonas urbanas, corredores comerciales y corporativos con máxima capacidad.", url=U("fibra-optica")), width=33),
                con(icon_box("fas fa-broadcast-tower", "Microondas", "Parques industriales, bodegas y sitios sin fibra, instalados en días.", url=U("microondas")), width=33),
                con(icon_box("fas fa-satellite", "Satelital", "Sitios remotos y respaldo redundante en cualquier punto del país.", url=U("satelital")), width=33),
                row=True, gap=22, cls="lvw-stagger",
            ),
            cls="lvw-section", gap=50,
        ),
        faq_section(faq, "Preguntas sobre cobertura"),
        contact_block("Consulta la cobertura en tu ubicación", "Factibilidad sin costo"),
    ]
    return {
        "group": "cobertura", "title": "Cobertura nacional",
        "rm_title": "Cobertura de Internet Empresarial en México | Level Wireless",
        "rm_desc": "Internet empresarial en Tijuana, Baja California y toda la República Mexicana con fibra óptica, microondas y satelital. Consulta tu factibilidad sin costo.",
        "kw": "cobertura internet empresarial México,internet empresarial Baja California,internet para empresas en Tijuana",
        "featured": "conectividad-parques-industriales-tijuana.jpg", "faq": faq, "elements": els,
    }


# ================================================================== BLOG
def p_blog():
    els = [
        page_hero("internet-por-fibra-optica-empresas.jpg", "Blog", "Blog Level Wireless",
                  "Blog de conectividad empresarial",
                  "Guías prácticas, comparativas y tendencias sobre internet dedicado, fibra óptica, microondas, internet satelital y telefonía IP para tomar mejores decisiones de tecnología.",
                  ctas=[]),
        con(posts(9, pagination=True), cls="lvw-section"),
        cta_band("¿Tienes dudas sobre la conectividad de tu empresa?", "Habla con un ingeniero de Level Wireless y recibe un diagnóstico sin costo.", "Hablar con un asesor"),
    ]
    return {
        "group": "blog", "title": "Blog",
        "rm_title": "Blog de Internet Empresarial y Telefonía IP | Level Wireless",
        "rm_desc": "Guías y consejos sobre internet dedicado, fibra óptica, microondas, internet satelital y telefonía IP para empresas. Aprende a elegir el mejor plan.",
        "kw": "blog internet empresarial,consejos internet para empresas",
        "featured": "internet-por-fibra-optica-empresas.jpg", "elements": els,
    }


# ================================================================== CONTACTO
def p_contacto():
    els = [
        page_hero("atencion-a-clientes-soporte-tecnico.jpg", "Contacto", "Estamos para ayudarte",
                  "¿Tienes alguna pregunta o necesitas asistencia?",
                  "En Level Wireless nuestro equipo de atención al cliente está listo para ayudarte en cualquier parte de México. Cotiza, solicita una prueba gratuita o reporta una incidencia.",
                  ctas=[("Llamar: " + PHONE, TEL, ""), ("Escribir un correo", "mailto:" + EMAIL, "lvw-btn--ghost")]),
        contact_block("Cuéntanos qué necesita tu empresa", "Formulario de cotización"),
        con(
            con(
                con(kicker("Visítanos"), heading("Oficinas en <em>Tijuana</em>, B.C.", "h2"),
                    text("<p>%s</p><p><strong>Horario:</strong> lunes a viernes de 9:00 a 18:00 h.<br><strong>Soporte técnico:</strong> 24 horas, 365 días.</p>" % ADDRESS, "lvw-lead"),
                    con(button("Cómo llegar", "https://www.google.com/maps/search/?api=1&query=Blvd.+Gustavo+Diaz+Ordaz+12415+El+Paraiso+Tijuana", external=True),
                        button("WhatsApp", WA, "lvw-btn--wa", external=True),
                        row=True, gap=14, extra={"flex_direction_mobile": "row", "flex_wrap": "wrap"}),
                    width=40, gap=20, cls="lvw-reveal-left"),
                con(shortcode("[lvw_mapa_oficinas]"), width=60, cls="lvw-reveal-right"),
                row=True, gap=50, align="center",
            ),
            cls="lvw-section lvw-section--alt", anchor="ubicacion",
        ),
    ]
    return {
        "group": "contacto", "title": "Contacto",
        "rm_title": "Contacto y Cotización de Internet Empresarial | Level Wireless",
        "rm_desc": "Cotiza internet dedicado, fibra óptica o telefonía IP para tu empresa. Llámanos al +52 (664) 641 0640 o escríbenos a info@levelwireless.mx. Respuesta en 24 h.",
        "kw": "cotizar internet empresarial,contratar internet para empresas,Level Wireless contacto",
        "featured": "atencion-a-clientes-soporte-tecnico.jpg", "elements": els,
    }


# ================================================================== AVISO DE PRIVACIDAD
def p_privacidad():
    body = (
        "<p><strong>Level Wireless</strong>, con domicilio en %s, es responsable del tratamiento de tus datos personales conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP).</p>"
        "<h2>Datos que recabamos</h2><p>Nombre, empresa, correo electrónico, teléfono, ubicación del servicio y la información que nos proporciones en formularios, llamadas o correos.</p>"
        "<h2>Finalidades</h2><p>Primarias: atender solicitudes de cotización, realizar estudios de factibilidad, prestar y facturar los servicios contratados y brindar soporte técnico. Secundarias: enviarte información comercial y encuestas de calidad. Puedes oponerte a las finalidades secundarias escribiendo a %s.</p>"
        "<h2>Transferencias</h2><p>No transferimos tus datos a terceros sin tu consentimiento, salvo las excepciones previstas en el artículo 37 de la LFPDPPP o por requerimiento de autoridad competente.</p>"
        "<h2>Derechos ARCO</h2><p>Puedes ejercer tus derechos de acceso, rectificación, cancelación y oposición, así como revocar tu consentimiento, enviando una solicitud a %s con tu nombre, medio de contacto y descripción clara de lo que solicitas. Responderemos en los plazos que marca la ley.</p>"
        "<h2>Cookies</h2><p>Este sitio utiliza cookies y tecnologías similares para mejorar tu experiencia y analizar el uso del sitio. Puedes deshabilitarlas desde la configuración de tu navegador.</p>"
        "<h2>Cambios al aviso</h2><p>Cualquier modificación a este aviso de privacidad se publicará en esta misma página.</p><p><em>Última actualización: diciembre de 2026.</em></p>"
    ) % (ADDRESS, EMAIL, EMAIL)
    els = [
        page_hero("centro-de-datos-internet-dedicado.jpg", "Aviso de privacidad", "Legal", "Aviso de privacidad",
                  "Conoce cómo protegemos y tratamos tus datos personales.", ctas=[]),
        con(con(text(body), cls="lvw-glass", gap=10), cls="lvw-section", extra={"boxed_width": {"unit": "px", "size": 880}}),
    ]
    return {
        "group": "privacidad", "title": "Aviso de privacidad",
        "rm_title": "Aviso de Privacidad | Level Wireless",
        "rm_desc": "Aviso de privacidad de Level Wireless: cómo recabamos, usamos y protegemos tus datos personales conforme a la LFPDPPP y cómo ejercer tus derechos ARCO.",
        "kw": "", "featured": "", "elements": els,
    }


PAGES = [p_home, p_empresa, p_servicios, p_dedicado, p_fibra, p_microondas, p_satelital, p_telefonia,
         p_soluciones, p_beneficios, p_cobertura, p_blog, p_contacto, p_privacidad]
