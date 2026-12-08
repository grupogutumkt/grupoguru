<?php
/**
 * SEO técnico: datos estructurados (Organization + LocalBusiness, Product,
 * FAQPage, BreadcrumbList), integración con Rank Math SEO Pro y respaldo sin plugin.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

/**
 * Entidad de la empresa (distribuidor autorizado GENTEC® en México).
 */
function gtc_org_schema() {
	$i    = gtc_info();
	$lang = gtc_lang();
	$same = array_values( array_filter( array( $i['facebook'], $i['instagram'], $i['linkedin'], $i['youtube'], $i['catalog_url'] ) ) );
	$logo = has_custom_logo() ? wp_get_attachment_image_url( get_theme_mod( 'custom_logo' ), 'full' ) : gtc_media_url( 'logo-gentec.png' );

	$schema = array(
		'@type'                     => array( 'Organization', 'LocalBusiness', 'WholesaleStore' ),
		'@id'                       => home_url( '/#gentec' ),
		'name'                      => $i['name'],
		'alternateName'             => array( 'GENTEC', 'GENTEC Tijuana', $i['legal'] ),
		'description'               => 'en' === $lang
			? 'Authorized GENTEC® (Genstar Technologies) dealer in Mexico: equipment, systems and accessories for medical, industrial, specialty and cryogenic gases. Factory-direct prices and nationwide shipping from Tijuana, Baja California.'
			: 'Distribuidor autorizado GENTEC® (Genstar Technologies) en México: equipos, sistemas y accesorios para gases medicinales, industriales, especiales y criogénicos. Precios directos de fábrica y envíos a toda la República desde Tijuana, Baja California.',
		'url'                       => home_url( '/' ),
		'logo'                      => $logo,
		'image'                     => gtc_media_url( 'og-gentec-mexico.jpg' ),
		'telephone'                 => $i['phone_e164'],
		'email'                     => $i['email'],
		'priceRange'                => '$$',
		'areaServed'                => array( '@type' => 'Country', 'name' => 'México' ),
		'knowsAbout'                => array( 'Gases medicinales', 'Manifolds para oxígeno', 'Reguladores de presión', 'Gases especiales de alta pureza', 'Criogenia', 'Soldadura oxiacetilénica', 'Oxicorte', 'Compresores de aire medicinal', 'NOM-016-SSA3' ),
		'brand'                     => array( '@type' => 'Brand', 'name' => 'GENTEC®' ),
		'address'                   => array(
			'@type'           => 'PostalAddress',
			'streetAddress'   => $i['street'] . ', ' . $i['colony'],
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
		'contactPoint'              => array(
			array(
				'@type'             => 'ContactPoint',
				'telephone'         => $i['phone_e164'],
				'contactType'       => 'sales',
				'areaServed'        => 'MX',
				'availableLanguage' => array( 'Spanish', 'English' ),
			),
		),
		'openingHoursSpecification' => array(
			array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ),
				'opens'     => '08:00',
				'closes'    => '18:00',
			),
			array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => 'Saturday',
				'opens'     => '08:00',
				'closes'    => '13:00',
			),
		),
	);
	if ( $same ) {
		$schema['sameAs'] = $same;
	}
	return apply_filters( 'gtc_org_schema', $schema );
}

/**
 * Product para cada ficha del catálogo (sin precio: venta por cotización).
 */
