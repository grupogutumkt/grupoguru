<?php
/**
 * Funciones auxiliares: idioma, traducción rápida, URLs de páginas, logo e iconos.
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

/**
 * Idioma actual (es|en). Usa Polylang o WPML si están activos.
 */
function mct_lang() {
	if ( function_exists( 'pll_current_language' ) ) {
		$l = pll_current_language( 'slug' );
		if ( $l ) {
			return $l;
		}
	}
	if ( defined( 'ICL_LANGUAGE_CODE' ) ) {
		return ICL_LANGUAGE_CODE;
	}
	return ( 0 === strpos( get_locale(), 'en' ) ) ? 'en' : 'es';
}

/**
 * Devuelve el texto en el idioma actual.
 */
function mct_t( $es, $en ) {
	return ( 'en' === mct_lang() ) ? $en : $es;
}

/**
 * URL de una página por su clave interna (_mct_group) en el idioma actual.
 * Claves: home, historia (Nosotros), salas, galeria, visita, grupos, blog, contacto, privacidad.
 */
function mct_page_url( $group, $lang = null ) {
	$lang  = $lang ? $lang : mct_lang();
	$cache = wp_cache_get( 'mct_page_' . $group . '_' . $lang, 'mct' );
	if ( false !== $cache ) {
		return $cache;
	}
	$q   = get_posts(
		array(
			'post_type'        => 'page',
			'posts_per_page'   => 1,
			'post_status'      => 'publish',
			'suppress_filters' => true,
			'lang'             => '',
			'meta_query'       => array(
				'relation' => 'AND',
				array( 'key' => '_mct_group', 'value' => $group ),
				array( 'key' => '_mct_lang', 'value' => $lang ),
			),
		)
	);
	$url = $q ? get_permalink( $q[0] ) : home_url( '/' );
	wp_cache_set( 'mct_page_' . $group . '_' . $lang, $url, 'mct' );
	return $url;
}

/**
 * Logo: usa el logo personalizado (Apariencia > Personalizar > Identidad) o el SVG del tema.
 */
function mct_logo_html() {
	if ( has_custom_logo() ) {
		$id  = get_theme_mod( 'custom_logo' );
		$img = wp_get_attachment_image( $id, 'full', false, array( 'alt' => mct_info( 'name' ), 'loading' => 'eager' ) );
	} else {
		$img = '<img src="' . esc_url( MCT_URI . 'assets/img/logo-oficial-museo-de-cera-claro.png' ) . '" alt="' . esc_attr( mct_info( 'name' ) ) . '" width="138" height="64" loading="eager">';
	}
	return '<a class="mct-logo" href="' . esc_url( mct_page_url( 'home' ) ) . '" rel="home">' . $img . '</a>';
}

/**
 * Iconos SVG en línea (redes y utilidades).
 */
function mct_icon( $name ) {
	$icons = array(
		'facebook'    => '<path d="M14 9h3V5h-3c-2.8 0-4 1.7-4 4.3V11H7v4h3v9h4v-9h3l.6-4H14V9.6c0-.4.3-.6.6-.6Z"/>',
		'instagram'   => '<path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10Zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4ZM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4ZM21.9 7c-.1-1.6-.4-3-1.6-4.2S17.6 1.2 16 1.1C14.4 1 9.6 1 8 1.1 6.4 1.2 5 1.5 3.8 2.7S1.2 5.4 1.1 7C1 8.6 1 13.4 1.1 15c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.6.1 6.4.1 8 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.6.1-6.4 0-8Zm-2.1 9.9a3.3 3.3 0 0 1-1.8 1.8c-1.3.5-4.3.4-5.7.4s-4.4.1-5.7-.4a3.3 3.3 0 0 1-1.8-1.8c-.5-1.3-.4-4.3-.4-5.7s-.1-4.4.4-5.7A3.3 3.3 0 0 1 6.6 3.7C7.9 3.2 10.9 3.3 12.3 3.3s4.4-.1 5.7.4a3.3 3.3 0 0 1 1.8 1.8c.5 1.3.4 4.3.4 5.7s.1 4.4-.4 5.7Z"/>',
		'tiktok'      => '<path d="M19.6 6.7A4.8 4.8 0 0 1 16 2h-3.4v13.4a2.9 2.9 0 1 1-2-2.7V9.2a6.3 6.3 0 1 0 5.4 6.2V8.8a8.1 8.1 0 0 0 4.7 1.5V6.9l-1.1-.2Z"/>',
		'tripadvisor' => '<path d="M12 6.5c-2.6 0-5 .7-7 2H1.5l1.6 1.8a4.6 4.6 0 1 0 6.9 6l2 2.2 2-2.2a4.6 4.6 0 1 0 6.9-6l1.6-1.8H19c-2-1.3-4.4-2-7-2Zm-5.4 10.3a2.8 2.8 0 1 1 0-5.6 2.8 2.8 0 0 1 0 5.6Zm10.8 0a2.8 2.8 0 1 1 0-5.6 2.8 2.8 0 0 1 0 5.6Z"/>',
		'whatsapp'    => '<path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1l-.9 1.2c-.2.2-.4.2-.6.1a8.2 8.2 0 0 1-4-3.5c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.2-.3-.3-.6-.4ZM12 2a10 10 0 0 0-8.6 15l-1.4 5 5.2-1.4A10 10 0 1 0 12 2Z"/>',
		'pin'         => '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/>',
		'phone'       => '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.2 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6a1 1 0 0 1-.3 1l-2.2 2.2Z"/>',
		'mail'        => '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2Zm0 4-8 5-8-5V6l8 5 8-5v2Z"/>',
		'clock'       => '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.2 14.2L11 13V7h1.5v5.2l4.5 2.7-.8 1.3Z"/>',
	);
	if ( empty( $icons[ $name ] ) ) {
		return '';
	}
	return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' . $icons[ $name ] . '</svg>';
}
