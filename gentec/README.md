# GENTEC México: sitio web WordPress + Elementor Pro + Rank Math SEO Pro

Este es el rediseño completo de **gentec.mx**. Incluye:

- **Catálogo completo** con las mismas fotos, categorías, productos y descripciones: **246 productos** en **4 líneas** y **33 categorías**.
- **Slider panorámico 3D** con efectos motion.
- Textos comerciales nuevos en español con palabras clave.
- **Español por defecto** y versión en **inglés**.
- **SEO completo** listo para Rank Math SEO Pro.

## ¿Qué incluye?

| Carpeta / archivo | Contenido |
|---|---|
| `dist/gentec-mx.zip` | Tema hijo listo para subir en *Apariencia → Temas → Añadir nuevo → Subir tema* |
| `tema/gentec-mx/` | Código fuente del tema: CSS, JS, PHP, imágenes del sitio y 279 fotos de producto |
| `wordpress-import/gentec-paginas-blog.WordPress.xml` | **XML de páginas y blog**: 14 páginas (7 ES + 7 EN) construidas con Elementor, 10 entradas de blog (5 ES + 5 EN), categorías del blog y todos los metadatos de Rank Math |
| `wordpress-import/gentec-catalogo.WordPress.xml` | **XML del catálogo**: 492 fichas de producto (246 ES + 246 EN) y 74 términos (líneas y categorías ES/EN) con títulos y descripciones SEO |
| `elementor-templates/*.json` | Cada página como plantilla de Elementor, importable una por una |
| `seo/estrategia-seo.md` | Estrategia SEO: keywords, arquitectura, schema, SEO local y plan de contenidos |
| `seo/mapa-seo.csv` | Título SEO, meta description y focus keyword de las 590 URLs |
| `preview/` | Vista previa estática del sitio completo (páginas, líneas, categorías, productos y blog, ES/EN) |
| `docs/imagenes.md` | Origen de cada imagen y dónde se usa |
| `build/` | Generadores en Python del catálogo, el XML, las plantillas y la vista previa |

## Requisitos

- WordPress 6.3 o superior y PHP 7.4 o superior.
- Tema padre **Hello Elementor** (gratis).
- **Elementor** y **Elementor Pro**. Los widgets *Formulario* y *Publicaciones* son de Pro.
- **Polylang** (gratis), para español e inglés.
- **Rank Math SEO** y **Rank Math SEO Pro**.
- **WordPress Importer**: *Herramientas → Importar → WordPress*.
- `memory_limit` de 256 MB o más y `max_execution_time` de 120 s o más. El catálogo es grande.

## Instalación paso a paso

1. **Instala los plugins y el tema padre.** Instala Hello Elementor (no hace falta activarlo). Instala y activa Elementor, Elementor Pro, Polylang, Rank Math y Rank Math Pro.

2. **Sube y activa el tema.** Ve a *Apariencia → Temas → Añadir nuevo → Subir tema*, sube `dist/gentec-mx.zip` y pulsa **Activar**.
   > El tema debe estar activo **antes** de importar el catálogo. Es el que registra el tipo de contenido `producto` y la taxonomía `linea_producto`.

3. **Configura Polylang** en *Idiomas → Idiomas*.
   - Crea primero **Español (es_MX)** y márcalo como **predeterminado**. Después agrega **English (en_US)**.
   - En *Idiomas → Ajustes → URL*, elige "El idioma se establece a partir del nombre del directorio" y "Ocultar el nombre del idioma predeterminado". Así el español queda en `/` y el inglés en `/en/`.

4. **Importa el contenido** en *Herramientas → Importar → WordPress*.
   - Primero `gentec-paginas-blog.WordPress.xml`. Después `gentec-catalogo.WordPress.xml`.
   - En ambos, asigna el autor a tu usuario y **no** marques "Descargar e importar archivos adjuntos". Las imágenes las suben los pasos 5 y 6.

