<?php
/**
 * Shortcodes para usar dentro de Elementor (widget "Shortcode" o "Editor de texto").
 *
 * [mct_t es="Hola" en="Hello"]          Texto según idioma.
 * [mct_lang_switcher]                     Selector ES | EN.
 * [mct_info field="phone|email|address|hours"]
 * [mct_menu location="menu-1"]            Menú del idioma actual.
 * [mct_marquee]                            Marquesina animada de personajes.
 * [mct_header] / [mct_footer]              Header y footer del tema (para Theme Builder).
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

add_shortcode(
	'mct_t',
	function ( $atts ) {
		$a = shortcode_atts( array( 'es' => '', 'en' => '' ), $atts );
		return wp_kses_post( mct_t( $a['es'], $a['en'] ) );
	}
);

/**
 * Selector de idioma (usa Polylang; si no está activo muestra ES/EN estático).
 */
function mct_lang_switcher_html() {
	$out = '<nav class="mct-lang" aria-label="' . esc_attr( mct_t( 'Idioma', 'Language' ) ) . '">';
	if ( function_exists( 'pll_the_languages' ) ) {
		$langs = pll_the_languages( array( 'raw' => 1, 'hide_if_empty' => 0, 'hide_if_no_translation' => 0 ) );
		foreach ( (array) $langs as $l ) {
			$label = strtoupper( $l['slug'] );
			if ( ! empty( $l['current_lang'] ) ) {
				$out .= '<span class="is-current" aria-current="true">' . esc_html( $label ) . '</span>';
			} else {
				$out .= '<a href="' . esc_url( $l['url'] ) . '" hreflang="' . esc_attr( $l['locale'] ) . '" lang="' . esc_attr( $l['slug'] ) . '">' . esc_html( $label ) . '</a>';
			}
		}
	} else {
		$cur  = mct_lang();
		$out .= ( 'es' === $cur ) ? '<span class="is-current">ES</span>' : '<a href="' . esc_url( mct_page_url( 'home', 'es' ) ) . '" lang="es">ES</a>';
		$out .= ( 'en' === $cur ) ? '<span class="is-current">EN</span>' : '<a href="' . esc_url( mct_page_url( 'home', 'en' ) ) . '" lang="en">EN</a>';
	}
	return $out . '</nav>';
}
add_shortcode( 'mct_lang_switcher', 'mct_lang_switcher_html' );

add_shortcode(
	'mct_info',
	function ( $atts ) {
		$a = shortcode_atts( array( 'field' => 'phone', 'link' => 'yes' ), $atts );
		$i = mct_info();
		switch ( $a['field'] ) {
			case 'phone':
				return 'yes' === $a['link'] ? '<a href="tel:' . esc_attr( $i['phone_e164'] ) . '">' . esc_html( $i['phone'] ) . '</a>' : esc_html( $i['phone'] );
			case 'email':
				return 'yes' === $a['link'] ? '<a href="mailto:' . esc_attr( antispambot( $i['email'] ) ) . '">' . esc_html( antispambot( $i['email'] ) ) . '</a>' : esc_html( $i['email'] );
			case 'address':
				return esc_html( $i['street'] . ', ' . $i['colony'] . ', ' . $i['city'] . ', ' . $i['region_code'] . ' ' . $i['zip'] );
			case 'hours':
				return esc_html( mct_t( $i['hours_es'], $i['hours_en'] ) );
			default:
				return isset( $i[ $a['field'] ] ) && is_string( $i[ $a['field'] ] ) ? esc_html( $i[ $a['field'] ] ) : '';
		}
	}
);

add_shortcode(
	'mct_menu',
	function ( $atts ) {
		$a = shortcode_atts( array( 'location' => 'menu-1' ), $atts );
		return wp_nav_menu(
			array(
				'theme_location' => $a['location'],
				'container'      => 'nav',
				'container_class' => 'mct-nav',
				'fallback_cb'    => false,
				'echo'           => false,
				'depth'          => 2,
			)
		);
	}
);

add_shortcode(
	'mct_marquee',
	function ( $atts ) {
		$a     = shortcode_atts(
			array( 'items' => 'Moctezuma,Miguel Hidalgo,Emiliano Zapata,Benito Juárez,J.F. Kennedy,Gandhi,Juan Pablo II,Cantinflas,Marilyn Monroe,Pedro Infante,Elvis Presley,Drácula,El Hombre Lobo,Freddy Krueger' ),
			$atts
		);
		$items = array_filter( array_map( 'trim', explode( ',', $a['items'] ) ) );
		$out   = '<div class="mct-marquee" aria-hidden="true"><div class="mct-marquee__track">';
		foreach ( $items as $it ) {
			$out .= '<span class="mct-marquee__item">' . esc_html( $it ) . '</span>';
		}
		return $out . '</div></div>';
	}
);

add_shortcode(
	'mct_header',
	function () {
		ob_start();
		get_template_part( 'template-parts/header' );
		return ob_get_clean();
	}
);
add_shortcode(
	'mct_footer',
	function () {
		ob_start();
		get_template_part( 'template-parts/footer' );
		return ob_get_clean();
	}
);
