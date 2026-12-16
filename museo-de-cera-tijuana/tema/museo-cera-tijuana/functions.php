<?php
/**
 * Museo de Cera Tijuana — tema hijo de Hello Elementor.
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

define( 'MCT_VERSION', '1.0.2' );
define( 'MCT_DIR', trailingslashit( get_stylesheet_directory() ) );
define( 'MCT_URI', trailingslashit( get_stylesheet_directory_uri() ) );

/**
 * Datos del museo (NAP). Edítalos aquí o con el filtro `mct_info`.
 * Horario tomado del sitio actual (por temporada). Confirma tarifas antes de publicar.
 */
function mct_info( $key = null ) {
	$info = apply_filters(
		'mct_info',
		array(
			'name'        => 'Museo de Cera de Tijuana',
			'street'      => 'Calle 1ª (Artículo 123) #8281, esq. Av. Madero',
			'colony'      => 'Zona Centro',
			'city'        => 'Tijuana',
			'region'      => 'Baja California',
			'region_code' => 'B.C.',
			'zip'         => '22000',
			'country'     => 'MX',
			'phone'       => '(664) 688 2478',
			'phone_e164'  => '+526646882478',
			'email'       => 'info@museodeceratijuana.com',
			'lat'         => '32.5339',
			'lng'         => '-117.0376',
			'founded'     => '1993',
			'hours_es'    => 'Verano: L–V 10:00–18:00 · S–D 10:00–19:00 | Invierno: L–V 10:00–17:00 · S–D 10:00–18:00',
			'hours_en'    => 'Summer: Mon–Fri 10am–6pm · Sat–Sun 10am–7pm | Winter: Mon–Fri 10am–5pm · Sat–Sun 10am–6pm',
			'opening'     => array( 'Mo-Fr 10:00-17:00', 'Sa-Su 10:00-18:00' ),
			'price_range' => '$',
			'maps_url'    => 'https://www.google.com/maps/search/?api=1&query=Museo+de+Cera+Tijuana+Calle+1a+8281',
			'facebook'    => '',
			'instagram'   => '',
			'tiktok'      => '',
			'tripadvisor' => '',
			'whatsapp'    => '',
		)
	);
	if ( null === $key ) {
		return $info;
	}
	return isset( $info[ $key ] ) ? $info[ $key ] : '';
}

require_once MCT_DIR . 'inc/helpers.php';
require_once MCT_DIR . 'inc/compat.php';
require_once MCT_DIR . 'inc/shortcodes.php';
require_once MCT_DIR . 'inc/seo.php';
require_once MCT_DIR . 'inc/elementor.php';
if ( is_admin() ) {
	require_once MCT_DIR . 'inc/setup.php';
}

/**
 * Soportes del tema.
 */
add_action(
	'after_setup_theme',
	function () {
		load_child_theme_textdomain( 'museo-cera-tijuana', MCT_DIR . 'languages' );
		add_theme_support( 'title-tag' );
		add_theme_support( 'post-thumbnails' );
		add_theme_support( 'custom-logo', array( 'height' => 120, 'width' => 360, 'flex-height' => true, 'flex-width' => true ) );
		add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'script', 'style' ) );
		add_image_size( 'mct-hero', 2400, 1200, true );
		add_image_size( 'mct-card', 900, 1100, true );
		register_nav_menus(
			array(
				'menu-1' => __( 'Menú principal', 'museo-cera-tijuana' ),
				'menu-2' => __( 'Menú del pie de página', 'museo-cera-tijuana' ),
			)
		);
	},
	20
);

/**
 * Estilos y scripts.
 */
add_action(
	'wp_enqueue_scripts',
	function () {
		wp_enqueue_style( 'hello-elementor', get_template_directory_uri() . '/style.css', array(), MCT_VERSION );
		wp_enqueue_style(
			'mct-fonts',
			'https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Manrope:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@1,400;1,500;1,600&display=swap',
			array(),
			null
		);
		wp_register_style( 'mct-swiper', MCT_URI . 'assets/vendor/swiper/swiper-bundle.min.css', array(), '11.1.14' );
		wp_register_script( 'mct-swiper', MCT_URI . 'assets/vendor/swiper/swiper-bundle.min.js', array(), '11.1.14', true );
		wp_enqueue_style( 'mct-swiper' );
		wp_enqueue_script( 'mct-swiper' );
		wp_enqueue_style( 'mct-main', MCT_URI . 'assets/css/museo.css', array( 'hello-elementor', 'mct-swiper' ), MCT_VERSION );
		wp_enqueue_script( 'mct-main', MCT_URI . 'assets/js/museo.js', array( 'mct-swiper' ), MCT_VERSION, true );
	},
	20
);

/* Preconexión a Google Fonts y CDN (mejora LCP). */
add_filter(
	'wp_resource_hints',
	function ( $urls, $relation ) {
		if ( 'preconnect' === $relation ) {
			$urls[] = array( 'href' => 'https://fonts.gstatic.com', 'crossorigin' );
			$urls[] = 'https://fonts.googleapis.com';
		}
		return $urls;
	},
	10,
	2
);

/* Rendimiento: quita emojis de WordPress. */
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );

/* Body class para páginas con hero a pantalla completa. */
add_filter(
	'body_class',
	function ( $classes ) {
		$classes[] = 'mct-site';
		return $classes;
	}
);

/* CTA flotante "Compra tu boleto" en todo el sitio. */
add_action(
	'wp_footer',
	function () {
		$url = mct_page_url( 'visita' ) . '#tarifas';
		printf(
			'<a class="mct-float-cta" href="%1$s"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 10V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v4a2 2 0 1 1 0 4v4a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-4a2 2 0 1 1 0-4Zm-9 7.5h-2v-2h2v2Zm0-4.5h-2v-2h2v2Zm0-4.5h-2v-2h2v2Z"/></svg>%2$s</a>',
			esc_url( $url ),
			esc_html( mct_t( 'Planea tu visita', 'Plan your visit' ) )
		);
	},
	5
);
