<?php
/**
 * Shortcodes para usar dentro de Elementor (widget "Shortcode" o "Editor de texto").
 *
 * [gtc_t es="Hola" en="Hello"]          Texto según idioma.
 * [gtc_lang_switcher]                     Selector ES | EN.
 * [gtc_info field="phone|email|address|hours"]
 * [gtc_menu location="menu-1"]            Menú del idioma actual.
 * [gtc_marquee items="A,B"]               Marquesina animada (gases / productos).
 * [gtc_lineas]                             Tarjetas de las 4 líneas del catálogo.
 * [gtc_categorias linea="linea-medicinal"]  Tarjetas de categorías de una línea.
 * [gtc_productos categoria="slug" limit="8"] Rejilla de productos.
 * [gtc_buscador]                           Buscador del catálogo.
 * [gtc_header] / [gtc_footer]              Header y footer del tema (para Theme Builder).
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

add_shortcode(
	'gtc_t',
	function ( $atts ) {
		$a = shortcode_atts( array( 'es' => '', 'en' => '' ), $atts );
		return wp_kses_post( gtc_t( $a['es'], $a['en'] ) );
	}
);

/**
 * Selector de idioma (usa Polylang; si no está activo muestra ES/EN estático).
 */
function gtc_lang_switcher_html() {
	$out = '<nav class="gtc-lang" aria-label="' . esc_attr( gtc_t( 'Idioma', 'Language' ) ) . '">';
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
		$cur  = gtc_lang();
		$out .= ( 'es' === $cur ) ? '<span class="is-current">ES</span>' : '<a href="' . esc_url( gtc_page_url( 'home', 'es' ) ) . '" lang="es">ES</a>';
		$out .= ( 'en' === $cur ) ? '<span class="is-current">EN</span>' : '<a href="' . esc_url( gtc_page_url( 'home', 'en' ) ) . '" lang="en">EN</a>';
	}
	return $out . '</nav>';
}
add_shortcode( 'gtc_lang_switcher', 'gtc_lang_switcher_html' );

add_shortcode(
	'gtc_info',
	function ( $atts ) {
		$a = shortcode_atts( array( 'field' => 'phone', 'link' => 'yes' ), $atts );
		$i = gtc_info();
		switch ( $a['field'] ) {
			case 'phone':
				return 'yes' === $a['link'] ? '<a href="tel:' . esc_attr( $i['phone_e164'] ) . '">' . esc_html( $i['phone'] ) . '</a>' : esc_html( $i['phone'] );
			case 'email':
				return 'yes' === $a['link'] ? '<a href="mailto:' . esc_attr( antispambot( $i['email'] ) ) . '">' . esc_html( antispambot( $i['email'] ) ) . '</a>' : esc_html( $i['email'] );
			case 'address':
				return esc_html( $i['street'] . ', ' . $i['colony'] . ', ' . $i['city'] . ', ' . $i['region_code'] . ' ' . $i['zip'] );
			case 'whatsapp':
				return '<a href="https://wa.me/' . esc_attr( $i['whatsapp'] ) . '" target="_blank" rel="noopener">' . esc_html( $i['phone'] ) . '</a>';
			case 'hours':
				return esc_html( gtc_t( $i['hours_es'], $i['hours_en'] ) );
			default:
				return isset( $i[ $a['field'] ] ) && is_string( $i[ $a['field'] ] ) ? esc_html( $i[ $a['field'] ] ) : '';
		}
	}
);

add_shortcode(
	'gtc_menu',
	function ( $atts ) {
		$a = shortcode_atts( array( 'location' => 'menu-1' ), $atts );
		return wp_nav_menu(
			array(
				'theme_location' => $a['location'],
				'container'      => 'nav',
				'container_class' => 'gtc-nav',
				'fallback_cb'    => false,
				'echo'           => false,
				'depth'          => 2,
			)
		);
	}
);

add_shortcode(
	'gtc_marquee',
	function ( $atts ) {
		$a     = shortcode_atts(
			array( 'items' => 'Oxígeno O₂,Aire medicinal,Óxido nitroso N₂O,Vacío,Nitrógeno N₂,Argón Ar,Helio He,CO₂,Hidrógeno H₂,Acetileno,LN₂ · LAr · LNG,Gases de alta pureza' ),
			$atts
		);
		$items = array_filter( array_map( 'trim', explode( ',', $a['items'] ) ) );
		$out   = '<div class="gtc-marquee" aria-hidden="true"><div class="gtc-marquee__track">';
		foreach ( $items as $it ) {
			$out .= '<span class="gtc-marquee__item">' . esc_html( $it ) . '</span>';
		}
		return $out . '</div></div>';
	}
);

add_shortcode(
	'gtc_header',
	function () {
		ob_start();
		get_template_part( 'template-parts/header' );
		return ob_get_clean();
	}
);
add_shortcode(
	'gtc_footer',
	function () {
		ob_start();
		get_template_part( 'template-parts/footer' );
		return ob_get_clean();
	}
);

