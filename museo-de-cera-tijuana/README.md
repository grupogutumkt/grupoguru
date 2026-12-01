# Museo de Cera de Tijuana — Sitio web WordPress + Elementor Pro + Rank Math

Sitio completo para el **Museo de Cera de Tijuana**: diseño oscuro y elegante (negro museo, oro antiguo, carmesí y marfil), **slider panorámico 3D** con efectos motion, **bilingüe** (Español predeterminado / English), blog con SEO y configuración en un clic.

## ¿Qué incluye?

| Carpeta / archivo | Contenido |
|---|---|
| `dist/museo-cera-tijuana.zip` | Tema hijo listo para subir en *Apariencia → Temas → Añadir nuevo → Subir tema* |
| `tema/museo-cera-tijuana/` | Código fuente del tema (CSS, JS, PHP, imágenes, Swiper local) |
| `wordpress-import/museo-de-cera-tijuana.WordPress.xml` | **Archivo XML** con 18 páginas (9 ES + 9 EN) construidas con Elementor, 10 entradas de blog (5 ES + 5 EN), 8 categorías y todos los metadatos de Rank Math |
| `elementor-templates/*.json` | Cada página como plantilla de Elementor (importables una por una) |
| `seo/estrategia-seo.md` | Estrategia SEO: keywords, arquitectura, schema, SEO local, plan de contenidos |
| `seo/mapa-seo.csv` | Título SEO, meta description y focus keywords de cada URL |
| `preview/index.html` | Vista previa estática de la portada (abre en el navegador) |
| `docs/imagenes.md` | Lista de imágenes generadas con Magnific, prompts y cómo descargar la versión 2K |
| `build/` | Generador en Python del XML y las plantillas (por si quieres modificar textos y regenerar) |

## Requisitos

- WordPress 6.3+ y PHP 7.4+
- Tema padre **Hello Elementor** (gratis)
- **Elementor** + **Elementor Pro** (los widgets *Formulario* y *Publicaciones* son de Pro)
- **Polylang** (gratis) para Español/Inglés
- **Rank Math SEO** + **Rank Math SEO Pro**

## Instalación paso a paso

1. **Instala y activa** Hello Elementor (sin activarlo), Elementor, Elementor Pro, Polylang, Rank Math y Rank Math Pro.
2. **Sube el tema**: *Apariencia → Temas → Añadir nuevo → Subir tema* → `dist/museo-cera-tijuana.zip` → **Activar**.
3. **Polylang** (*Idiomas → Idiomas*): crea primero **Español (es_MX)** y márcalo como **predeterminado**; después agrega **English (en_US)**. En *Idiomas → Ajustes → URL*: “El idioma se establece a partir del nombre del directorio” y “Ocultar el nombre del idioma predeterminado” (así ES queda en `/` y EN en `/en/`).
4. **Importa el contenido**: *Herramientas → Importar → WordPress* → sube `museo-de-cera-tijuana.WordPress.xml` → asigna el autor a tu usuario. (No marques “Descargar adjuntos”; las imágenes las sube el paso 5.)
5. **Configuración en un clic**: *Apariencia → Museo de Cera: Configuración* → **Ejecutar configuración**. Esto:
   - sube las 13 imágenes del tema a la Biblioteca de medios con textos ALT optimizados;
   - reemplaza las imágenes de ejemplo dentro de todas las páginas de Elementor;
   - asigna imágenes destacadas, idiomas y traducciones ES ⇄ EN;
   - crea el **menú principal** y el **menú del pie** en ES y EN con todos los submenús;
   - define la portada, enlaces permanentes `/%postname%/`, zona horaria America/Tijuana, logo e ícono del sitio;
   - aplica la paleta y tipografías globales al Kit de Elementor;
   - configura **SEO Local en Rank Math** (Museum, dirección, teléfono, horario, geo, sitemap con imágenes, breadcrumbs).
6. **Regenera** *Elementor → Herramientas → Regenerar archivos y datos* y vacía cualquier caché.

## Menú del sitio

No fue posible abrir web.archive.org desde el entorno donde se construyó el sitio, así que el menú se armó con el contenido que nos compartiste. Si el menú original tenía otros nombres u orden, ajústalo en *Apariencia → Menús* (hay un menú por idioma).

