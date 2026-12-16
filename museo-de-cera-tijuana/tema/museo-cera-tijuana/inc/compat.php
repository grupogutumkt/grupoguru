<?php
/**
 * Compatibilidad y respaldos.
 *
 * 1. Si aún no se ejecutó "Apariencia → Museo de Cera: Configuración", las páginas
 *    importadas todavía apuntan a las imágenes de ejemplo (mct-assets.local). Este
 *    filtro las sustituye al vuelo por las fotos incluidas en el tema, tanto en el
 *    HTML como en el CSS que genera Elementor, para que el sitio nunca se vea sin fotos.
 * 2. Evita la meta description duplicada de Hello Elementor (la gestiona Rank Math o el tema).
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

function mct_swap_placeholder_urls( $raw ) {
	if ( ! is_string( $raw ) || false === strpos( $raw, 'mct-assets.local' ) ) {
		return $raw;
	}
	$base = MCT_URI . 'assets/img/';
	return str_replace(
		array( 'https://mct-assets.local/img/', 'https:\/\/mct-assets.local\/img\/' ),
		array( $base, str_replace( '/', '\/', $base ) ),
		$raw
	);
}

add_filter(
	'get_post_metadata',
	function ( $value, $object_id, $meta_key, $single ) {
		// La herramienta de configuración necesita leer las URLs originales.
		if ( '_elementor_data' !== $meta_key || ! empty( $GLOBALS['mct_running_setup'] ) ) {
			return $value;
		}
		static $busy = false;
		if ( $busy ) {
			return $value;
		}
		$busy = true;
		$raw  = get_post_meta( $object_id, '_elementor_data', true );
		$busy = false;
		if ( ! is_string( $raw ) || false === strpos( $raw, 'mct-assets.local' ) ) {
			return $value;
		}
		$fixed = mct_swap_placeholder_urls( $raw );
		return $single ? $fixed : array( $fixed );
	},
	10,
	4
);

/* Red de seguridad para cualquier HTML o CSS ya generado con las URLs de ejemplo. */
add_filter( 'elementor/frontend/the_content', 'mct_swap_placeholder_urls', 99 );
add_filter( 'the_content', 'mct_swap_placeholder_urls', 99 );

/* Una sola meta description. */
add_action(
	'after_setup_theme',
	function () {
		remove_action( 'wp_head', 'hello_elementor_add_description_meta_tag' );
	},
	20
);
