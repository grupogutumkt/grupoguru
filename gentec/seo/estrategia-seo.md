# Estrategia SEO: GENTEC México (gentec.mx)

## 1. Objetivo y público

- **Objetivo:** posicionar a GENTEC México como el distribuidor de referencia de equipos para gases medicinales, industriales, de alta pureza y criogénicos en México, y convertir visitas en **solicitudes de cotización** (formulario, WhatsApp y teléfono).
- **Público:**
  - ingenieros biomédicos y jefes de mantenimiento hospitalario;
  - instaladores de redes de gases medicinales;
  - gaseras y distribuidores;
  - plantas industriales (metalmecánica, soldadura, alimentos);
  - laboratorios y semiconductores;
  - usuarios de criogenia (LN₂, LO₂, GNL).
- **Mercado:** todo México, con foco local en **Tijuana y Baja California**. Versión en inglés para compradores de EE. UU. y la frontera (San Diego).

## 2. Arquitectura (silos)

```
/                                   ← equipos para gases medicinales e industriales
├── /catalogo/                      ← catálogo GENTEC
│   ├── /catalogo/gases-medicinales/        (11 categorías)
│   ├── /catalogo/gases-industriales/       (11 categorías)
│   ├── /catalogo/gases-especiales/         (7 categorías)
│   └── /catalogo/criogenia/                (4 categorías)
│        └── /catalogo/<línea>/<categoría>/ → enlaces a /producto/<slug>/
├── /servicios/                     ← instalación de gases medicinales
├── /nosotros/                      ← distribuidor autorizado Genstar
├── /blog/                          ← contenido informativo que enlaza a categorías
└── /contacto/                      ← cotización
```

- Cada **línea** y cada **categoría** es una página de taxonomía con:
  - H1;
  - texto de 60 a 120 palabras con la keyword;
  - beneficios en viñetas;
  - una rejilla de productos;
  - title y description de Rank Math propios.
- Cada **producto** enlaza a su categoría (breadcrumb) y a 4 productos relacionados.
- Cada **entrada del blog** enlaza a 2 o 3 categorías de su silo y a *Contacto*.
- Hay 590 URLs con SEO definido. El detalle está en `mapa-seo.csv`.

## 3. Keywords principales

| Silo | Keyword principal | Secundarias |
|---|---|---|
| Portada | equipos para gases medicinales | gentec méxico, reguladores industriales, manifold oxígeno, válvulas criogénicas |
| Gases Medicinales | equipos para gases medicinales | flujómetro para oxígeno medicinal, tomas para gases medicinales, cajas de seccionamiento, regulador de oxígeno medicinal, reguladores de succión, adaptadores DISS |
| Gases Industriales | equipos para gases industriales | reguladores industriales, equipo de oxicorte, antorchas de corte, puntas de corte, arrestaflamas, manguera cuata |
| Gases Especiales | reguladores de alta pureza | paneles de gas, manifold para gases especiales, manómetros de alta pureza, conexiones CGA |
| Criogenia | válvulas criogénicas | reguladores criogénicos, manómetros criogénicos, válvula de alivio criogénica, receptáculo GNL |
| Servicios | instalación de gases medicinales | instalación manifold oxígeno, mantenimiento gases medicinales, NOM-016-SSA3 |
| Local | gentec tijuana | equipos para gases Tijuana, distribuidor genstar méxico |
| Inglés | medical gas equipment | industrial gas regulators, high purity regulators, cryogenic valves, oxygen manifold |

**Productos (long tail):** cada ficha usa como focus keyword el nombre y el modelo, por ejemplo "flujómetro para oxígeno FM197" o "regulador LC851". Esas búsquedas son de alta intención de compra.

## 4. On-page (aplicado en los XML)

- **Títulos SEO** de 60 caracteres o menos: `Producto modelo | GENTEC México`.
- **Meta descriptions** de 160 caracteres o menos, con beneficio, envío a todo México y llamada a la acción ("Cotiza hoy").
- **Encabezados:**
  - un H1 por página;
  - H2 por sección;
  - en las fichas, H3 para características y especificaciones.
- **URLs** cortas en minúsculas, sin acentos. En inglés con slug traducido.
- **Imágenes:**
  - nombres descriptivos, por ejemplo `hero-gases-medicinales-hospital.jpg` o el slug de cada producto;
  - ALT automático: el Paso A para las imágenes del sitio, el título del producto para el catálogo;
  - JPEG de 800 px o menos optimizados;
  - `loading="lazy"` fuera del primer pantallazo.
