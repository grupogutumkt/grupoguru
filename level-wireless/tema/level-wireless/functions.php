<?php
/**
 * Level Wireless — tema hijo de Hello Elementor.
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

define( 'LVW_VERSION', '1.0.20' );
define( 'LVW_DIR', trailingslashit( get_stylesheet_directory() ) );
define( 'LVW_URI', trailingslashit( get_stylesheet_directory_uri() ) );

/**
 * Datos de la empresa (NAP). Edítalos aquí o con el filtro `lvw_info`.
 * Tomados del sitio actual levelwireless.mx.
 */
function lvw_info( $key = null ) {
	$info = apply_filters(
		'lvw_info',
		array(
			'name'        => 'Level Wireless',
			'legal'       => 'Level Wireless',
			'slogan'      => 'Internet dedicado y telefonía IP para empresas',
			'street'      => 'Blvd. Gustavo Díaz Ordaz 12415, Int. 4M-6ª',
			'colony'      => 'Fracc. El Paraíso',
			'city'        => 'Tijuana',
			'region'      => 'Baja California',
			'region_code' => 'B.C.',
			'zip'         => '22106',
			'country'     => 'MX',
			'phone'       => '+52 (664) 641 0640',
			'phone_e164'  => '+526646410640',
			'whatsapp'    => '526646410640', // Número de WhatsApp (sin + ni espacios). Vacío = sin botones de WhatsApp.
			'email'       => 'info@levelwireless.mx',
			'lat'         => '', // Coordenadas exactas de Google Maps (ej. 32.50). Si se dejan vacías no se publican.
			'lng'         => '',
			'founded'     => '2014',
			'hours'       => 'Lunes a viernes de 9:00 a 18:00 h · Soporte técnico 24/7',
			'opening'     => array( 'Mo-Fr 09:00-18:00' ),
			'maps_url'    => 'https://www.google.com/maps/search/?api=1&query=Blvd.+Gustavo+Diaz+Ordaz+12415+El+Paraiso+Tijuana',
			'facebook'    => 'https://www.facebook.com/levelwireless',
			'instagram'   => 'https://www.instagram.com/levelwirelessmx/',
			'linkedin'    => '',
			'sla'         => '99.85%',
		)
	);
	if ( null === $key ) {
		return $info;
	}
	return isset( $info[ $key ] ) ? $info[ $key ] : '';
}

require_once LVW_DIR . 'inc/helpers.php';
require_once LVW_DIR . 'inc/shortcodes.php';
require_once LVW_DIR . 'inc/seo.php';
require_once LVW_DIR . 'inc/elementor.php';
require_once LVW_DIR . 'inc/antispam.php';
if ( is_admin() ) {
	require_once LVW_DIR . 'inc/setup.php';
}

/**
 * Soportes del tema.
 */
add_action(
	'after_setup_theme',
	function () {
		load_child_theme_textdomain( 'level-wireless', LVW_DIR . 'languages' );
		add_theme_support( 'title-tag' );
		add_theme_support( 'post-thumbnails' );
		add_theme_support( 'custom-logo', array( 'height' => 120, 'width' => 420, 'flex-height' => true, 'flex-width' => true ) );
		add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'script', 'style' ) );
		add_image_size( 'lvw-hero', 2400, 1030, true );
		add_image_size( 'lvw-card', 900, 640, true );
		register_nav_menus(
			array(
				'menu-1' => __( 'Menú principal', 'level-wireless' ),
				'menu-2' => __( 'Menú del pie de página', 'level-wireless' ),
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
		wp_enqueue_style( 'hello-elementor', get_template_directory_uri() . '/style.css', array(), LVW_VERSION );
		wp_enqueue_style(
			'lvw-fonts',
			'https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&family=Poppins:wght@500;600;700;800&family=Urbanist:wght@300;400;800&display=swap',
			array(),
			null
		);
		wp_register_style( 'lvw-swiper', LVW_URI . 'assets/vendor/swiper/swiper-bundle.min.css', array(), '11.1.14' );
		wp_register_script( 'lvw-swiper', LVW_URI . 'assets/vendor/swiper/swiper-bundle.min.js', array(), '11.1.14', true );
		wp_enqueue_style( 'lvw-swiper' );
		wp_enqueue_script( 'lvw-swiper' );
		wp_enqueue_style( 'lvw-main', LVW_URI . 'assets/css/level.css', array( 'hello-elementor', 'lvw-swiper' ), LVW_VERSION );
		wp_enqueue_script( 'lvw-main', LVW_URI . 'assets/js/level.js', array( 'lvw-swiper' ), LVW_VERSION, true );
		wp_localize_script( 'lvw-main', 'lvwAntispam', array( 'ajax' => admin_url( 'admin-ajax.php' ) ) );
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
		$classes[] = 'lvw-site';
		return $classes;
	}
);

/* Botones flotantes: llamar / WhatsApp y "Cotiza ahora". */
add_action(
	'wp_footer',
	function () {
		$i = lvw_info();
		echo '<div class="lvw-float" aria-label="' . esc_attr__( 'Contacto rápido', 'level-wireless' ) . '">';
		if ( ! empty( $i['whatsapp'] ) ) {
			printf(
				'<a class="lvw-float__btn lvw-float__btn--wa" href="%1$s" target="_blank" rel="noopener" aria-label="WhatsApp">%2$s</a>',
				esc_url( 'https://wa.me/' . $i['whatsapp'] . '?text=' . rawurlencode( 'Hola Level Wireless, quiero cotizar internet para mi empresa.' ) ),
				lvw_icon( 'whatsapp' ) // phpcs:ignore WordPress.Security.EscapeOutput
			);
		}
		printf(
			'<a class="lvw-float__btn" href="tel:%1$s" aria-label="%2$s">%3$s</a>',
			esc_attr( $i['phone_e164'] ),
			esc_attr__( 'Llamar ahora', 'level-wireless' ),
			lvw_icon( 'phone' ) // phpcs:ignore WordPress.Security.EscapeOutput
		);
		printf(
			'<a class="lvw-float__cta" href="%1$s">%2$s</a>',
			esc_url( lvw_page_url( 'contacto' ) . '#cotizar' ),
			esc_html__( '¡Cotiza ahora!', 'level-wireless' )
		);
		echo '</div>';
	},
	5
);

/* Favicon: si en Ajustes → Identidad del sitio no hay icono, se usan los del tema. */
add_action(
	'wp_head',
	function () {
		$u = LVW_URI . 'assets/favicon/';
		if ( ! has_site_icon() ) {
			printf( '<link rel="icon" href="%s" sizes="any">' . "\n", esc_url( $u . 'favicon.ico' ) );
			printf( '<link rel="icon" type="image/png" sizes="32x32" href="%s">' . "\n", esc_url( $u . 'favicon-32x32.png' ) );
			printf( '<link rel="icon" type="image/png" sizes="16x16" href="%s">' . "\n", esc_url( $u . 'favicon-16x16.png' ) );
			printf( '<link rel="apple-touch-icon" sizes="180x180" href="%s">' . "\n", esc_url( $u . 'apple-touch-icon.png' ) );
		}
		printf( '<link rel="manifest" href="%s">' . "\n", esc_url( $u . 'site.webmanifest' ) );
		echo '<meta name="theme-color" content="#0d0f13">' . "\n";
	},
	2
);
