<?php
/**
 * SEO técnico: datos estructurados (Museum + TouristAttraction + FAQPage),
 * integración con Rank Math SEO Pro y respaldo si no hay plugin SEO.
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

/**
 * Entidad Museum (schema.org) con NAP, horario, geo y atracción turística.
 */
function mct_museum_schema() {
	$i    = mct_info();
	$lang = mct_lang();
	$same = array_values( array_filter( array( $i['facebook'], $i['instagram'], $i['tiktok'], $i['tripadvisor'] ) ) );
	$logo = has_custom_logo() ? wp_get_attachment_image_url( get_theme_mod( 'custom_logo' ), 'full' ) : MCT_URI . 'assets/img/logo-oficial-museo-de-cera.png';

	$schema = array(
		'@type'                     => array( 'Museum', 'TouristAttraction' ),
		'@id'                       => home_url( '/#museo' ),
		'name'                      => $i['name'],
		'alternateName'             => array( 'Museo de Cera Tijuana', 'Tijuana Wax Museum' ),
		'description'               => 'en' === $lang
			? 'Opened in 1993, the Tijuana Wax Museum is considered the second of its kind in Latin America, with more than 80 wax figures of historical characters, artists and film legends across ten halls.'
			: 'Inaugurado en 1993, el Museo de Cera de Tijuana es considerado el segundo de su tipo en Latinoamérica, con más de 80 figuras de cera de personajes históricos, artistas y leyendas del cine en diez salas.',
		'url'                       => home_url( '/' ),
		'logo'                      => $logo,
		'image'                     => MCT_URI . 'assets/img/fachada-museo-de-cera-tijuana.jpg',
		'telephone'                 => $i['phone_e164'],
		'email'                     => $i['email'],
		'foundingDate'              => $i['founded'],
		'priceRange'                => $i['price_range'],
		'isAccessibleForFree'       => false,
		'publicAccess'              => true,
		'touristType'               => array( 'Familias', 'Estudiantes', 'Turistas internacionales' ),
		'availableLanguage'         => array( 'es', 'en' ),
		'address'                   => array(
			'@type'           => 'PostalAddress',
			'streetAddress'   => $i['street'],
			'addressLocality' => $i['city'],
			'addressRegion'   => $i['region'],
			'postalCode'      => $i['zip'],
			'addressCountry'  => $i['country'],
		),
		'geo'                       => array(
			'@type'     => 'GeoCoordinates',
			'latitude'  => $i['lat'],
			'longitude' => $i['lng'],
		),
		'hasMap'                    => $i['maps_url'],
		// Horario de invierno; en verano cierra una hora más tarde (L–V 18:00, S–D 19:00).
		'openingHoursSpecification' => array(
			array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ),
				'opens'     => '10:00',
				'closes'    => '17:00',
			),
			array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => array( 'Saturday', 'Sunday' ),
				'opens'     => '10:00',
				'closes'    => '18:00',
			),
		),
	);
	if ( $same ) {
		$schema['sameAs'] = $same;
	}
	return apply_filters( 'mct_museum_schema', $schema );
}

/**
 * FAQPage a partir del meta `_mct_faq` (JSON: [{"q":"","a":""}]) de cada página.
 */
function mct_faq_schema() {
	if ( ! is_singular() ) {
		return null;
	}
	$raw = get_post_meta( get_the_ID(), '_mct_faq', true );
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
	return array(
		'@type'      => 'FAQPage',
		'@id'        => get_permalink() . '#faq',
		'mainEntity' => $items,
	);
}

if ( defined( 'RANK_MATH_VERSION' ) ) {
	/* Con Rank Math: añadimos nuestras entidades a su grafo JSON-LD. */
	add_filter(
		'rank_math/json_ld',
		function ( $data ) {
			$data['mctMuseum'] = mct_museum_schema();
			$faq               = mct_faq_schema();
			if ( $faq ) {
				$data['mctFaq'] = $faq;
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
			$graph = array( mct_museum_schema() );
			$faq   = mct_faq_schema();
			if ( $faq ) {
				$graph[] = $faq;
			}
			echo "\n<script type=\"application/ld+json\">" . wp_json_encode( array( '@context' => 'https://schema.org', '@graph' => $graph ), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";

			if ( is_singular() ) {
				$desc = get_post_meta( get_the_ID(), 'rank_math_description', true );
				if ( $desc ) {
					echo '<meta name="description" content="' . esc_attr( $desc ) . "\">\n";
					echo '<meta property="og:description" content="' . esc_attr( $desc ) . "\">\n";
				}
				echo '<meta property="og:title" content="' . esc_attr( get_the_title() ) . "\">\n";
				echo '<meta property="og:type" content="website">' . "\n";
				$img = get_the_post_thumbnail_url( null, 'full' );
				echo '<meta property="og:image" content="' . esc_url( $img ? $img : MCT_URI . 'assets/img/og-museo-de-cera-tijuana.jpg' ) . "\">\n";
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
			$hero = get_option( 'mct_hero_preload', MCT_URI . 'assets/img/fachada-museo-de-cera-tijuana.jpg' );
			echo '<link rel="preload" as="image" href="' . esc_url( $hero ) . '" fetchpriority="high">' . "\n";
		}
	},
	2
);