- **Open Graph y Twitter:** imagen `og-gentec-mexico.jpg` (1200×630) y títulos y descripciones por URL.
- **hreflang** ES ⇄ EN mediante Polylang. Las traducciones quedan vinculadas en el Paso A.

## 5. Datos estructurados (schema)

| Tipo | Dónde | Fuente |
|---|---|---|
| `Organization` + `LocalBusiness` + `WholesaleStore` | Todo el sitio | Tema (`inc/seo.php`): dirección, teléfonos, geo, horario, marca GENTEC®, área México |
| `Product` + `Brand` + `Offer` (cotización) | Fichas de producto | Tema (`inc/seo.php`) |
| `BreadcrumbList` | Todo el sitio | Rank Math |
| `FAQPage` | Inicio y Servicios | Widget de preguntas frecuentes |
| `BlogPosting` / `Article` | Entradas | Rank Math |

El *rich snippet* de producto de Rank Math queda desactivado para no duplicar el schema del tema.

## 6. SEO local

- Rank Math → *Local SEO*, configurado en el Paso A:
  - Special Gas Accessories / GENTEC México;
  - Calle Vista del Rey 2371, Otay Vista, Tijuana, B.C. 22450;
  - teléfonos 664 599 5242 y 664 815 5423;
  - horario L–V 8:00–18:00 y Sáb 8:00–13:00;
  - coordenadas 32.529110, -116.934090.
- **Google Business Profile:**
  - categoría principal "Proveedor de equipos médicos" y secundaria "Proveedor de equipos de soldadura";
  - mismo NAP que el sitio;
  - fotos del almacén y de producto;
  - publicar cada entrada nueva del blog.
- **Citas (NAP consistente):** Sección Amarilla, Cylex, Hotfrog, Páginas Amarillas BC, directorios de CANACINTRA y AMIB (biomédicos).

## 7. SEO técnico

- Sitemaps de Rank Math activos: páginas, entradas, `producto`, `linea_producto`, categorías e imágenes. Envíalos a Google Search Console y Bing Webmaster Tools.
- Enlaces permanentes `/%postname%/` y breadcrumbs de Rank Math.
- **Rendimiento:**
  - Hello Elementor con CSS/JS propio ligero;
  - Swiper incluido en el tema (sin CDN);
  - fuentes de Google con `display=swap`;
  - imágenes optimizadas.
  - Se recomienda un plugin de caché (LiteSpeed Cache o WP Rocket) y la conversión a WebP.
- **Redirecciones 301:** las URLs del sitio actual de gentec.mx que cambien deben redirigirse con *Rank Math → Redirecciones* a su equivalente (producto o categoría). Revisa *Rank Math → Monitor 404* las primeras semanas.

## 8. Plan de contenidos (blog)

Publicadas, en español y en inglés:

1. Cómo elegir un flujómetro para oxígeno medicinal.
2. Manifold automático vs. semiautomático para oxígeno.
3. Requisitos de redes de gases medicinales: NOM-016-SSA3 y NFPA 99 (artículo pilar).
4. Regulador de una etapa vs. dos etapas.
5. Seguridad en criogenia: válvulas de alivio y discos de ruptura.

Siguientes temas sugeridos, uno o dos al mes:

- Códigos de color de gases medicinales en México.
- Conexiones DISS, Chemetron, Ohmeda y Puritan-Bennett: diferencias.
- Cómo dimensionar una central de oxígeno para un hospital.
- Mantenimiento preventivo de reguladores de succión.
- Guía de puntas de corte por espesor de acero.
- Arrestaflamas: cuándo son obligatorios.
- Reguladores de alta pureza para cromatografía.
- Cómo seleccionar válvulas criogénicas para LN₂.
- Instalación de manifold industrial para nitrógeno y argón.
- Checklist de certificación de una red de gases medicinales.

## 9. Medición

- Google Analytics 4 y Search Console, conectados desde Rank Math → *Analytics*.
- **Conversiones:**
  - envío del formulario de cotización (evento `generate_lead`);
  - clic en WhatsApp (`click_whatsapp`);
  - clic en teléfono (`click_tel`).
- **KPI mensuales:**
  - clics orgánicos;
  - impresiones de las keywords de la tabla 3;
  - cotizaciones;
  - posición media por silo;
  - páginas de producto con tráfico.
