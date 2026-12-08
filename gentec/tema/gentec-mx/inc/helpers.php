<?php
/**
 * Funciones auxiliares: idioma, traducción rápida, URLs de páginas, logo e iconos.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

/**
 * Idioma actual (es|en). Usa Polylang o WPML si están activos.
 */
function gtc_lang() {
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
function gtc_t( $es, $en ) {
	return ( 'en' === gtc_lang() ) ? $en : $es;
}

/**
 * URL de una página por su clave interna (_gtc_group) en el idioma actual.
 * Claves: home, nosotros, catalogo, medicinal, industrial, especiales, criogenia, servicios, blog, contacto, privacidad.
 */
function gtc_page_url( $group, $lang = null ) {
	$lang  = $lang ? $lang : gtc_lang();
	$cache = wp_cache_get( 'gtc_page_' . $group . '_' . $lang, 'gtc' );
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
				array( 'key' => '_gtc_group', 'value' => $group ),
				array( 'key' => '_gtc_lang', 'value' => $lang ),
			),
		)
	);
	$url = $q ? get_permalink( $q[0] ) : home_url( '/' );
	wp_cache_set( 'gtc_page_' . $group . '_' . $lang, $url, 'gtc' );
	return $url;
}

/**
 * Logo: usa el logo personalizado (Apariencia > Personalizar > Identidad) o el SVG del tema.
 */
function gtc_logo_html() {
	if ( has_custom_logo() ) {
		$id  = get_theme_mod( 'custom_logo' );
		$img = wp_get_attachment_image( $id, 'full', false, array( 'alt' => gtc_info( 'name' ), 'loading' => 'eager' ) );
	} else {
		$img = '<img src="' . esc_url( GTC_URI . 'assets/img/logo-gentec.png' ) . '" alt="' . esc_attr( gtc_info( 'name' ) ) . '" width="200" height="38" loading="eager">';
	}
	return '<a class="gtc-logo" href="' . esc_url( gtc_page_url( 'home' ) ) . '" rel="home">' . $img . '</a>';
}

/**
 * Iconos SVG en línea (redes y utilidades).
 */
function gtc_icon( $name ) {
	$icons = array(
		'facebook'    => '<path d="M14 9h3V5h-3c-2.8 0-4 1.7-4 4.3V11H7v4h3v9h4v-9h3l.6-4H14V9.6c0-.4.3-.6.6-.6Z"/>',
		'instagram'   => '<path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10Zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4ZM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4ZM21.9 7c-.1-1.6-.4-3-1.6-4.2S17.6 1.2 16 1.1C14.4 1 9.6 1 8 1.1 6.4 1.2 5 1.5 3.8 2.7S1.2 5.4 1.1 7C1 8.6 1 13.4 1.1 15c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.6.1 6.4.1 8 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.6.1-6.4 0-8Zm-2.1 9.9a3.3 3.3 0 0 1-1.8 1.8c-1.3.5-4.3.4-5.7.4s-4.4.1-5.7-.4a3.3 3.3 0 0 1-1.8-1.8c-.5-1.3-.4-4.3-.4-5.7s-.1-4.4.4-5.7A3.3 3.3 0 0 1 6.6 3.7C7.9 3.2 10.9 3.3 12.3 3.3s4.4-.1 5.7.4a3.3 3.3 0 0 1 1.8 1.8c.5 1.3.4 4.3.4 5.7s.1 4.4-.4 5.7Z"/>',
		'tiktok'      => '<path d="M19.6 6.7A4.8 4.8 0 0 1 16 2h-3.4v13.4a2.9 2.9 0 1 1-2-2.7V9.2a6.3 6.3 0 1 0 5.4 6.2V8.8a8.1 8.1 0 0 0 4.7 1.5V6.9l-1.1-.2Z"/>',
		'linkedin'    => '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3V9.5Zm6.5 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4V9.5Z"/>',
		'youtube'     => '<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8ZM9.7 15V9l5.8 3-5.8 3Z"/>',
		'download'    => '<path d="M12 16 6.5 10.5l1.4-1.4 3.1 3.1V3h2v9.2l3.1-3.1 1.4 1.4L12 16Zm-8 5v-6h2v4h12v-4h2v6H4Z"/>',
		'shield'      => '<path d="M12 2 4 5v6c0 5 3.4 9.7 8 11 4.6-1.3 8-6 8-11V5l-8-3Zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.9-4.9 1.4 1.4-6.3 6.3Z"/>',
		'truck'       => '<path d="M3 5h11v9h1.5l2-4H21l1 3v4h-2a2.5 2.5 0 0 1-5 0H9a2.5 2.5 0 0 1-5 0H2V6l1-1Zm3.5 11a1 1 0 1 0 0 2 1 1 0 0 0 0-2Zm11 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2Z"/>',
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

/**
 * URL de una imagen del tema: usa la copia de la Biblioteca de medios si ya se importó.
 */
function gtc_media_url( $file ) {
	$map = get_option( 'gtc_media_map', array() );
	if ( ! empty( $map[ $file ] ) ) {
		$u = wp_get_attachment_url( $map[ $file ] );
		if ( $u ) {
			return $u;
		}
	}
	$dir = file_exists( GTC_DIR . 'assets/img/' . $file ) ? 'assets/img/' : 'assets/productos/';
	return GTC_URI . $dir . $file;
}

/**
 * Nombre de cada línea del catálogo.
 */
function gtc_line_url( $group ) {
	if ( function_exists( 'gtc_term_by_group' ) ) {
		$t = gtc_term_by_group( $group );
		if ( $t ) {
			$link = get_term_link( $t );
			if ( ! is_wp_error( $link ) ) {
				return $link;
			}
		}
	}
	return gtc_page_url( 'catalogo' );
}

function gtc_line_label( $group ) {
	$l = array(
		'medicinal'  => array( 'Gases Medicinales', 'Medical Gases' ),
		'industrial' => array( 'Gases Industriales', 'Industrial Gases' ),
		'especiales' => array( 'Gases Especiales', 'Specialty Gases' ),
		'criogenia'  => array( 'Criogenia', 'Cryogenics' ),
	);
	return isset( $l[ $group ] ) ? gtc_t( $l[ $group ][0], $l[ $group ][1] ) : '';
}
