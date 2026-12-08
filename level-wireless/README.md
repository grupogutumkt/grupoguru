# Level Wireless: sitio web WordPress + Elementor Pro + Rank Math SEO Pro

Rediseño completo de **levelwireless.mx**, en español de México: internet dedicado, fibra óptica, microondas, satelital y telefonía IP para empresas.

- Tema hijo de **Hello Elementor** con slider panorámico 3D, red de datos animada, efectos de movimiento y un sistema de diseño completo con los colores del logotipo.
- **14 páginas** editables con Elementor (contenedores Flexbox) y **8 artículos de blog** con SEO.
- Archivo **XML** para importar todo de una vez.
- **SEO completo** con Rank Math: títulos, descripciones y keywords de cada URL, datos estructurados (negocio local, servicios, FAQ y artículos), migas de pan, sitemap y Open Graph.

## Contenido de la carpeta

| Ruta | Qué es |
|---|---|
| `dist/level-wireless.zip` | Tema hijo listo para subir a WordPress. |
| `wordpress-import/level-wireless.WordPress.xml` | Páginas, blog, categorías y metadatos de Elementor y Rank Math para importar. |
| `elementor-templates/*.json` | Cada página como plantilla de Elementor (importación individual opcional). |
| `seo/mapa-seo.csv` | Mapa SEO por URL: título, meta descripción, longitud y keywords. |
| `seo/estrategia-seo.md` | Estrategia SEO y lista de tareas posteriores al lanzamiento. |
| `docs/imagenes.md` | Origen y uso de cada imagen. |
| `preview/index.html` | Vista previa estática de todas las páginas, para abrirla en el navegador sin WordPress. |
| `tema/level-wireless/` | Código fuente del tema. |
| `build/` | Generadores en Python del XML, las plantillas, el CSV y la vista previa. |

## Instalación (unos 15 minutos)

1. **WordPress 6.4 o superior**. En *Ajustes → Generales* elige el idioma **Español de México**.
2. Instala y activa los plugins:
   - **Elementor** y **Elementor Pro** (necesario para los widgets Formulario, Entradas y Theme Builder).
   - **Rank Math SEO** y **Rank Math SEO Pro**.
3. Instala el tema padre **Hello Elementor** desde *Apariencia → Temas → Añadir nuevo*.
4. Sube `dist/level-wireless.zip` en *Apariencia → Temas → Añadir nuevo → Subir tema* y **actívalo**.
5. Importa el contenido:
   - Abre *Herramientas → Importar → WordPress* (si te lo pide, instala el importador).
   - Sube `wordpress-import/level-wireless.WordPress.xml`.
   - Asigna el contenido a tu usuario administrador.
   - No marques "Descargar e importar archivos adjuntos": el tema sube las imágenes en el paso siguiente.