function gtc_product_schema() {
	if ( ! is_singular( 'producto' ) ) {
		return null;
	}
	$id    = get_the_ID();
	$model = get_post_meta( $id, '_gtc_modelo', true );
	$terms = get_the_terms( $id, 'linea_producto' );
	$img   = get_the_post_thumbnail_url( $id, 'full' );
	if ( ! $img ) {
		$f   = get_post_meta( $id, '_gtc_featured', true );
		$img = $f ? gtc_media_url( $f ) : '';
	}
	$p = array(
		'@type'        => 'Product',
		'@id'          => get_permalink() . '#product',
		'name'         => get_the_title(),
		'description'  => wp_strip_all_tags( get_the_excerpt() ),
		'url'          => get_permalink(),
		'brand'        => array( '@type' => 'Brand', 'name' => 'GENTEC®' ),
		'manufacturer' => array( '@type' => 'Organization', 'name' => 'Genstar Technologies' ),
		'seller'       => array( '@id' => home_url( '/#gentec' ) ),
	);
	if ( $img ) {
		$p['image'] = $img;
	}
	if ( $model ) {
		$p['model'] = $model;
		$p['mpn']   = trim( explode( ',', $model )[0] );
	}
	if ( $terms && ! is_wp_error( $terms ) ) {
		$p['category'] = $terms[0]->name;
	}
	return $p;
}

/**
 * FAQPage a partir del meta `_gtc_faq` (JSON: [{"q":"","a":""}]).
 */
function gtc_faq_schema() {
	if ( ! is_singular() ) {
		return null;
	}
	$raw = get_post_meta( get_the_ID(), '_gtc_faq', true );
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
	add_filter(
		'rank_math/json_ld',
		function ( $data ) {
			$data['gtcOrg'] = gtc_org_schema();
			$prod           = gtc_product_schema();
			if ( $prod ) {
				$data['gtcProduct'] = $prod;
			}
			$faq = gtc_faq_schema();
			if ( $faq ) {
				$data['gtcFaq'] = $faq;
			}
			return $data;
		},
		99
	);
	/* Variables de Rank Math para usar en plantillas de títulos: %gtc_modelo% */
	add_action(
		'rank_math/vars/register_extra_replacements',
		function () {
			if ( function_exists( 'rank_math_register_var_replacement' ) ) {
				rank_math_register_var_replacement(
					'gtc_modelo',
					array(
						'name'        => 'Modelo GENTEC',
						'description' => 'Modelo / serie del producto',
						'variable'    => 'gtc_modelo',
						'example'     => 'FM197B',
					),
					function () {
						return is_singular( 'producto' ) ? (string) get_post_meta( get_the_ID(), '_gtc_modelo', true ) : '';
					}
				);
			}
		}
	);
} else {
	add_action(
		'wp_head',
		function () {
			$graph = array( gtc_org_schema() );
			foreach ( array( gtc_product_schema(), gtc_faq_schema() ) as $x ) {
				if ( $x ) {
					$graph[] = $x;
				}
			}
			echo "\n<script type=\"application/ld+json\">" . wp_json_encode( array( '@context' => 'https://schema.org', '@graph' => $graph ), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";

			$desc = '';
			if ( is_singular() ) {
				$desc = get_post_meta( get_the_ID(), 'rank_math_description', true );
			} elseif ( is_tax( 'linea_producto' ) ) {
				$desc = wp_trim_words( wp_strip_all_tags( term_description() ), 28 );
			}
			if ( $desc ) {
				echo '<meta name="description" content="' . esc_attr( $desc ) . "\">\n";
				echo '<meta property="og:description" content="' . esc_attr( $desc ) . "\">\n";
			}
			echo '<meta property="og:title" content="' . esc_attr( wp_get_document_title() ) . "\">\n";
			echo '<meta property="og:type" content="' . ( is_singular( 'producto' ) ? 'product' : 'website' ) . "\">\n";
			$img = is_singular() ? get_the_post_thumbnail_url( null, 'full' ) : '';
			echo '<meta property="og:image" content="' . esc_url( $img ? $img : gtc_media_url( 'og-gentec-mexico.jpg' ) ) . "\">\n";
		},
		5
	);
}

/* Precarga de la primera imagen del slider en la portada (mejor LCP). */
add_action(
	'wp_head',
	function () {
		if ( is_front_page() ) {
			echo '<link rel="preload" as="image" href="' . esc_url( gtc_media_url( 'hero-gases-medicinales-hospital.jpg' ) ) . '" fetchpriority="high">' . "\n";
		}
	},
	2
);
