# Estrategia SEO — Museo de Cera de Tijuana

Objetivo: posicionar al museo como **la atracción cultural y familiar de referencia en el Centro de Tijuana** para búsquedas locales (Tijuana / Baja California) y para turistas de San Diego y el sur de California, en español e inglés.

## 1. Investigación de palabras clave

### Español (México) — idioma predeterminado

| Intención | Keyword principal | Secundarias / long tail | Página destino |
|---|---|---|---|
| Marca | museo de cera tijuana | museo de cera de tijuana, museo de cera en tijuana | Inicio |
| Informativa local | horario museo de cera tijuana | precio museo de cera tijuana, cuánto cuesta el museo de cera de tijuana, cómo llegar al museo de cera tijuana | Visítanos (FAQ) |
| Turística | qué hacer en tijuana | lugares turísticos de tijuana, museos en tijuana, qué visitar en el centro de tijuana | Blog “10 razones” + Inicio |
| Familia | actividades para niños en tijuana | plan en familia tijuana, lugares para ir con niños en tijuana | Blog “Plan en familia” |
| Educativa | visitas escolares tijuana | excursiones escolares tijuana, museo para escuelas tijuana | Grupos y Escuelas |
| Temática | figuras de cera | héroes de méxico figuras de cera, mazmorra del terror, cómo se hace una figura de cera | Salas + Blog |
| Historia | historia museo de cera tijuana | museo de cera tijuana 1993 | Historia + Blog |

### English — /en/

| Intent | Primary keyword | Secondary / long tail | Landing page |
|---|---|---|---|
| Brand | tijuana wax museum | wax museum tijuana mexico | Home |
| Local info | tijuana wax museum hours | tijuana wax museum tickets, how to get to tijuana wax museum | Visit (FAQ) |
| Tourism | things to do in tijuana | tijuana attractions, downtown tijuana, what to do in tijuana from san diego | Blog “10 reasons” + Home |
| Family | things to do with kids in tijuana | family activities tijuana | Blog “Family day” |
| Groups | school field trips tijuana | group tours tijuana | Groups & Schools |
| Thematic | wax figures | horror dungeon, how is a wax figure made | Exhibits + Blog |

## 2. Arquitectura y URLs

```
/                          Inicio                        /en/                        Home
/historia/                 Historia                      /en/history/                History
/salas/                    Salas (#prehispanica …)       /en/exhibits/               Exhibits
/galeria/                  Galería                       /en/gallery/                Gallery
/visita/                   Horarios, tarifas, FAQ        /en/visit/                  Visit
/grupos-y-escuelas/        Grupos y escuelas             /en/groups-and-schools/     Groups & Schools
/blog/                     Blog                          /en/wax-museum-blog/        Blog
/contacto/                 Contacto                      /en/contact/                Contact
/aviso-de-privacidad/      Aviso de privacidad           /en/privacy-policy/         Privacy policy
/{articulo}/               Entradas ES                   /en/{article}/              Posts EN
```

- **Hreflang** ES/EN + `x-default` los genera Polylang automáticamente (las traducciones quedan enlazadas por la herramienta de configuración).
- **Contenido pilar** (Rank Math “Pillar content”): Inicio y Salas. Todas las entradas del blog enlazan a Salas, Visítanos y Grupos (enlazado interno).
- Anclas de sección (`#prehispanica`, `#tarifas`, `#como-llegar`, `#faq`) usadas en menú y blog para sitelinks.

## 3. On-page (cargado en el XML para Rank Math)

Cada página y entrada trae: **SEO title** (≤ 65 caracteres), **meta description** (≤ 160), **focus keywords** (principal + secundarias), robots `index`, título/descripción Open Graph. Revisa `seo/mapa-seo.csv`.

- Un solo **H1** por página (en la portada es el primer título del slider: “Museo de Cera de Tijuana”).
- Jerarquía H2/H3 con keywords naturales.
- **ALT de imágenes** descriptivos y con keyword (los asigna la configuración en un clic).
- Imagen **Open Graph** 1200×630 (`og-museo-de-cera-tijuana.jpg`).

## 4. Datos estructurados (schema.org)

- **Museum + TouristAttraction** (tema → `inc/seo.php`): nombre, nombres alternos ES/EN, dirección, geo, teléfono, email, año de fundación (1993), horario, mapa, idiomas, tipo de turista. Se inyecta en el grafo de Rank Math.
- **LocalBusiness / Organization** (Rank Math SEO Local, configurado automáticamente con tipo *Museum*).
- **FAQPage** en Visítanos (6 preguntas) → candidato a resultados enriquecidos.
- **BlogPosting** en entradas (Rank Math).
- **BreadcrumbList** (Rank Math breadcrumbs activados).

## 5. SEO local (prioridad #1)

1. **Google Business Profile**: categoría principal *Museo de cera*; secundarias *Atracción turística*, *Museo*. Mismo NAP que el sitio: *Museo de Cera de Tijuana · Calle 1ª (Artículo 123) #8281, esq. Av. Madero, Zona Centro, 22000 Tijuana, B.C. · (664) 688 2478*. Sube fotos reales cada mes, publica posts semanales y responde todas las reseñas.
2. **Consistencia NAP** en TripAdvisor, Facebook, Yelp, Foursquare, Apple Maps, Bing Places, Waze y directorios turísticos (Zona Turística, Programa Destinos México, Secretaría de Turismo de B.C., COTUCO Tijuana).
3. Página **Visítanos** con mapa, cómo llegar desde San Diego y FAQ: responde las búsquedas “cerca de mí”.
4. Pide reseñas con un QR en la salida del museo (Google y TripAdvisor).

## 6. Rendimiento (Core Web Vitals)

- Swiper incluido localmente (sin CDN), fuentes con `preconnect` y `display=swap`, precarga de la imagen principal del hero, emojis de WP deshabilitados.
- Recomendado: plugin de caché (LiteSpeed Cache o WP Rocket), conversión a **WebP/AVIF**, CDN y lazy-load (nativo).
- Sube las imágenes del hero en 2400×1200 comprimidas (< 350 KB).

## 7. Plan de contenidos (blog, 2 entradas/mes por idioma)

Publicadas (ES/EN): Qué hacer en Tijuana · Historia del museo · Cómo se hace una figura de cera · La Mazmorra del Terror · Plan en familia en el Centro.

Siguientes ideas:
1. Moctezuma: el último gran tlatoani (y cómo luce en cera)
2. Las misiones de Baja California explicadas para niños
3. Héroes de la Independencia: guía para tareas escolares
4. Halloween y Día de Muertos en Tijuana: plan de miedo
5. Pedro Infante y Cantinflas: la época de oro del cine mexicano
6. Cómo cruzar de San Diego a Tijuana para un día de museos
7. 15 lugares turísticos del Centro de Tijuana
8. Museos en Tijuana: guía completa
9. Visitas escolares: actividades antes y después del museo
10. Las mejores poses para tus fotos en el museo de cera

## 8. Medición

- Google Search Console + Rank Math Analytics (posiciones, CTR, keywords).
- GA4 con eventos: clic en “Boletos”, “Cómo llegar”, teléfono, correo y envío de formularios (grupos y contacto).
- KPI trimestral: impresiones locales en Google Maps, llamadas, solicitudes de grupo, tráfico orgánico ES/EN.