/* ---------------------------------------------------------------- catálogo */
function gtc_lang_terms( $args ) {
	$args = wp_parse_args( $args, array( 'taxonomy' => 'linea_producto', 'hide_empty' => false, 'orderby' => 'term_order' ) );
	if ( function_exists( 'pll_current_language' ) ) {
		$args['lang'] = gtc_lang();
	} else {
		$args['meta_query'] = array( array( 'key' => '_gtc_lang', 'value' => gtc_lang() ) ); // phpcs:ignore
	}
	$t = get_terms( $args );
	if ( is_wp_error( $t ) ) {
		return array();
	}
	usort(
		$t,
		function ( $a, $b ) {
			return (int) get_term_meta( $a->term_id, '_gtc_order', true ) - (int) get_term_meta( $b->term_id, '_gtc_order', true );
		}
	);
	return $t;
}

function gtc_term_by_group( $group ) {
	foreach ( gtc_lang_terms( array( 'meta_query' => array( array( 'key' => '_gtc_group', 'value' => $group ) ) ) ) as $t ) { // phpcs:ignore
		return $t;
	}
	return null;
}

add_shortcode(
	'gtc_lineas',
	function () {
		$out = '<div class="gtc-lines gtc-stagger">';
		foreach ( gtc_lang_terms( array( 'parent' => 0 ) ) as $i => $t ) {
			$hero = get_term_meta( $t->term_id, '_gtc_hero', true );
			$out .= '<a class="gtc-line gtc-tilt" href="' . esc_url( get_term_link( $t ) ) . '">';
			$out .= '<span class="gtc-line__bg" style="background-image:url(\'' . esc_url( gtc_media_url( $hero ) ) . '\')"></span>';
			$out .= '<span class="gtc-line__num">0' . ( $i + 1 ) . '</span>';
			$out .= '<span class="gtc-line__title">' . esc_html( $t->name ) . '</span>';
			$out .= '<span class="gtc-line__text">' . esc_html( wp_trim_words( wp_strip_all_tags( $t->description ), 22 ) ) . '</span>';
			$out .= '<span class="gtc-line__more">' . esc_html( gtc_t( 'Explorar línea', 'Explore line' ) ) . ' →</span></a>';
		}
		return $out . '</div>';
	}
);

add_shortcode(
	'gtc_categorias',
	function ( $atts ) {
		$a    = shortcode_atts( array( 'linea' => '' ), $atts );
		$line = gtc_term_by_group( $a['linea'] );
		if ( ! $line ) {
			return '';
		}
		$out = '<div class="gtc-cgrid gtc-stagger">';
		foreach ( gtc_lang_terms( array( 'parent' => $line->term_id ) ) as $t ) {
			$out .= gtc_term_card( $t );
		}
		return $out . '</div>';
	}
);

add_shortcode(
	'gtc_productos',
	function ( $atts ) {
		$a    = shortcode_atts( array( 'categoria' => '', 'limit' => 8, 'destacados' => '' ), $atts );
		$args = array(
			'post_type'      => 'producto',
			'posts_per_page' => (int) $a['limit'],
			'orderby'        => 'menu_order title',
			'order'          => 'ASC',
		);
		if ( ! function_exists( 'pll_current_language' ) ) {
			$args['meta_query'] = array( array( 'key' => '_gtc_lang', 'value' => gtc_lang() ) ); // phpcs:ignore
		}
		if ( $a['categoria'] ) {
			$t = gtc_term_by_group( $a['categoria'] );
			if ( $t ) {
				$args['tax_query'] = array( array( 'taxonomy' => 'linea_producto', 'terms' => $t->term_id ) ); // phpcs:ignore
			}
		}
		if ( $a['destacados'] ) {
			$args['meta_key']   = '_gtc_destacado'; // phpcs:ignore
			$args['meta_value'] = '1'; // phpcs:ignore
		}
		$out = '<div class="gtc-pgrid gtc-stagger">';
		foreach ( get_posts( $args ) as $p ) {
			$out .= gtc_product_card( $p );
		}
		return $out . '</div>';
	}
);

add_shortcode(
	'gtc_buscador',
	function () {
		return '<form class="gtc-search" role="search" method="get" action="' . esc_url( home_url( '/' ) ) . '"><input type="hidden" name="post_type" value="producto"><label class="screen-reader-text" for="gtc-s">' . esc_html( gtc_t( 'Buscar en el catálogo', 'Search the catalog' ) ) . '</label><input id="gtc-s" type="search" name="s" placeholder="' . esc_attr( gtc_t( 'Busca por producto, modelo o serie (ej. FM197, manifold, regulador)…', 'Search by product, model or series (e.g. FM197, manifold, regulator)…' ) ) . '"><button type="submit" class="gtc-btn">' . esc_html( gtc_t( 'Buscar', 'Search' ) ) . '</button></form>';
	}
);
