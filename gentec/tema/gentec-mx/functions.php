<?php
/**
 * GENTEC México — tema hijo de Hello Elementor.
 * Catálogo de equipos para gases medicinales, industriales, especiales y criogénicos.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

define( 'GTC_VERSION', '1.0.0' );
define( 'GTC_DIR', trailingslashit( get_stylesheet_directory() ) );
define( 'GTC_URI', trailingslashit( get_stylesheet_directory_uri() ) );

/**
 * Datos de la empresa (NAP). Edítalos aquí o con el filtro `gtc_info`.
 * Tomados de gentec.mx y specialgasaccesories.com.
 */
function gtc_info( $key = null ) {
	$info = apply_filters(
		'gtc_info',
		array(
			'name'        => 'GENTEC México',
			'legal'       => 'Special Gas Accessories',
			'street'      => 'Calle Vista del Rey 2371',
			'colony'      => 'Otay Vista',
			'city'        => 'Tijuana',
			'region'      => 'Baja California',
			'region_code' => 'B.C.',
			'zip'         => '22450',
			'country'     => 'MX',
			'phone'       => '664 599 5242',
			'phone_e164'  => '+526645995242',
			'phone2'      => '664 815 5423',
			'phone2_e164' => '+526648155423',
			'whatsapp'    => '5216645995242',
			'email'       => 'contacto@specialgasaccesories.com',
			'email_sales' => 'abraham@gentec.mx',
			'lat'         => '32.529110',
			'lng'         => '-116.934090',
			'hours_es'    => 'Lun – Vie 8:00 – 18:00 · Sáb 8:00 – 13:00',
			'hours_en'    => 'Mon – Fri 8am – 6pm · Sat 8am – 1pm',
			'maps_url'    => 'https://maps.google.com/maps?q=32.529110,-116.934090',
			'waze_url'    => 'https://waze.com/ul?ll=32.529110,-116.934090&navigate=yes',
			'catalog_url' => 'https://specialgasaccesories.com/',
			'facebook'    => '',
			'instagram'   => '',
			'linkedin'    => '',
			'youtube'     => '',
		)
	);
	if ( null === $key ) {
		return $info;
	}
	return isset( $info[ $key ] ) ? $info[ $key ] : '';
}

require_once GTC_DIR . 'inc/helpers.php';
require_once GTC_DIR . 'inc/catalogo.php';
require_once GTC_DIR . 'inc/shortcodes.php';
require_once GTC_DIR . 'inc/seo.php';
require_once GTC_DIR . 'inc/elementor.php';
if ( is_admin() ) {
	require_once GTC_DIR . 'inc/setup.php';
}

/**
 * Soportes del tema.
 */
add_action(
	'after_setup_theme',
	function () {
		load_child_theme_textdomain( 'gentec-mx', GTC_DIR . 'languages' );
		add_theme_support( 'title-tag' );
		add_theme_support( 'post-thumbnails' );
		add_theme_support( 'custom-logo', array( 'height' => 94, 'width' => 500, 'flex-height' => true, 'flex-width' => true ) );
		add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'script', 'style' ) );
		add_image_size( 'gtc-hero', 2400, 1200, true );
		add_image_size( 'gtc-product', 900, 900, false );
		register_nav_menus(
			array(
				'menu-1' => __( 'Menú principal', 'gentec-mx' ),
				'menu-2' => __( 'Menú del pie de página', 'gentec-mx' ),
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
		wp_enqueue_style( 'hello-elementor', get_template_directory_uri() . '/style.css', array(), GTC_VERSION );
		wp_enqueue_style(
			'gtc-fonts',
			'https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap',
			array(),
			null
		);
		wp_register_style( 'gtc-swiper', GTC_URI . 'assets/vendor/swiper/swiper-bundle.min.css', array(), '11.1.14' );
		wp_register_script( 'gtc-swiper', GTC_URI . 'assets/vendor/swiper/swiper-bundle.min.js', array(), '11.1.14', true );
		wp_enqueue_style( 'gtc-swiper' );
		wp_enqueue_script( 'gtc-swiper' );
		wp_enqueue_style( 'gtc-main', GTC_URI . 'assets/css/gentec.css', array( 'hello-elementor', 'gtc-swiper' ), GTC_VERSION );
		wp_enqueue_script( 'gtc-main', GTC_URI . 'assets/js/gentec.js', array( 'gtc-swiper' ), GTC_VERSION, true );
	},
	20
);

/* Preconexión a Google Fonts (mejora LCP). */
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

add_filter(
	'body_class',
	function ( $classes ) {
		$classes[] = 'gtc-site';
		return $classes;
	}
);

/* Botón flotante de WhatsApp + "Cotizar" en todo el sitio. */
add_action(
	'wp_footer',
	function () {
		$msg = rawurlencode( gtc_t( '¡Hola GENTEC! Me interesa cotizar un producto.', 'Hello GENTEC! I would like a quote.' ) );
		if ( is_singular( 'producto' ) ) {
			$msg = rawurlencode( gtc_t( '¡Hola GENTEC! Me interesa cotizar: ', 'Hello GENTEC! I would like a quote for: ' ) . get_the_title() );
		}
		printf(
			'<a class="gtc-wa" href="https://wa.me/%1$s?text=%2$s" target="_blank" rel="noopener" aria-label="WhatsApp">%3$s<span>%4$s</span></a>',
			esc_attr( gtc_info( 'whatsapp' ) ),
			$msg, // phpcs:ignore WordPress.Security.EscapeOutput -- ya codificado.
			gtc_icon( 'whatsapp' ), // phpcs:ignore WordPress.Security.EscapeOutput
			esc_html( gtc_t( 'Cotiza por WhatsApp', 'Quote on WhatsApp' ) )
		);
	},
	5
);