- **Inicio**
- **El Museo** → Historia · ¿Por qué te gustará? · El arte de la cera
- **Salas** → Época Prehispánica · Misiones e Historia de Tijuana · Leyendas e Historias · Héroes de México · Ídolos del Espectáculo · Mazmorra del Terror
- **Galería**
- **Visítanos** → Horarios y Tarifas · Grupos y Escuelas · Cómo llegar · Preguntas frecuentes
- **Blog**
- **Contacto**
- Selector **ES | EN** y botón **Boletos**

## Cómo editar con Elementor Pro

- **Slider panorámico 3D**: widget propio *Slider Panorámico 3D* (categoría “Museo de Cera”). Cambia imágenes (2400×1200 recomendado), textos, botones, velocidad, miniaturas 3D y partículas doradas. Usa `<em>` en el título para la cursiva dorada.
- **Efectos por clase CSS** (*Avanzado → Clases CSS* de cualquier contenedor o widget):

| Clase | Efecto |
|---|---|
| `mct-reveal` / `mct-reveal-left` / `mct-reveal-right` / `mct-reveal-3d` | Aparición al hacer scroll (subir, desde los lados, rotación 3D) |
| `mct-stagger` | Los hijos aparecen en cascada |
| `mct-mask-reveal` | La imagen se “descubre” como telón |
| `mct-tilt` | Tarjeta 3D que sigue el mouse con brillo |
| `mct-card` | Tarjeta de sala (fondo con imagen + degradado) |
| `mct-linterna` | Sección oscura con efecto linterna que sigue el cursor (la Mazmorra) |
| `mct-glass` | Panel de vidrio esmerilado con borde dorado |
| `mct-btn`, `mct-btn--ghost`, `mct-btn--red` | Botones dorado, transparente y carmesí con brillo y efecto magnético |
| `mct-kicker` | Antetítulo dorado con línea |
| `mct-page-hero` | Hero interior con degradado oscuro |

- **Shortcodes**: `[mct_marquee]` (marquesina de personajes), `[mct_lang_switcher]`, `[mct_info field="phone|email|address|hours"]`, `[mct_t es="Hola" en="Hello"]`, `[mct_menu]`.
- **Header y footer**: el tema trae header y footer diseñados que cambian solos de idioma. Si prefieres construirlos en *Theme Builder* de Elementor Pro, usa los shortcodes `[mct_menu]` y `[mct_lang_switcher]` dentro de tu plantilla; en cuanto asignes un Header/Footer de Elementor, éste reemplaza al del tema.
- **Datos del museo** (dirección, teléfono, horario, redes): edítalos en `functions.php`, función `mct_info()`. Ahí también puedes agregar las URLs de Facebook, Instagram, TikTok y TripAdvisor para que aparezcan en el pie y en el schema.

## ⚠️ Antes de publicar

1. **Confirma horarios y tarifas.** El horario (lunes a domingo 10:00–18:00) y los precios de ejemplo ($100 general, $60 niños, $70 estudiantes/INAPAM, desde $50 grupos escolares) **no son oficiales**: las fuentes públicas no coinciden. Edítalos en la página *Visítanos*, en `mct_info()` y vuelve a ejecutar la configuración para Rank Math.
2. **Sustituye las imágenes por fotos reales del museo.** Las imágenes son ilustraciones generadas con IA (Magnific) para el diseño; no muestran las figuras reales de la colección. Usar fotos reales evita expectativas equivocadas y mejora el SEO de imágenes.
3. **Logo**: se incluye un logotipo provisional (vela dentro de un arco). Sube el logo oficial en *Apariencia → Personalizar → Identidad del sitio*.
4. **Coordenadas**: `lat 32.5339 / lng -117.0376` son aproximadas; ajústalas en `mct_info()` con el pin exacto de Google Maps.
5. **Formularios**: llegan a `info@museodeceratijuana.com`. Configura SMTP (p. ej. WP Mail SMTP) para asegurar la entrega.
6. **Aviso de privacidad**: es una base; revísalo con tu asesor legal.
7. Da de alta y verifica el sitio en **Google Search Console** y conecta **Rank Math Analytics**; envía `sitemap_index.xml`.

## Regenerar el XML

Si cambias textos en `build/paginas.py` o `build/contenido_blog.py`:

```bash
python3 build/generar_sitio.py
```
