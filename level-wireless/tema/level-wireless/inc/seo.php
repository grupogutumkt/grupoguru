<?php
/**
 * SEO técnico: datos estructurados (ProfessionalService / Service / FAQPage),
 * integración con Rank Math SEO Pro y respaldo si no hay plugin SEO.
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

/**
 * Entidad de negocio local (schema.org ProfessionalService) con NAP y horario.
 * Con Rank Math sólo se usa como respaldo; su SEO Local ya publica la organización.
 */
function lvw_business_schema() {
	$i    = lvw_info();
	$same = array_values( array_filter( array( $i['facebook'], $i['instagram'], $i['linkedin'] ) ) );
	$s    = array(
		'@type'                     => array( 'ProfessionalService', 'Organization' ),
		'@id'                       => home_url( '/#organization' ),
		'name'                      => $i['name'],
		'description'               => 'Proveedor de internet dedicado y simétrico, fibra óptica, enlaces por microondas, internet satelital y telefonía IP (SIP) para empresas en Tijuana y toda la República Mexicana.',
		'url'                       => home_url( '/' ),
		'logo'                      => LVW_URI . 'assets/img/logo-level-wireless.png',
		'image'                     => LVW_URI . 'assets/img/og-level-wireless.jpg',
		'telephone'                 => $i['phone_e164'],
		'email'                     => $i['email'],
		'foundingDate'              => $i['founded'],
		'areaServed'                => array( '@type' => 'Country', 'name' => 'México' ),
		'knowsAbout'                => array( 'Internet dedicado', 'Internet simétrico', 'Fibra óptica', 'Enlaces por microondas', 'Internet satelital', 'Telefonía IP', 'Troncales SIP', 'Videovigilancia', 'Redes empresariales' ),
		'address'                   => array(
			'@type'           => 'PostalAddress',
			'streetAddress'   => $i['street'] . ', ' . $i['colony'],
			'addressLocality' => $i['city'],
			'addressRegion'   => $i['region'],
			'postalCode'      => $i['zip'],
			'addressCountry'  => $i['country'],
		),
		'openingHoursSpecification' => array(
			array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ),
				'opens'     => '09:00',
				'closes'    => '18:00',
			),
		),
	);
	if ( $i['lat'] && $i['lng'] ) {
		$s['geo'] = array( '@type' => 'GeoCoordinates', 'latitude' => $i['lat'], 'longitude' => $i['lng'] );
	}
	if ( $same ) {
		$s['sameAs'] = $same;
	}
	return apply_filters( 'lvw_business_schema', $s );
}

/**
 * Service a partir del meta `_lvw_service` (JSON: {"name":"","type":"","desc":""}).
 */
function lvw_service_schema() {
	if ( ! is_singular( 'page' ) ) {
		return null;
	}
	$raw = get_post_meta( get_the_ID(), '_lvw_service', true );
	$svc = $raw ? json_decode( $raw, true ) : null;
	if ( ! $svc ) {
		return null;
	}
	return array(
		'@type'       => 'Service',
		'@id'         => get_permalink() . '#service',
		'name'        => $svc['name'],
		'serviceType' => $svc['type'],
		'description' => $svc['desc'],
		'url'         => get_permalink(),
		'areaServed'  => array(
			array( '@type' => 'City', 'name' => 'Tijuana' ),
			array( '@type' => 'State', 'name' => 'Baja California' ),
			array( '@type' => 'Country', 'name' => 'México' ),
		),
		'audience'    => array( '@type' => 'BusinessAudience', 'name' => 'Empresas y PyMEs' ),
		'provider'    => array( '@id' => home_url( '/#organization' ) ),
	);
}

/**
 * FAQPage a partir del meta `_lvw_faq` (JSON: [{"q":"","a":""}]) de cada página.
 */
function lvw_faq_schema() {
	if ( ! is_singular() ) {
		return null;
	}
	$raw = get_post_meta( get_the_ID(), '_lvw_faq', true );
	$faq = $raw ? json_decode( $raw, true ) : null;
	if ( ! $faq ) {
		return null;
	}
	$items = array();
	foreach ( $faq as $f ) {
		$items[] = array(
			'@type'          => 'Question',
			'name'           => $f['q'],
			'acceptedAnswer' => array( '@type' => 'Answer', 'text' => $f['a'] ),
		);
	}
	return array( '@type' => 'FAQPage', '@id' => get_permalink() . '#faq', 'mainEntity' => $items );
}

if ( defined( 'RANK_MATH_VERSION' ) ) {
	/* Con Rank Math: añadimos Service y FAQPage a su grafo JSON-LD. */
	add_filter(
		'rank_math/json_ld',
		function ( $data ) {
			$svc = lvw_service_schema();
			if ( $svc ) {
				$data['lvwService'] = $svc;
			}
			$faq = lvw_faq_schema();
			if ( $faq ) {
				$data['lvwFaq'] = $faq;
			}
			return $data;
		},
		99
	);
} else {
	/* Sin plugin SEO: JSON-LD, meta description y Open Graph básicos. */
	add_action(
		'wp_head',
		function () {
			$graph = array_values( array_filter( array( lvw_business_schema(), lvw_service_schema(), lvw_faq_schema() ) ) );
			echo "\n<script type=\"application/ld+json\">" . wp_json_encode( array( '@context' => 'https://schema.org', '@graph' => $graph ), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";
			if ( is_singular() ) {
				$desc = get_post_meta( get_the_ID(), 'rank_math_description', true );
				if ( $desc ) {
					echo '<meta name="description" content="' . esc_attr( $desc ) . "\">\n";
					echo '<meta property="og:description" content="' . esc_attr( $desc ) . "\">\n";
				}
				echo '<meta property="og:title" content="' . esc_attr( get_the_title() ) . "\">\n";
				echo '<meta property="og:type" content="website">' . "\n";
				echo '<meta property="og:locale" content="es_MX">' . "\n";
				$img = get_the_post_thumbnail_url( null, 'full' );
				echo '<meta property="og:image" content="' . esc_url( $img ? $img : LVW_URI . 'assets/img/og-level-wireless.jpg' ) . "\">\n";
			}
		},
		5
	);
}

/* Precarga de la primera imagen del hero en la portada (mejor LCP). */
add_action(
	'wp_head',
	function () {
		if ( is_front_page() ) {
			$hero = get_option( 'lvw_hero_preload', LVW_URI . 'assets/img/internet-empresarial-tijuana-red-de-datos.jpg' );
			echo '<link rel="preload" as="image" href="' . esc_url( $hero ) . '" fetchpriority="high">' . "\n";
		}
	},
	2
);
