# Imágenes del sitio GENTEC México

## Imágenes generadas con IA (Magnific)

Generadas con **Magnific** a partir de prompts fotográficos con la marca GENTEC. Están en `tema/gentec-mx/assets/img/` y el Paso A las sube con textos ALT optimizados.

| Archivo | Tamaño | Dónde se usa |
|---|---|---|
| `hero-gases-medicinales-hospital.jpg` | 2048×1024 | Slide 1 de la portada, cabecera de Gases Medicinales y de Contacto |
| `hero-oxicorte-industrial.jpg` | 2048×1024 | Slide 2 y cabecera de Gases Industriales |
| `hero-gases-especiales-alta-pureza.jpg` | 2048×1024 | Slide 3, cabecera de Gases Especiales y del Blog |
| `hero-criogenia.jpg` | 2048×1024 | Slide 4 y cabecera de Criogenia |
| `hero-manifold-oxigeno.jpg` | 2048×1024 | Slide 5 y cabecera del Catálogo |
| `seccion-instalacion-red-gases.jpg` | 1920×1086 | Inicio (servicios) y cabecera de Servicios |
| `seccion-compresores-medicinales.jpg` | 1920×1086 | Nosotros y Servicios |
| `seccion-almacen-distribucion.jpg` | 1920×1086 | Cabecera de Nosotros |

**Higgsfield:** su API exige un plan de pago activo para generar imágenes, así que no se pudo usar. Las imágenes se pueden reemplazar en cualquier momento desde Elementor o la Biblioteca de medios.

**Freepik:** el catálogo de stock de Freepik está disponible desde Magnific. Si quieres sumar fotos de stock, conserva los mismos nombres de archivo y vuelve a ejecutar el Paso A.

## Imágenes del sitio actual (gentec.mx)

| Archivo | Uso |
|---|---|
| `logo-gentec.png` | Logo a color: cabecera y logo del sitio. Reconstruido a 600×108 desde el logo original |
| `logo-gentec-blanco.png` | Versión para fondos oscuros: pie de página |
| `icono-gentec.png` | Ícono del sitio (favicon), 512×512 |
| `certificado-distribuidor-autorizado-genstar.jpg` | Nosotros |
| `regulador-gentec-alta-presion.jpg` | Biblioteca de medios (disponible para usar en Elementor) |
| `equipos-gases-medicinales-hospital-1/2/3.jpg` | Nosotros y Servicios |
| `og-gentec-mexico.jpg` | Imagen para redes sociales (Open Graph), 1200×630 |

## Fotos de producto

- **Foto principal:** 279 fotos en `tema/gentec-mx/assets/productos/`, una por producto más las miniaturas de categoría. Son las mismas fotos del catálogo GENTEC (specialgasaccesories.com), en JPEG de 800 px o menos sobre fondo blanco. El nombre de archivo es el slug del producto, bueno para SEO.
- **Galería adicional:** el Paso B la descarga desde las URLs originales guardadas en cada producto (campo `_gtc_gallery_src`).
- **Texto ALT:** se usa el nombre del producto y su modelo.