5. **Paso A: configuración general.** Ve a *Apariencia → GENTEC: Configuración* y pulsa **Paso A · Configurar sitio**. Esto:
   - sube las imágenes del sitio a la Biblioteca de medios con textos ALT optimizados;
   - reemplaza las imágenes de ejemplo dentro de todas las páginas de Elementor;
   - asigna imágenes destacadas, idiomas y traducciones ES ⇄ EN de páginas, entradas, productos, líneas y categorías;
   - crea los menús ES y EN, con *Catálogo* y sus 4 líneas como submenú;
   - define la portada, los enlaces permanentes `/%postname%/`, la zona horaria America/Tijuana, el logo y el ícono del sitio;
   - aplica la paleta (#0089A9 azul GENTEC, #D41B29 rojo) y las tipografías (Sora e Inter) al Kit de Elementor;
   - configura **SEO local en Rank Math** (negocio, dirección, teléfonos, horario y coordenadas), los títulos de productos y categorías y los sitemaps.

6. **Paso B: imágenes del catálogo.** En la misma pantalla, pulsa **Paso B · Procesar imágenes de productos**.
   - Avanza en lotes de 12 productos y continúa solo. Deja la pestaña abierta.
   - Sube la foto principal de cada producto (incluida en el tema). Deja marcada la casilla "Descargar también la galería adicional" para descargar también las fotos adicionales desde specialgasaccesories.com.
   - Al terminar asigna la miniatura de cada categoría.

7. **Regenera Elementor** en *Elementor → Herramientas → Regenerar archivos y datos*. Después vacía cualquier caché.

8. **Rank Math.** En *Rank Math → Sitemap* comprueba que estén activos `producto` y `linea_producto`. Envía `https://gentec.mx/sitemap_index.xml` a Google Search Console.

## Estructura del sitio

| Español (`/`) | English (`/en/`) |
|---|---|
| Inicio | Home |
| Nosotros `/nosotros/` | About us `/en/about-us/` |
| Catálogo `/catalogo/`, con Gases Medicinales, Gases Industriales, Gases Especiales y Criogenia | Catalog `/en/catalog/`, with Medical Gases, Industrial Gases, Specialty Gases and Cryogenics |
| Servicios `/servicios/` | Services `/en/services/` |
| Blog `/blog/` | Blog `/en/blog-en/` |
| Contacto `/contacto/` (formulario de cotización) | Contact `/en/contact/` |
| Aviso de privacidad | Privacy policy |

- **Líneas y categorías:** `/catalogo/<línea>/<categoría>/`, por ejemplo `/catalogo/gases-medicinales/flujometros-medicinales/`.
- **Productos:** `/producto/<slug>/`.
- Cada ficha de producto lleva:
  - galería;
  - marca y modelo;
  - selector de opciones (conector, gas, rango);
  - descripción técnica;
  - botones de cotización por formulario y por WhatsApp;
  - productos relacionados;
  - schema `Product`.

### Líneas y categorías

- **Gases Medicinales (11):**
  - Flujómetros
  - Tomas
  - Reguladores
  - Manifolds
  - Cajas de seccionamiento
  - Válvulas de bola
  - Succión y vacío
  - Conexiones
  - Mangueras
  - Cuidado del paciente
  - Paneles y alarmas
- **Gases Industriales (11):**
  - Reguladores
  - Manifolds
  - Antorchas
  - Boquillas
  - Equipos de oxicorte
  - Conexiones CGA y arrestaflamas
  - Mangueras
  - Manómetros
  - Válvulas para globos
  - Accesorios y cilindros
  - Tubería de cobre
- **Gases Especiales y Alta Pureza (7):**
  - Reguladores de alta pureza
  - Paneles de gas
  - Manifolds
  - Alarmas
  - Manómetros
  - Gabinetes
  - Conexiones
- **Criogenia (4):**
  - Reguladores criogénicos
  - Manómetros
  - Válvulas criogénicas
  - GNL, discos de ruptura y mangueras

## Cómo editar con Elementor Pro

- **Páginas:** todas se editan con *Editar con Elementor*. Las secciones usan contenedores Flexbox y clases CSS del tema:
  - `gtc-glass`
  - `gtc-feature`
  - `gtc-dark`
  - `gtc-card`
- **Slider 3D de la portada:** es el widget **Slider Panorámico 3D** (Swiper). Cada diapositiva tiene imagen, kicker, título, texto y dos botones.
- **Bloques dinámicos:** se insertan con el widget *Shortcode*.
  - `[gtc_lineas]`: tarjetas de las 4 líneas.
  - `[gtc_categorias linea='medicinal']`: categorías de una línea.
  - `[gtc_productos destacados='1' limit='8']`: productos destacados. También acepta `categoria='flujometros'`.
  - `[gtc_buscador]`: buscador de productos.
  - `[gtc_marquee]`: cinta de marcas y normas.
- **Productos:** se editan en *Productos*. La caja **Datos del producto GENTEC** contiene marca, modelo, opciones y "Destacado". El contenido es la descripción técnica.
- **Datos de contacto:** están en `tema/gentec-mx/functions.php`, función `gtc_info()`.
  - Teléfonos, correo, WhatsApp, dirección, horario y redes sociales.
  - **Las redes sociales están vacías: complétalas.**

## Vista previa

Abre `preview/index.html` en el navegador, o sirve la carpeta con:

```bash
cd preview && python3 -m http.server 8000
```

La vista previa es un render estático del mismo JSON de Elementor con el CSS/JS del tema. En WordPress real, los widgets de Elementor Pro (formulario, publicaciones) se ven con su estilo nativo.

## Regenerar desde el código

```bash
python3 build/catalogo.py
```

```bash
python3 build/imagenes.py
```

```bash
python3 build/generar_sitio.py
```

```bash
python3 build/generar_preview.py
```

Cada comando hace lo siguiente:

- `build/catalogo.py`: lee `build/data/catalogo_origen.json` y genera `build/data/catalogo.json`.
- `build/imagenes.py`: descarga las fotos de producto a `tema/gentec-mx/assets/productos/`.
- `build/generar_sitio.py`: genera los XML, las plantillas de Elementor y `seo/mapa-seo.csv`.
- `build/generar_preview.py`: genera `preview/`.

- Los textos de las páginas están en `build/paginas.py`.
- Los del blog, en `build/contenido_blog.py`.
- Las líneas y categorías, en `build/catalogo_config.py`.

## Notas

- **Origen del catálogo:** genstartech.com bloquea el acceso automatizado (Cloudflare). El catálogo se tomó de **specialgasaccesories.com**, el catálogo GENTEC del mismo distribuidor, con sus fotos y descripciones.
- **Duplicados:** se unieron 9 fichas duplicadas (mismo producto publicado dos veces). Por eso son 246 productos.
- **Fichas en inglés:** llevan una descripción resumida (introducción, características de la categoría y nota de ficha técnica bajo solicitud). Las fichas en español conservan la descripción técnica completa.
- **Formulario de cotización:** envía a `contacto@specialgasaccesories.com`. Cámbialo en Elementor, en *Formulario → Acciones después del envío → Correo*.
