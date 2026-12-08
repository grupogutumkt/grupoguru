<?php
/**
 * Shortcodes para usar dentro de Elementor (widget "Shortcode" o "Editor de texto").
 *
 * [lvw_info field="phone|email|address|hours|sla"]
 * [lvw_menu location="menu-1"]
 * [lvw_marquee items="Internet dedicado,Fibra óptica,..."]
 * [lvw_header] / [lvw_footer]   Header y footer del tema (para Theme Builder).
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

add_shortcode(
	'lvw_info',
	function ( $atts ) {
		$a = shortcode_atts( array( 'field' => 'phone', 'link' => 'yes' ), $atts );
		$i = lvw_info();
		switch ( $a['field'] ) {
			case 'phone':
				return 'yes' === $a['link'] ? '<a href="tel:' . esc_attr( $i['phone_e164'] ) . '">' . esc_html( $i['phone'] ) . '</a>' : esc_html( $i['phone'] );
			case 'email':
				return 'yes' === $a['link'] ? '<a href="mailto:' . esc_attr( antispambot( $i['email'] ) ) . '">' . esc_html( antispambot( $i['email'] ) ) . '</a>' : esc_html( $i['email'] );
			case 'address':
				return esc_html( $i['street'] . ', ' . $i['colony'] . ', ' . $i['zip'] . ' ' . $i['city'] . ', ' . $i['region_code'] . ' México' );
			default:
				return isset( $i[ $a['field'] ] ) && is_string( $i[ $a['field'] ] ) ? esc_html( $i[ $a['field'] ] ) : '';
		}
	}
);

add_shortcode(
	'lvw_menu',
	function ( $atts ) {
		$a = shortcode_atts( array( 'location' => 'menu-1' ), $atts );
		return wp_nav_menu(
			array(
				'theme_location'  => $a['location'],
				'container'       => 'nav',
				'container_class' => 'lvw-nav',
				'fallback_cb'     => false,
				'echo'            => false,
				'depth'           => 2,
			)
		);
	}
);

function lvw_marquee_html( $items = '' ) {
	$items = $items ? $items : 'Internet dedicado,Internet simétrico,Fibra óptica,Enlaces por microondas,Internet satelital,Telefonía IP (SIP),SLA ' . lvw_info( 'sla' ) . ',Soporte 24/7,Smart Wi-Fi,Videovigilancia,Cloud';
	$list  = array_filter( array_map( 'trim', explode( ',', $items ) ) );
	$out   = '<div class="lvw-marquee" aria-hidden="true"><div class="lvw-marquee__track">';
	foreach ( $list as $it ) {
		$out .= '<span class="lvw-marquee__item">' . esc_html( $it ) . '</span>';
	}
	return $out . '</div></div>';
}
add_shortcode(
	'lvw_marquee',
	function ( $atts ) {
		$a = shortcode_atts( array( 'items' => '' ), $atts );
		return lvw_marquee_html( $a['items'] );
	}
);

add_shortcode(
	'lvw_header',
	function () {
		ob_start();
		get_template_part( 'template-parts/header' );
		return ob_get_clean();
	}
);
add_shortcode(
	'lvw_footer',
	function () {
		ob_start();
		get_template_part( 'template-parts/footer' );
		return ob_get_clean();
	}
);