6. Ve a *Apariencia → Level Wireless: Configuración* y pulsa **"Ejecutar configuración"**. En un clic:
   - Sube las 13 fotografías, el logotipo y el ícono a la Biblioteca de medios, con su texto alternativo con keywords.
   - Sustituye las imágenes de ejemplo dentro de Elementor por las de la biblioteca y asigna las imágenes destacadas.
   - Crea el **menú principal** (con el submenú de Servicios) y el **menú del pie**.
   - Define **Inicio** como portada y el blog en **/blog/**. Configura los enlaces permanentes `/%postname%/`, la zona horaria de Tijuana, el logotipo y el ícono del sitio.
   - Configura el **Kit de Elementor**: colores de marca y tipografías Poppins y Montserrat.
   - Configura **Rank Math**:
     - Negocio local *ProfessionalService* con dirección, teléfono y horario.
     - Redes sociales, logotipo e imagen para compartir.
     - Plantillas de título, migas de pan y sitemap.
7. En *Elementor → Herramientas* pulsa **Regenerar CSS y datos** y revisa el sitio.
8. Revisa el formulario de cotización en **Contacto**: llega a `info@levelwireless.mx`. Si quieres un registro de los envíos, configura SMTP (por ejemplo, con WP Mail SMTP).

> Header y footer: el tema incluye uno propio. Para editarlos con Elementor Pro, crea un Header o Footer en *Theme Builder* y agrega el widget Shortcode con `[lvw_header]` o `[lvw_footer]`, o diseña uno nuevo.

## Datos que debes completar

Edita `tema/level-wireless/functions.php`, función `lvw_info()`:

- `whatsapp`: número sin "+" ni espacios (ej. `526646410640`). Al llenarlo aparece el botón flotante de WhatsApp.
- `lat` y `lng`: coordenadas exactas de la oficina en Google Maps. Mejoran el esquema LocalBusiness. Las dejé vacías para no publicar datos imprecisos.
- `linkedin`: URL de la página de empresa, si existe.

También conviene revisar con el área legal el **Aviso de privacidad** (es una base conforme a la LFPDPPP).

## Edición con Elementor

Todas las páginas usan widgets nativos de Elementor (Encabezado, Editor de texto, Botón, Imagen, Icon box, Icon list, Contador, Acordeón, Formulario, Entradas y Google Maps), así que todo se edita visualmente. Para conservar los efectos, mantén estas **clases CSS** (pestaña *Avanzado → Clases CSS*):

| Clase | Efecto |
|---|---|
| `lvw-section`, `lvw-section--alt`, `--deep`, `--glow`, `--grid`, `lvw-light` | Fondos y espaciado de sección (oscuros, con brillo o rejilla, o claros). |
| `lvw-kicker`, `lvw-title`, `lvw-lead` | Antetítulo con línea, título grande y texto destacado. Envuelve palabras en `<em>` para el degradado. |
| `lvw-btnw` (+ `lvw-btn--ghost`, `lvw-btn--green`) | Botones de marca con efecto magnético. |
| `lvw-card`, `lvw-feature`, `lvw-plan`, `lvw-plan--hot`, `lvw-glass`, `lvw-gradient-border` | Tarjetas, planes, vidrio esmerilado y borde con degradado animado. |
| `lvw-reveal`, `lvw-reveal-left`, `lvw-reveal-right`, `lvw-reveal-3d`, `lvw-zoom-in`, `lvw-mask-reveal`, `lvw-stagger` | Animaciones al hacer scroll. |
| `lvw-tilt` | Inclinación 3D al pasar el mouse. |
| `lvw-net` | Red de datos animada de fondo (canvas). |

**Slider 3D** (portada): widget *Level Wireless → Slider panorámico 3D*.
- Cada diapositiva tiene imagen, antetítulo, título (usa `<em>` para el degradado), texto, *chips* separados por comas y dos botones.
- Se configura la duración, las miniaturas y la red animada.

**Shortcodes**:
- `[lvw_info field="phone|email|address|hours|sla"]`
- `[lvw_marquee items="Texto 1,Texto 2"]`
- `[lvw_menu]`, `[lvw_header]`, `[lvw_footer]`

## Regenerar los archivos

```bash
cd level-wireless/build
python3 generar_sitio.py
python3 generar_preview.py
```

- `generar_sitio.py` produce el XML, las plantillas de Elementor y el CSV de SEO, y valida que los títulos tengan 65 caracteres o menos y las descripciones 160 o menos.
- `generar_preview.py` produce la vista previa estática.

Los textos están en `build/paginas.py` (páginas) y `build/contenido_blog.py` (blog).

## Notas

- **Imágenes**: Higgsfield exigía un plan de pago, así que las imágenes se generaron con **Magnific** usando el kit de marca "Level Wireless". Una foto de stock de **Freepik** se mejoró con el upscaler de Magnific. Detalle en `docs/imagenes.md`.
- No se publicaron testimonios ni precios, porque no había datos reales. Los planes llevan a "Cotizar".
- Créditos del pie: "Desarrollo web por Grupo Gurú".
