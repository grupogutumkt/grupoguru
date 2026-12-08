# Estrategia SEO: Level Wireless

## Objetivo
Posicionar a Level Wireless como el proveedor de **internet empresarial** de referencia en **Tijuana y Baja California**, con alcance nacional, y convertir visitas en **solicitudes de cotización y pruebas gratuitas**.

## Arquitectura (silos)

```
Inicio (pilar: internet empresarial / internet dedicado Tijuana)
├── Servicios (hub)
│   ├── Internet dedicado empresarial (pilar)
│   ├── Internet por fibra óptica empresarial
│   ├── Enlaces por microondas
│   ├── Internet satelital empresarial
│   ├── Telefonía IP y troncales SIP
│   └── Soluciones: redes, Smart Wi-Fi y videovigilancia
├── Empresa · Beneficios · Cobertura nacional
├── Blog (8 artículos que enlazan a su página de servicio)
└── Contacto (#cotizar), con conversión en todas las páginas
```

Cada página de servicio enlaza a las demás y al formulario. Cada artículo enlaza a 2 o 3 páginas de servicio con texto ancla descriptivo.

## Palabras clave por intención

| Intención | Keywords principales | URL |
|---|---|---|
| Comercial local | internet empresarial Tijuana, internet dedicado Tijuana, internet para empresas | `/` |
| Comercial | internet dedicado para empresas, internet simétrico | `/internet-dedicado-empresarial/` |
| Comercial | internet por fibra óptica para empresas, fibra óptica Tijuana | `/internet-fibra-optica-empresarial/` |
| Comercial | internet por microondas, enlace punto a punto, internet para parques industriales | `/enlaces-por-microondas/` |
| Comercial | internet satelital empresarial, internet en zonas remotas | `/internet-satelital-empresarial/` |
| Comercial | telefonía IP para empresas, troncal SIP, conmutador en la nube | `/telefonia-ip-sip-empresas/` |
| Comercial | redes empresariales, videovigilancia Tijuana, cableado estructurado | `/soluciones-empresariales/` |
| Transaccional | cotizar internet empresarial, contratar internet para empresas | `/contacto/` |
| Informativa | internet dedicado vs compartido, qué es internet simétrico, qué es un SLA | Blog |
| Local/industrial | internet para maquiladoras, internet parques industriales Tijuana | Blog |

El detalle de títulos, descripciones y longitudes está en `mapa-seo.csv`. Todos los títulos tienen 65 caracteres o menos y todas las descripciones 160 o menos.

## SEO on-page aplicado
- Un solo **H1** por página: el primer slide en la portada y el título del encabezado en las demás. H2 y H3 siguen una jerarquía lógica.
- **URLs cortas** con la keyword y sin fechas.
- **Texto alternativo** descriptivo con keywords en todas las imágenes, que se asigna al importarlas.
- Nombres de archivo de imagen con keywords (ej. `enlace-por-microondas-torre-tijuana.jpg`).
- **FAQ** en las páginas de servicio, con datos estructurados `FAQPage`.
- CTAs en cada sección y botón flotante de cotización y llamada.
- Contenido de respaldo en `post_content`, para que el HTML sea legible aunque Elementor no esté activo.

## Datos estructurados (JSON-LD)
- **ProfessionalService + Organization** (Rank Math Local SEO): nombre, logotipo, dirección en Tijuana, teléfono, horario, `areaServed` = México y redes sociales.
- **Service** en las 6 páginas de servicio (metadato `_lvw_service`), conectado al proveedor `#organization`.
- **FAQPage** en las páginas con preguntas frecuentes (metadato `_lvw_faq`).
- **BlogPosting** en los artículos (Rank Math Rich Snippet).
- **BreadcrumbList** (migas de pan de Rank Math).

## Rendimiento (Core Web Vitals)
- Imágenes JPG optimizadas: 2400 px de ancho para los fondos del hero y 1600 px para el resto, con carga diferida.
- Precarga de la imagen principal del hero (LCP), `preconnect` a Google Fonts y fuentes con `display=swap`.
- Swiper alojado en el tema. Las animaciones usan `transform`/`opacity` y respetan `prefers-reduced-motion`.
- Recomendado: un plugin de caché (LiteSpeed Cache o WP Rocket) y la conversión a WebP/AVIF (Rank Math no lo hace).

## Lista de tareas después del lanzamiento
1. Verificar el sitio en **Google Search Console** y enviar `https://levelwireless.mx/sitemap_index.xml`.
2. Conectar **Google Analytics 4** y Search Console en *Rank Math → General → Analytics*.
3. Crear o actualizar el **Perfil de Empresa de Google** con la misma dirección, teléfono y horario (NAP idéntico) y categoría "Proveedor de servicios de Internet". Agregar fotos y publicaciones mensuales.
4. Completar `lat`/`lng` y `whatsapp` en `functions.php`.
5. Pedir **reseñas reales** a clientes en Google. No publicar testimonios inventados.
6. Configurar las **redirecciones 301** desde las URLs antiguas (*Rank Math → Redirecciones*):
   - `/servicios-2/` (o la ruta que corresponda) → `/servicios/`
   - Las entradas antiguas del blog que cambien de slug.
7. Dar de alta el sitio en directorios locales: Sección Amarilla, Cylex, Bing Places y Apple Business Connect.
8. Publicar **2 artículos al mes**. Temas sugeridos:
   - Respaldo de internet para empresas
   - VPN empresarial
   - Wi-Fi para naves industriales
   - Internet para escuelas y hospitales
   - Comparativa de troncal SIP y línea analógica
9. Revisar mensualmente el **mapa SEO** y las posiciones en Search Console, y reforzar con enlaces internos las páginas en posiciones 5–15.
