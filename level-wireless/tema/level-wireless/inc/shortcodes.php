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

/**
 * Carrusel de servicios: [lvw_servicios_carrusel]
 * Tarjetas con fotografía, número, título y descripción; Swiper con barra de progreso y flechas.
 */
function lvw_services_list() {
	return array(
		array( 'centro-de-datos-internet-dedicado.jpg', 'Internet dedicado y simétrico', 'Ancho de banda exclusivo, misma velocidad de subida y bajada, IP fija y SLA de 99.85%.', 'internet-dedicado-empresarial' ),
		array( 'internet-por-fibra-optica-empresas.jpg', 'Internet por fibra óptica', 'Conectividad escalable y de latencia ultra baja para aplicaciones críticas y la nube.', 'internet-fibra-optica-empresarial' ),
		array( 'enlace-por-microondas-torre-tijuana.jpg', 'Enlaces por microondas', 'Alta disponibilidad donde no llega la fibra, instalado en días, no en meses.', 'enlaces-por-microondas' ),
		array( 'internet-satelital-empresarial-mexico.jpg', 'Internet satelital', 'Alta velocidad y baja latencia en cualquier punto de la República Mexicana.', 'internet-satelital-empresarial' ),
		array( 'telefonia-ip-sip-oficina-empresarial.jpg', 'Telefonía IP (SIP)', 'Troncales SIP, conmutador en la nube y números locales para tu equipo.', 'telefonia-ip-sip-empresas' ),
		array( 'videovigilancia-ip-empresas-tijuana.jpg', 'Redes, Wi-Fi y videovigilancia', 'Cableado estructurado, Smart Wi-Fi y videovigilancia IP para operar sin límites.', 'soluciones-empresariales' ),
	);
}

function lvw_services_carousel_html() {
	$list  = lvw_services_list();
	$total = count( $list );
	$arrow = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>';
	$out   = '<div class="lvw-svc-carousel"><div class="swiper"><div class="swiper-wrapper">';
	foreach ( $list as $i => $s ) {
		$out .= sprintf(
			'<a class="swiper-slide lvw-svc-slide" href="%1$s"><img src="%2$s" alt="%3$s" loading="lazy" decoding="async"><span class="lvw-svc-slide__go">%4$s</span><span class="lvw-svc-slide__body"><span class="lvw-svc-slide__num">%5$02d <i>/ %6$02d</i></span><span class="lvw-svc-slide__title">%3$s</span><span class="lvw-svc-slide__text">%7$s</span></span></a>',
			esc_url( home_url( '/' . $s[3] . '/' ) ),
			esc_url( LVW_URI . 'assets/img/' . $s[0] ),
			esc_html( $s[1] ),
			$arrow,
			$i + 1,
			$total,
			esc_html( $s[2] )
		);
	}
	$chev = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>';
	$out .= '</div></div><div class="lvw-svc-carousel__bar"><div class="lvw-svc-carousel__progress"></div><div class="lvw-svc-carousel__nav">';
	$out .= '<button type="button" class="lvw-svc-carousel__prev" aria-label="Servicio anterior">' . sprintf( $chev, 'm15 18-6-6 6-6' ) . '</button>';
	$out .= '<button type="button" class="lvw-svc-carousel__next" aria-label="Servicio siguiente">' . sprintf( $chev, 'm9 18 6-6-6-6' ) . '</button>';
	return $out . '</div></div></div>';
}
add_shortcode( 'lvw_servicios_carrusel', 'lvw_services_carousel_html' );

/**
 * Tarjeta de ubicación: [lvw_mapa_oficinas]
 * Mapa ilustrado (imagen del tema) con pin animado, dirección y accesos a Google Maps, Waze y WhatsApp.
 * No usa iframes: siempre carga, es más rápida y no instala cookies de terceros.
 */
function lvw_wa_url( $msg = 'Hola Level Wireless, quiero cotizar internet para mi empresa.' ) {
	$n = preg_replace( '/\D+/', '', (string) lvw_info( 'whatsapp' ) );
	return $n ? 'https://wa.me/' . $n . '?text=' . rawurlencode( $msg ) : '';
}

function lvw_office_map_html() {
	$i     = lvw_info();
	$q     = rawurlencode( $i['street'] . ', ' . $i['colony'] . ', ' . $i['zip'] . ' ' . $i['city'] . ', ' . $i['region_code'] );
	$waze  = 'https://waze.com/ul?q=' . $q . '&navigate=yes';
	$wa    = lvw_wa_url( 'Hola Level Wireless, quiero visitar sus oficinas.' );
	$ext   = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>';
	$out   = '<div class="lvw-mapcard">';
	$out  .= sprintf(
		'<img class="lvw-mapcard__bg" src="%s" alt="%s" width="1400" height="920" loading="lazy" decoding="async">',
		esc_url( LVW_URI . 'assets/img/mapa-oficinas-level-wireless-tijuana.jpg' ),
		esc_attr__( 'Mapa de ubicación de las oficinas de Level Wireless en Tijuana', 'level-wireless' )
	);
	$out .= '<a class="lvw-mapcard__pin" href="' . esc_url( $i['maps_url'] ) . '" target="_blank" rel="noopener" aria-label="' . esc_attr__( 'Ver en Google Maps', 'level-wireless' ) . '"><span class="lvw-mapcard__tag">' . esc_html( $i['name'] ) . '</span><i></i></a>';
	$out .= '<div class="lvw-mapcard__info"><b>' . esc_html( $i['street'] ) . '</b><span>' . esc_html( $i['colony'] . ', ' . $i['zip'] . ' ' . $i['city'] . ', ' . $i['region_code'] ) . '</span>';
	$out .= '<div class="lvw-mapcard__links">';
	$out .= '<a href="' . esc_url( $i['maps_url'] ) . '" target="_blank" rel="noopener">Google Maps ' . $ext . '</a>';
	$out .= '<a href="' . esc_url( $waze ) . '" target="_blank" rel="noopener">Waze ' . $ext . '</a>';
	if ( $wa ) {
		$out .= '<a class="is-wa" href="' . esc_url( $wa ) . '" target="_blank" rel="noopener">WhatsApp ' . $ext . '</a>';
	}
	return $out . '</div></div></div>';
}
add_shortcode( 'lvw_mapa_oficinas', 'lvw_office_map_html' );
