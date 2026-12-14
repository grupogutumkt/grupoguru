<?php
/**
 * Configuración en un clic (Apariencia → Level Wireless: Configuración).
 *
 * Ejecutar DESPUÉS de importar el XML (Herramientas → Importar → WordPress):
 *  1. Sube las imágenes del tema a la Biblioteca de medios (con ALT SEO).
 *  2. Sustituye las imágenes de ejemplo dentro de las páginas de Elementor.
 *  3. Asigna imágenes destacadas.
 *  4. Crea el menú principal (con submenú de Servicios) y el menú del pie.
 *  5. Define portada, página de blog, enlaces permanentes, idioma, logo e ícono.
 *  6. Aplica colores y tipografías globales al Kit de Elementor.
 *  7. Configura Rank Math: SEO local, plantillas de títulos, sitemap y breadcrumbs.
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

const LVW_PLACEHOLDER = 'https://lvw-assets.local/img/';

add_action(
	'admin_menu',
	function () {
		add_theme_page(
			__( 'Level Wireless: Configuración', 'level-wireless' ),
			__( 'Level Wireless: Configuración', 'level-wireless' ),
			'manage_options',
			'lvw-setup',
			'lvw_setup_page'
		);
	}
);

add_action(
	'admin_notices',
	function () {
		if ( get_option( 'lvw_setup_done' ) || ! current_user_can( 'manage_options' ) ) {
			return;
		}
		$screen = get_current_screen();
		if ( $screen && 'appearance_page_lvw-setup' === $screen->id ) {
			return;
		}
		echo '<div class="notice notice-info"><p><strong>Level Wireless:</strong> después de importar el XML, ejecuta la <a href="' . esc_url( admin_url( 'themes.php?page=lvw-setup' ) ) . '">configuración en un clic</a>.</p></div>';
	}
);

function lvw_setup_page() {
	$log = array();
	if ( isset( $_POST['lvw_run_setup'] ) && check_admin_referer( 'lvw_setup' ) && current_user_can( 'manage_options' ) ) {
		$log = lvw_run_setup();
	}
	$plugins = array(
		'Elementor'         => did_action( 'elementor/loaded' ),
		'Elementor Pro'     => defined( 'ELEMENTOR_PRO_VERSION' ),
		'Rank Math SEO'     => defined( 'RANK_MATH_VERSION' ),
		'Rank Math SEO Pro' => defined( 'RANK_MATH_PRO_VERSION' ),
	);
	?>
	<div class="wrap">
		<h1>Level Wireless — Configuración en un clic</h1>
		<p>Antes de ejecutar: 1) instala y activa los plugins de abajo; 2) importa <code>level-wireless.WordPress.xml</code> desde Herramientas → Importar → WordPress.</p>
		<table class="widefat striped" style="max-width:520px">
			<tbody>
			<?php foreach ( $plugins as $name => $ok ) : ?>
				<tr><td><?php echo esc_html( $name ); ?></td><td><?php echo $ok ? '✅ Activo' : '⚠️ No detectado'; ?></td></tr>
			<?php endforeach; ?>
			</tbody>
		</table>
		<form method="post" style="margin-top:20px">
			<?php wp_nonce_field( 'lvw_setup' ); ?>
			<button class="button button-primary button-hero" name="lvw_run_setup" value="1">Ejecutar configuración</button>
		</form>
		<?php if ( $log ) : ?>
			<h2>Resultado</h2>
			<ol>
				<?php foreach ( $log as $line ) : ?>
					<li><?php echo esc_html( $line ); ?></li>
				<?php endforeach; ?>
			</ol>
		<?php endif; ?>
	</div>
	<?php
}

/**
 * Ejecuta todos los pasos. Es idempotente: se puede correr varias veces.
 */
function lvw_run_setup() {
	$log = array();
	@set_time_limit( 300 ); // phpcs:ignore

	lvw_setup_elementor_features( $log );
	$map   = lvw_setup_media( $log );
	$posts = get_posts(
		array(
			'post_type'        => array( 'page', 'post', 'elementor_library' ),
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'meta_key'         => '_lvw_group', // phpcs:ignore
		)
	);
	// También plantillas importadas desde los JSON de Elementor.
	$extra = get_posts(
		array(
			'post_type'        => array( 'page', 'post', 'elementor_library' ),
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'meta_query'       => array( // phpcs:ignore
				array( 'key' => '_elementor_data', 'value' => 'lvw-assets.local', 'compare' => 'LIKE' ),
			),
		)
	);
	$ids = wp_list_pluck( $posts, 'ID' );
	foreach ( $extra as $e ) {
		if ( ! in_array( $e->ID, $ids, true ) ) {
			$posts[] = $e;
		}
	}
	$log[] = sprintf( 'Contenido de Level Wireless encontrado: %d páginas/entradas.', count( $posts ) );

	lvw_setup_elementor_data( $posts, $map, $log );
	lvw_setup_featured( $posts, $map, $log );
	$pages = array();
	foreach ( $posts as $p ) {
		if ( 'page' === $p->post_type ) {
			$pages[ get_post_meta( $p->ID, '_lvw_group', true ) ] = $p->ID;
		}
	}
	lvw_setup_menus( $pages, $log );
	lvw_setup_reading( $pages, $map, $log );
	lvw_setup_elementor_kit( $log );
	lvw_setup_rank_math( $map, $log );

	if ( class_exists( '\Elementor\Plugin' ) ) {
		\Elementor\Plugin::$instance->files_manager->clear_cache();
		$log[] = 'Caché CSS de Elementor regenerada.';
	}
	update_option( 'lvw_setup_done', time() );
	$log[] = '¡Listo! Revisa la portada, el formulario de contacto (correo destino) y Rank Math → SEO Local.';
	return $log;
}

/* 1. Imágenes del tema → Biblioteca de medios ------------------------------ */
/**
 * Sustituye en la Biblioteca de medios las imágenes del tema que cambiaron
 * (misma URL, archivo nuevo) y regenera sus miniaturas.
 */
function lvw_refresh_media( &$log = null ) {
	require_once ABSPATH . 'wp-admin/includes/image.php';
	$map = get_option( 'lvw_media_map', array() );
	$n   = 0;
	foreach ( $map as $name => $id ) {
		$src  = LVW_DIR . 'assets/img/' . $name;
		$dest = get_attached_file( $id );
		if ( ! $dest || ! file_exists( $src ) || ! get_post( $id ) ) {
			continue;
		}
		$md5 = md5_file( $src );
		if ( get_post_meta( $id, '_lvw_md5', true ) === $md5 || ( file_exists( $dest ) && md5_file( $dest ) === $md5 ) ) {
			update_post_meta( $id, '_lvw_md5', $md5 );
			continue;
		}
		if ( copy( $src, $dest ) ) {
			wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $dest ) );
			update_post_meta( $id, '_lvw_md5', $md5 );
			$n++;
		}
	}
	if ( is_array( $log ) ) {
		$log[] = sprintf( 'Imágenes actualizadas en la biblioteca: %d.', $n );
	}
	return $n;
}

function lvw_setup_media( &$log ) {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';

	$alts = lvw_image_alts();
	$map  = get_option( 'lvw_media_map', array() );
	$new  = 0;
	foreach ( glob( LVW_DIR . 'assets/img/*.{jpg,jpeg,png,webp}', GLOB_BRACE ) as $file ) {
		$name = basename( $file );
		if ( ! empty( $map[ $name ] ) && get_post( $map[ $name ] ) ) {
			continue;
		}
		$tmp = wp_tempnam( $name );
		copy( $file, $tmp );
		$id = media_handle_sideload( array( 'name' => $name, 'tmp_name' => $tmp ), 0 );
		if ( is_wp_error( $id ) ) {
			$log[] = 'Error al subir ' . $name . ': ' . $id->get_error_message();
			continue;
		}
		$key = pathinfo( $name, PATHINFO_FILENAME );
		if ( isset( $alts[ $key ] ) ) {
			update_post_meta( $id, '_wp_attachment_image_alt', $alts[ $key ] );
			wp_update_post( array( 'ID' => $id, 'post_title' => $alts[ $key ], 'post_excerpt' => $alts[ $key ] ) );
		}
		$map[ $name ] = $id;
		$new++;
	}
	update_option( 'lvw_media_map', $map );
	lvw_refresh_media( $log );
	$log[] = sprintf( 'Imágenes en biblioteca: %d (%d nuevas).', count( $map ), $new );
	return $map;
}

/** Textos ALT optimizados para SEO de imágenes. */
function lvw_image_alts() {
	return array(
		'internet-empresarial-tijuana-red-de-datos'   => 'Internet empresarial en Tijuana: red de datos que conecta los edificios de la ciudad',
		'internet-por-fibra-optica-empresas'          => 'Fibra óptica para empresas con internet dedicado de alta velocidad',
		'enlace-por-microondas-torre-tijuana'         => 'Torre de enlace por microondas punto a punto sobre Tijuana',
		'internet-satelital-empresarial-mexico'       => 'Internet satelital empresarial con cobertura en todo México',
		'telefonia-ip-sip-oficina-empresarial'        => 'Oficina empresarial con telefonía IP y troncales SIP',
		'centro-de-datos-internet-dedicado'           => 'Centro de datos para internet dedicado y simétrico',
		'videovigilancia-ip-empresas-tijuana'         => 'Cámaras de videovigilancia IP en edificio empresarial de Tijuana',
		'instalacion-de-redes-cableado-estructurado'  => 'Ingeniero instalando cableado estructurado y redes empresariales',
		'conectividad-parques-industriales-tijuana'   => 'Conectividad para parques industriales y maquiladoras en Tijuana',
		'soporte-tecnico-24-7-centro-de-monitoreo'    => 'Centro de monitoreo con soporte técnico 24/7 y cobertura nacional',
		'cobertura-nacional-desde-tijuana'            => 'Mapa de cobertura nacional: enlaces de internet empresarial desde Tijuana a toda la República Mexicana',
		'router-empresarial-fibra-optica'             => 'Router empresarial y equipo de fibra óptica instalado',
		'asesor-comercial-level-wireless'             => 'Asesor comercial de Level Wireless cerrando un acuerdo con una empresa',
		'atencion-a-clientes-soporte-tecnico'         => 'Ejecutiva de atención a clientes y soporte técnico de Level Wireless',
		'og-level-wireless'                           => 'Level Wireless: internet dedicado y telefonía IP para empresas',
		'logo-level-wireless'                         => 'Logotipo de Level Wireless',
		'logo-level-wireless-blanco'                  => 'Logotipo de Level Wireless',
		'icono-level-wireless'                        => 'Ícono de Level Wireless',
	);
}

/* 2. Imágenes de ejemplo dentro de Elementor → imágenes reales -------------- */
function lvw_replace_placeholders( &$node, $map ) {
	if ( is_array( $node ) ) {
		// Opciones de campos "select" del formulario: se guardan con "|" y Elementor las espera una por línea.
		if ( isset( $node['field_options'] ) && is_string( $node['field_options'] ) && false !== strpos( $node['field_options'], '|' ) ) {
			$node['field_options'] = str_replace( '|', "\n", $node['field_options'] );
		}
		if ( isset( $node['url'] ) && is_string( $node['url'] ) && 0 === strpos( $node['url'], LVW_PLACEHOLDER ) ) {
			$file = substr( $node['url'], strlen( LVW_PLACEHOLDER ) );
			if ( ! empty( $map[ $file ] ) ) {
				$node['id']  = (int) $map[ $file ];
				$node['url'] = wp_get_attachment_url( $map[ $file ] );
			}
		}
		foreach ( $node as &$child ) {
			lvw_replace_placeholders( $child, $map );
		}
	} elseif ( is_string( $node ) && false !== strpos( $node, LVW_PLACEHOLDER ) ) {
		$node = preg_replace_callback(
			'#' . preg_quote( LVW_PLACEHOLDER, '#' ) . '([a-z0-9\-_\.]+)#i',
			function ( $m ) use ( $map ) {
				return ! empty( $map[ $m[1] ] ) ? wp_get_attachment_url( $map[ $m[1] ] ) : LVW_URI . 'assets/img/' . $m[1];
			},
			$node
		);
	}
}

function lvw_setup_elementor_data( $posts, $map, &$log ) {
	$n = 0;
	foreach ( $posts as $p ) {
		$raw = get_post_meta( $p->ID, '_elementor_data', true );
		if ( ! $raw ) {
			continue;
		}
		$data = is_array( $raw ) ? $raw : json_decode( $raw, true );
		if ( ! is_array( $data ) ) {
			$log[] = 'JSON de Elementor no válido en: ' . $p->post_title;
			continue;
		}
		lvw_replace_placeholders( $data, $map );
		lvw_fix_layout( $data );
		update_post_meta( $p->ID, '_elementor_data', wp_slash( wp_json_encode( $data ) ) );
		update_post_meta( $p->ID, '_elementor_edit_mode', 'builder' );
		delete_post_meta( $p->ID, '_elementor_css' );
		$n++;
	}
	// Imágenes dentro del contenido de las entradas del blog.
	foreach ( $posts as $p ) {
		if ( 'post' === $p->post_type && false !== strpos( $p->post_content, LVW_PLACEHOLDER ) ) {
			$c = $p->post_content;
			lvw_replace_placeholders( $c, $map );
			wp_update_post( array( 'ID' => $p->ID, 'post_content' => $c ) );
		}
	}
	$log[] = sprintf( 'Páginas de Elementor actualizadas: %d.', $n );
}

/**
 * Al actualizar el tema, repara automáticamente el layout de las páginas ya importadas
 * (sin volver a ejecutar la configuración) y regenera el CSS de Elementor.
 */
add_action(
	'admin_init',
	function () {
		if ( get_option( 'lvw_layout_version' ) === LVW_VERSION || ! current_user_can( 'manage_options' ) || wp_doing_ajax() ) {
			return;
		}
		$ids = get_posts(
			array(
				'post_type'      => array( 'page', 'post', 'elementor_library' ),
				'post_status'    => 'any',
				'posts_per_page' => -1,
				'fields'         => 'ids',
				'meta_key'       => '_elementor_data', // phpcs:ignore WordPress.DB.SlowDBQuery
			)
		);
		foreach ( $ids as $id ) {
			$raw  = get_post_meta( $id, '_elementor_data', true );
			$data = is_array( $raw ) ? $raw : json_decode( (string) $raw, true );
			if ( ! is_array( $data ) || false === strpos( (string) wp_json_encode( $data ), 'lvw-' ) ) {
				continue;
			}
			lvw_migrate_home_1_0_11( $data );
			lvw_migrate_plan_titles( $data );
			lvw_migrate_main_titles( $data );
			lvw_migrate_cobertura_mapa( $data );
			lvw_migrate_ubicacion( $data );
			lvw_migrate_form_honeypot( $data );
			lvw_fix_layout( $data );
			update_post_meta( $id, '_elementor_data', wp_slash( wp_json_encode( $data ) ) );
			delete_post_meta( $id, '_elementor_css' );
		}
		lvw_refresh_media();
		// 1.0.18: anti-spam. Comentarios y pingbacks cerrados por defecto y sin el correo en las descripciones SEO.
		update_option( 'default_comment_status', 'closed' );
		update_option( 'default_ping_status', 'closed' );
		update_option( 'default_pingback_flag', 0 );
		global $wpdb;
		$rows = $wpdb->get_results( $wpdb->prepare( "SELECT post_id, meta_key, meta_value FROM {$wpdb->postmeta} WHERE meta_key IN ('rank_math_description','rank_math_facebook_description','rank_math_twitter_description') AND meta_value LIKE %s", '%' . $wpdb->esc_like( '@levelwireless.mx' ) . '%' ) ); // phpcs:ignore WordPress.DB.DirectDatabaseQuery
		foreach ( (array) $rows as $r ) {
			$new = str_replace( ' o escríbenos a info@levelwireless.mx', ' o escríbenos por WhatsApp', $r->meta_value );
			$new = preg_replace( '/\s*[A-Za-z0-9._%+-]+@levelwireless\.mx/', '', $new );
			update_post_meta( $r->post_id, $r->meta_key, $new );
		}
		// 1.0.17: icono del sitio (favicon) si aún no hay uno.
		if ( ! get_option( 'site_icon' ) ) {
			$icon = lvw_ensure_media( 'icono-level-wireless.png' );
			if ( $icon && $icon[0] ) {
				update_option( 'site_icon', $icon[0] );
			}
		}
		if ( class_exists( '\\Elementor\\Plugin' ) && isset( \Elementor\Plugin::$instance->files_manager ) ) {
			\Elementor\Plugin::$instance->files_manager->clear_cache();
		}
		update_option( 'lvw_layout_version', LVW_VERSION );
	}
);

/**
 * 1.0.11 (inicio): quita los párrafos de la intro y cambia la rejilla de servicios por el carrusel.
 * Es idempotente: si el carrusel ya existe no toca la sección.
 */
function lvw_migrate_home_1_0_11( &$elements ) {
	lvw_remove_widgets_containing( $elements, 'La conectividad de tu empresa está en las mejores manos' );
	if ( false !== strpos( (string) wp_json_encode( $elements ), 'lvw_servicios_carrusel' ) ) {
		return;
	}
	lvw_services_grid_to_carousel( $elements );
}

/**
 * 1.0.18: agrega el campo trampa nativo de Elementor Pro (honeypot) a los formularios que no lo tienen.
 */
function lvw_migrate_form_honeypot( &$elements ) {
	if ( ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as &$el ) {
		if ( ! is_array( $el ) ) {
			continue;
		}
		if ( isset( $el['widgetType'], $el['settings']['form_fields'] ) && 'form' === $el['widgetType'] && is_array( $el['settings']['form_fields'] ) ) {
			$has = false;
			foreach ( $el['settings']['form_fields'] as $f ) {
				if ( isset( $f['field_type'] ) && 'honeypot' === $f['field_type'] ) {
					$has = true;
				}
			}
			if ( ! $has ) {
				$hp  = array( '_id' => substr( md5( uniqid( 'lvw', true ) ), 0, 7 ), 'custom_id' => 'hp_web', 'field_type' => 'honeypot', 'field_label' => 'Sitio web', 'width' => '100' );
				$pos = count( $el['settings']['form_fields'] );
				foreach ( $el['settings']['form_fields'] as $k => $f ) {
					if ( isset( $f['field_type'] ) && 'acceptance' === $f['field_type'] ) {
						$pos = $k;
						break;
					}
				}
				array_splice( $el['settings']['form_fields'], $pos, 0, array( $hp ) );
			}
		}
		if ( isset( $el['elements'] ) ) {
			lvw_migrate_form_honeypot( $el['elements'] );
		}
	}
	unset( $el );
}

/**
 * 1.0.16 (contacto): el mapa de Google (iframe) se cambia por la tarjeta [lvw_mapa_oficinas]
 * y junto a «Cómo llegar» se agrega el botón de WhatsApp. Idempotente.
 */
function lvw_migrate_ubicacion( &$elements ) {
	if ( ! is_array( $elements ) ) {
		return;
	}
	$wa = function_exists( 'lvw_wa_url' ) ? lvw_wa_url() : '';
	foreach ( $elements as &$el ) {
		if ( ! is_array( $el ) ) {
			continue;
		}
		if ( isset( $el['widgetType'] ) && 'google_maps' === $el['widgetType'] ) {
			$el = array(
				'id'         => substr( md5( uniqid( 'lvw', true ) ), 0, 7 ),
				'elType'     => 'widget',
				'widgetType' => 'shortcode',
				'settings'   => array( 'shortcode' => '[lvw_mapa_oficinas]' ),
				'elements'   => array(),
			);
			continue;
		}
		if ( $wa && isset( $el['widgetType'], $el['settings']['text'] ) && 'button' === $el['widgetType'] && 'Cómo llegar' === trim( (string) $el['settings']['text'] ) ) {
			$btn = $el;
			$el  = array(
				'id'       => substr( md5( uniqid( 'lvw', true ) ), 0, 7 ),
				'elType'   => 'container',
				'isInner'  => true,
				'settings' => array(
					'content_width'         => 'boxed',
					'flex_direction'        => 'row',
					'flex_direction_mobile' => 'row',
					'flex_wrap'             => 'wrap',
					'flex_gap'              => array( 'unit' => 'px', 'size' => 14, 'column' => '14', 'row' => '14', 'isLinked' => true ),
					'padding'               => array( 'unit' => 'px', 'top' => '0', 'right' => '0', 'bottom' => '0', 'left' => '0', 'isLinked' => true ),
					'css_classes'           => 'lvw-row',
				),
				'elements' => array(
					$btn,
					array(
						'id'         => substr( md5( uniqid( 'lvw', true ) ), 0, 7 ),
						'elType'     => 'widget',
						'widgetType' => 'button',
						'settings'   => array(
							'text'         => 'WhatsApp',
							'link'         => array( 'url' => $wa, 'is_external' => 'on', 'nofollow' => '', 'custom_attributes' => '' ),
							'size'         => 'md',
							'_css_classes' => 'lvw-btnw lvw-btn--wa',
						),
						'elements'   => array(),
					),
				),
			);
			continue;
		}
		if ( isset( $el['elements'] ) ) {
			// Ya migrado: la fila de botones contiene WhatsApp; no volver a envolver.
			if ( false !== strpos( (string) wp_json_encode( $el['elements'] ), 'lvw-btn--wa' ) ) {
				lvw_migrate_ubicacion_maps_only( $el['elements'] );
				continue;
			}
			lvw_migrate_ubicacion( $el['elements'] );
		}
	}
	unset( $el );
}

function lvw_migrate_ubicacion_maps_only( &$elements ) {
	foreach ( $elements as &$el ) {
		if ( is_array( $el ) && isset( $el['widgetType'] ) && 'google_maps' === $el['widgetType'] ) {
			$el = array( 'id' => substr( md5( uniqid( 'lvw', true ) ), 0, 7 ), 'elType' => 'widget', 'widgetType' => 'shortcode', 'settings' => array( 'shortcode' => '[lvw_mapa_oficinas]' ), 'elements' => array() );
		} elseif ( is_array( $el ) && isset( $el['elements'] ) ) {
			lvw_migrate_ubicacion_maps_only( $el['elements'] );
		}
	}
	unset( $el );
}

/**
 * Garantiza que una imagen del tema esté en la biblioteca de medios. Devuelve array( id, url ) o null.
 */
function lvw_ensure_media( $name ) {
	$map = get_option( 'lvw_media_map', array() );
	if ( ! empty( $map[ $name ] ) && get_post( $map[ $name ] ) ) {
		return array( (int) $map[ $name ], wp_get_attachment_url( $map[ $name ] ) );
	}
	$file = LVW_DIR . 'assets/img/' . $name;
	if ( ! file_exists( $file ) ) {
		return null;
	}
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
	$tmp = wp_tempnam( $name );
	copy( $file, $tmp );
	$id = media_handle_sideload( array( 'name' => $name, 'tmp_name' => $tmp ), 0 );
	if ( is_wp_error( $id ) ) {
		return array( 0, LVW_URI . 'assets/img/' . $name );
	}
	$alts = lvw_image_alts();
	$key  = pathinfo( $name, PATHINFO_FILENAME );
	if ( isset( $alts[ $key ] ) ) {
		update_post_meta( $id, '_wp_attachment_image_alt', $alts[ $key ] );
		wp_update_post( array( 'ID' => $id, 'post_title' => $alts[ $key ], 'post_excerpt' => $alts[ $key ] ) );
	}
	$map[ $name ] = $id;
	update_option( 'lvw_media_map', $map );
	return array( (int) $id, wp_get_attachment_url( $id ) );
}

/**
 * 1.0.15 (inicio): en «Desde Tijuana para toda la República» cambia la foto del centro de monitoreo
 * por el mapa de cobertura y marca la sección para hacerla más ancha. Idempotente.
 */
function lvw_migrate_cobertura_mapa( &$elements ) {
	if ( ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as &$sec ) {
		if ( ! is_array( $sec ) || ! isset( $sec['elements'] ) || false === strpos( (string) wp_json_encode( $sec ), 'Desde Tijuana para' ) ) {
			continue;
		}
		$cls = trim( (string) ( $sec['settings']['css_classes'] ?? '' ) );
		if ( false === strpos( $cls, 'lvw-section' ) ) {
			lvw_migrate_cobertura_mapa( $sec['elements'] ); // aún no es la sección: bajar un nivel
			continue;
		}
		if ( false === strpos( $cls, 'lvw-section--mapa' ) ) {
			$sec['settings']['css_classes'] = trim( $cls . ' lvw-section--mapa' );
		}
		lvw_cobertura_swap_image( $sec['elements'] );
	}
	unset( $sec );
}

function lvw_cobertura_swap_image( &$elements ) {
	foreach ( $elements as &$el ) {
		if ( ! is_array( $el ) ) {
			continue;
		}
		if ( isset( $el['widgetType'] ) && 'image' === $el['widgetType']
			&& false !== strpos( (string) ( $el['settings']['image']['url'] ?? '' ), 'soporte-tecnico-24-7-centro-de-monitoreo' ) ) {
			$media = lvw_ensure_media( 'cobertura-nacional-desde-tijuana.jpg' );
			if ( $media ) {
				$el['settings']['image']        = array( 'url' => $media[1], 'id' => $media[0] ? $media[0] : '', 'alt' => '', 'source' => 'library' );
				$el['settings']['_css_classes'] = 'lvw-img lvw-img--mapa';
			}
		}
		if ( isset( $el['elements'] ) ) {
			lvw_cobertura_swap_image( $el['elements'] );
		}
	}
	unset( $el );
}

/**
 * 1.0.14: títulos principales (h1/h2) como el logo: una parte en negrita y otra ligera (<em>).
 * Lee el mapa de inc/data/titulos.json (el mismo que usa el generador). Idempotente.
 */
function lvw_migrate_main_titles( &$elements ) {
	static $map = null;
	if ( null === $map ) {
		$file = LVW_DIR . 'inc/data/titulos.json';
		$map  = file_exists( $file ) ? json_decode( (string) file_get_contents( $file ), true ) : array(); // phpcs:ignore WordPress.WP.AlternativeFunctions
		$map  = is_array( $map ) ? $map : array();
	}
	if ( ! $map || ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as &$el ) {
		if ( ! is_array( $el ) ) {
			continue;
		}
		if ( isset( $el['widgetType'], $el['settings']['title'] ) && 'heading' === $el['widgetType']
			&& in_array( $el['settings']['header_size'] ?? 'h2', array( 'h1', 'h2' ), true ) ) {
			$t = trim( (string) $el['settings']['title'] );
			if ( isset( $map[ $t ] ) ) {
				$el['settings']['title'] = $map[ $t ];
			}
		}
		if ( isset( $el['elements'] ) ) {
			lvw_migrate_main_titles( $el['elements'] );
		}
	}
	unset( $el );
}

/**
 * 1.0.13: títulos de planes como el logo (una parte en negrita y otra ligera). Idempotente.
 */
function lvw_migrate_plan_titles( &$elements ) {
	static $map = array(
		'Internet empresarial'    => '<strong>Internet</strong> empresarial',
		'Telefonía IP + Internet' => '<strong>Telefonía IP</strong> + Internet',
		'Internet dedicado'       => '<strong>Internet</strong> dedicado',
	);
	if ( ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as &$el ) {
		if ( ! is_array( $el ) ) {
			continue;
		}
		if ( isset( $el['widgetType'], $el['settings']['title'], $el['settings']['_css_classes'] ) && 'heading' === $el['widgetType']
			&& false !== strpos( (string) $el['settings']['_css_classes'], 'lvw-plan__name' ) ) {
			$t = trim( (string) $el['settings']['title'] );
			if ( isset( $map[ $t ] ) ) {
				$el['settings']['title'] = $map[ $t ];
			}
		}
		if ( isset( $el['elements'] ) ) {
			lvw_migrate_plan_titles( $el['elements'] );
		}
	}
	unset( $el );
}

function lvw_remove_widgets_containing( &$elements, $needle ) {
	if ( ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as $k => &$el ) {
		if ( ! is_array( $el ) ) {
			continue;
		}
		if ( isset( $el['elType'] ) && 'widget' === $el['elType'] && isset( $el['widgetType'] ) && 'text-editor' === $el['widgetType']
			&& isset( $el['settings']['editor'] ) && false !== strpos( (string) $el['settings']['editor'], $needle ) ) {
			unset( $elements[ $k ] );
			continue;
		}
		if ( isset( $el['elements'] ) ) {
			lvw_remove_widgets_containing( $el['elements'], $needle );
		}
	}
	unset( $el );
	$elements = array_values( $elements );
}

function lvw_services_grid_to_carousel( &$elements ) {
	if ( ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as &$sec ) {
		if ( ! is_array( $sec ) || ! isset( $sec['elType'] ) || 'container' !== $sec['elType'] ) {
			continue;
		}
		$own  = isset( $sec['elements'] ) ? (string) wp_json_encode( $sec['elements'] ) : '';
		if ( false !== strpos( $own, 'Conectividad de última generación' ) && false !== strpos( $own, 'lvw-card' ) ) {
			foreach ( $sec['elements'] as &$child ) {
				if ( is_array( $child ) && isset( $child['elType'] ) && 'container' === $child['elType']
					&& false !== strpos( (string) wp_json_encode( $child ), 'lvw-card' ) ) {
					$child = array(
						'id'         => substr( md5( uniqid( 'lvw', true ) ), 0, 7 ),
						'elType'     => 'widget',
						'widgetType' => 'shortcode',
						'settings'   => array( 'shortcode' => '[lvw_servicios_carrusel]' ),
						'elements'   => array(),
					);
					break;
				}
			}
			unset( $child );
			$cls = isset( $sec['settings']['css_classes'] ) ? trim( $sec['settings']['css_classes'] ) : '';
			if ( false === strpos( $cls, 'lvw-section--carrusel' ) ) {
				$sec['settings']['css_classes'] = trim( $cls . ' lvw-section--carrusel' );
			}
			return;
		}
		if ( isset( $sec['elements'] ) ) {
			lvw_services_grid_to_carousel( $sec['elements'] );
		}
	}
	unset( $sec );
}

/**
 * Corrige el layout de contenedores importados con versiones anteriores del XML:
 * - los contenedores hijos con ancho en % pasan a "ancho completo" (Elementor ignora el ancho en los "en caja");
 * - en filas, el ancho baja 3 puntos y la fila recibe la clase lvw-row (los hijos crecen con flex-grow).
 * Es idempotente: marca cada contenedor ajustado con `_lvw_w`.
 */
function lvw_fix_layout( &$elements, $parent_row = false, $depth = 0 ) {
	if ( ! is_array( $elements ) ) {
		return;
	}
	foreach ( $elements as &$el ) {
		if ( ! is_array( $el ) || ! isset( $el['elType'] ) || 'container' !== $el['elType'] ) {
			continue;
		}
		if ( ! isset( $el['settings'] ) || ! is_array( $el['settings'] ) ) {
			$el['settings'] = array();
		}
		$s   = &$el['settings'];
		$row = isset( $s['flex_direction'] ) && 'row' === $s['flex_direction'];
		if ( $row ) {
			$cls = isset( $s['css_classes'] ) ? trim( $s['css_classes'] ) : '';
			if ( ! in_array( 'lvw-row', preg_split( '/\s+/', $cls ), true ) ) {
				$s['css_classes'] = trim( $cls . ' lvw-row' );
			}
		}
		if ( $depth > 0 && isset( $s['width'] ) ) {
			$s['content_width'] = 'full';
			if ( $parent_row && empty( $s['_lvw_w'] ) ) {
				foreach ( array( 'width', 'width_tablet' ) as $k ) {
					if ( isset( $s[ $k ]['size'] ) && '' !== $s[ $k ]['size'] && (float) $s[ $k ]['size'] < 100 ) {
						$s[ $k ]['size'] = (float) $s[ $k ]['size'] - 3;
					}
				}
				$s['_lvw_w'] = '1';
			}
		}
		unset( $s );
		if ( isset( $el['elements'] ) ) {
			lvw_fix_layout( $el['elements'], $row, $depth + 1 );
		}
	}
	unset( $el );
}

/* 3. Imágenes destacadas ------------------------------------------------------ */
function lvw_setup_featured( $posts, $map, &$log ) {
	$n = 0;
	foreach ( $posts as $p ) {
		$f = get_post_meta( $p->ID, '_lvw_featured', true );
		if ( $f && ! empty( $map[ $f ] ) ) {
			set_post_thumbnail( $p->ID, $map[ $f ] );
			$n++;
		}
	}
	$log[] = sprintf( 'Imágenes destacadas asignadas: %d.', $n );
}

/* 4. Menús ------------------------------------------------------------------ */
function lvw_menu_structure() {
	return array(
		array( 'home', 'Inicio' ),
		array( 'empresa', 'Empresa' ),
		array(
			'servicios',
			'Servicios',
			array(
				array( 'internet-dedicado', 'Internet dedicado y simétrico' ),
				array( 'fibra-optica', 'Internet por fibra óptica' ),
				array( 'microondas', 'Enlaces por microondas' ),
				array( 'satelital', 'Internet satelital' ),
				array( 'telefonia-ip', 'Telefonía IP (SIP)' ),
				array( 'soluciones', 'Redes, Wi-Fi y videovigilancia' ),
			),
		),
		array( 'beneficios', 'Beneficios' ),
		array( 'cobertura', 'Cobertura' ),
		array( 'blog', 'Blog' ),
		array( 'contacto', 'Contacto' ),
	);
}

function lvw_add_menu_item( $menu_id, $page_id, $title, $parent = 0 ) {
	if ( ! $page_id ) {
		return 0;
	}
	return wp_update_nav_menu_item(
		$menu_id,
		0,
		array(
			'menu-item-title'     => $title,
			'menu-item-object'    => 'page',
			'menu-item-object-id' => $page_id,
			'menu-item-type'      => 'post_type',
			'menu-item-status'    => 'publish',
			'menu-item-parent-id' => $parent,
		)
	);
}

function lvw_setup_menus( $p, &$log ) {
	$locations = get_theme_mod( 'nav_menu_locations', array() );
	foreach ( array( 'main' => 'Menú principal', 'footer' => 'Menú pie' ) as $kind => $name ) {
		$old = wp_get_nav_menu_object( $name );
		if ( $old ) {
			wp_delete_nav_menu( $old->term_id );
		}
		$menu_id = wp_create_nav_menu( $name );
		if ( is_wp_error( $menu_id ) ) {
			continue;
		}
		if ( 'main' === $kind ) {
			foreach ( lvw_menu_structure() as $item ) {
				$parent = lvw_add_menu_item( $menu_id, isset( $p[ $item[0] ] ) ? $p[ $item[0] ] : 0, $item[1] );
				if ( ! empty( $item[2] ) ) {
					foreach ( $item[2] as $sub ) {
						lvw_add_menu_item( $menu_id, isset( $p[ $sub[0] ] ) ? $p[ $sub[0] ] : 0, $sub[1], $parent );
					}
				}
			}
			$locations['menu-1'] = $menu_id;
		} else {
			foreach ( array( 'empresa' => 'Nosotros', 'beneficios' => 'Beneficios', 'cobertura' => 'Cobertura nacional', 'blog' => 'Blog', 'contacto' => 'Contacto', 'privacidad' => 'Aviso de privacidad' ) as $g => $title ) {
				if ( isset( $p[ $g ] ) ) {
					lvw_add_menu_item( $menu_id, $p[ $g ], $title );
				}
			}
			$locations['menu-2'] = $menu_id;
		}
	}
	set_theme_mod( 'nav_menu_locations', $locations );
	$log[] = 'Menú principal (con submenú de Servicios) y menú del pie creados y asignados.';
}

/* 5. Portada, enlaces permanentes, logo, título ---------------------------- */
function lvw_setup_reading( $pages, $map, &$log ) {
	if ( ! empty( $pages['home'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $pages['home'] );
		// El Blog es una página de Elementor con el widget Entradas: no debe ser la "página de entradas" de WordPress.
		update_option( 'page_for_posts', 0 );
	}
	update_option( 'blogname', 'Level Wireless' );
	update_option( 'blogdescription', 'Internet dedicado, fibra óptica y telefonía IP para empresas en México' );
	update_option( 'permalink_structure', '/%postname%/' );
	update_option( 'timezone_string', 'America/Tijuana' );
	update_option( 'WPLANG', 'es_MX' );
	update_option( 'posts_per_page', 9 );
	if ( ! empty( $map['logo-level-wireless-blanco.png'] ) ) {
		set_theme_mod( 'custom_logo', (int) $map['logo-level-wireless-blanco.png'] );
	}
	if ( ! empty( $map['icono-level-wireless.png'] ) && ! get_option( 'site_icon' ) ) {
		update_option( 'site_icon', (int) $map['icono-level-wireless.png'] );
	}
	if ( ! empty( $map['internet-empresarial-tijuana-red-de-datos.jpg'] ) ) {
		update_option( 'lvw_hero_preload', wp_get_attachment_url( $map['internet-empresarial-tijuana-red-de-datos.jpg'] ) );
	}
	flush_rewrite_rules();
	$log[] = 'Portada estática, enlaces /%postname%/, idioma es_MX, zona horaria America/Tijuana, logo e ícono configurados.';
}

/* 6. Kit de Elementor: colores y tipografías globales ---------------------- */
/* 0. Requisitos de Elementor: contenedores Flexbox activos y versiones ------- */
function lvw_setup_elementor_features( &$log ) {
	// Todas las páginas están hechas con contenedores Flexbox: sin este experimento Elementor no muestra nada.
	foreach ( array( 'container', 'nested-elements' ) as $exp ) {
		if ( 'active' !== get_option( 'elementor_experiment-' . $exp ) ) {
			update_option( 'elementor_experiment-' . $exp, 'active' );
			$log[] = 'Elementor: se activó la función "' . $exp . '" (contenedores Flexbox).';
		}
	}
	if ( defined( 'ELEMENTOR_VERSION' ) && defined( 'ELEMENTOR_PRO_VERSION' ) && version_compare( ELEMENTOR_PRO_VERSION, '3.20', '<' ) ) {
		$log[] = 'AVISO: Elementor Pro ' . ELEMENTOR_PRO_VERSION . ' es muy antiguo para Elementor ' . ELEMENTOR_VERSION . '. Actualiza Elementor Pro a la última versión.';
	}
	if ( ! defined( 'ELEMENTOR_VERSION' ) ) {
		$log[] = 'AVISO: Elementor no está activo. Actívalo y vuelve a ejecutar la configuración.';
	}
	if ( ! class_exists( 'RankMath' ) ) {
		$log[] = 'AVISO: Rank Math no está activo. Instálalo y vuelve a ejecutar la configuración para aplicar el SEO.';
	}
}

function lvw_setup_elementor_kit( &$log ) {
	$kit_id = (int) get_option( 'elementor_active_kit' );
	if ( ! $kit_id ) {
		$log[] = 'No se encontró el Kit activo de Elementor.';
		return;
	}
	$s = get_post_meta( $kit_id, '_elementor_page_settings', true );
	$s = is_array( $s ) ? $s : array();

	$s['system_colors']     = array(
		array( '_id' => 'primary', 'title' => 'Azul eléctrico', 'color' => '#0053D0' ),
		array( '_id' => 'secondary', 'title' => 'Cian señal', 'color' => '#00D0FC' ),
		array( '_id' => 'text', 'title' => 'Texto', 'color' => '#B9C3E6' ),
		array( '_id' => 'accent', 'title' => 'Violeta Level', 'color' => '#8B5CF6' ),
	);
	$s['custom_colors']     = array(
		array( '_id' => 'lvwnavy', 'title' => 'Azul medianoche', 'color' => '#020A2E' ),
		array( '_id' => 'lvwnavy2', 'title' => 'Azul profundo', 'color' => '#06113F' ),
		array( '_id' => 'lvwindigo', 'title' => 'Índigo', 'color' => '#293C87' ),
		array( '_id' => 'lvwgreen', 'title' => 'Verde acción', 'color' => '#61CE70' ),
		array( '_id' => 'lvwmist', 'title' => 'Niebla', 'color' => '#F4F7F9' ),
	);
	$s['system_typography'] = array(
		array( '_id' => 'primary', 'title' => 'Títulos', 'typography_typography' => 'custom', 'typography_font_family' => 'Poppins', 'typography_font_weight' => '700' ),
		array( '_id' => 'secondary', 'title' => 'Subtítulos', 'typography_typography' => 'custom', 'typography_font_family' => 'Poppins', 'typography_font_weight' => '600' ),
		array( '_id' => 'text', 'title' => 'Texto', 'typography_typography' => 'custom', 'typography_font_family' => 'Montserrat', 'typography_font_weight' => '400' ),
		array( '_id' => 'accent', 'title' => 'Botones', 'typography_typography' => 'custom', 'typography_font_family' => 'Montserrat', 'typography_font_weight' => '700' ),
	);
	$s['body_background_background'] = 'classic';
	$s['body_background_color']      = '#020A2E';
	$s['body_color']                 = '#B9C3E6';
	$s['link_normal_color']          = '#00D0FC';
	$s['container_width']            = array( 'unit' => 'px', 'size' => 1240 );
	$s['site_name']                  = 'Level Wireless';
	update_post_meta( $kit_id, '_elementor_page_settings', $s );

	update_option( 'elementor_disable_color_schemes', 'yes' );
	update_option( 'elementor_disable_typography_schemes', 'yes' );
	update_option( 'elementor_cpt_support', array( 'page', 'post' ) );
	update_option( 'elementor_experiment-container', 'active' );
	update_option( 'elementor_load_fa4_shim', 'yes' );
	$log[] = 'Kit de Elementor: paleta (azul eléctrico, cian, violeta, medianoche) y tipografías (Poppins, Montserrat) aplicadas.';
}

/* 7. Rank Math: SEO local + títulos -------------------------------------- */
function lvw_setup_rank_math( $map, &$log ) {
	if ( ! defined( 'RANK_MATH_VERSION' ) ) {
		$log[] = 'Rank Math no está activo: se omitió la configuración SEO.';
		return;
	}
	$i = lvw_info();

	$modules = get_option( 'rank_math_modules', array() );
	foreach ( array( 'local-seo', 'rich-snippet', 'sitemap', 'image-seo', 'link-counter', '404-monitor', 'redirections', 'analytics', 'instant-indexing' ) as $m ) {
		if ( ! in_array( $m, $modules, true ) ) {
			$modules[] = $m;
		}
	}
	update_option( 'rank_math_modules', $modules );

	$t = get_option( 'rank-math-options-titles', array() );
	$t = is_array( $t ) ? $t : array();
	$t['knowledgegraph_type']    = 'company';
	$t['knowledgegraph_name']    = $i['name'];
	$t['website_name']           = $i['name'];
	$t['website_alternate_name'] = 'Level Wireless México';
	$t['local_business_type']    = 'ProfessionalService';
	$t['local_address']          = array(
		'streetAddress'   => $i['street'] . ', ' . $i['colony'],
		'addressLocality' => $i['city'],
		'addressRegion'   => $i['region'],
		'postalCode'      => $i['zip'],
		'addressCountry'  => $i['country'],
	);
	$t['local_address_format'] = '{address} {locality}, {region} {postalcode}';
	$t['phone']                = $i['phone_e164'];
	$t['phone_numbers']        = array(
		array( 'type' => 'customer support', 'number' => $i['phone_e164'] ),
		array( 'type' => 'sales', 'number' => $i['phone_e164'] ),
	);
	$t['email']                = $i['email'];
	$t['opening_hours']        = array();
	foreach ( array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ) as $d ) {
		$t['opening_hours'][] = array( 'day' => $d, 'time' => '09:00-18:00' );
	}
	$t['opening_hours_format'] = 'off';
	if ( $i['lat'] && $i['lng'] ) {
		$t['geo'] = $i['lat'] . ', ' . $i['lng'];
	}
	$t['social_url_facebook'] = $i['facebook'];
	$t['social_additional_profiles'] = implode( "\n", array_filter( array( $i['instagram'], $i['linkedin'] ) ) );
	if ( ! empty( $map['logo-level-wireless.png'] ) ) {
		$t['knowledgegraph_logo']    = wp_get_attachment_url( $map['logo-level-wireless.png'] );
		$t['knowledgegraph_logo_id'] = $map['logo-level-wireless.png'];
	}
	if ( ! empty( $map['og-level-wireless.jpg'] ) ) {
		$t['open_graph_image']    = wp_get_attachment_url( $map['og-level-wireless.jpg'] );
		$t['open_graph_image_id'] = $map['og-level-wireless.jpg'];
	}
	$t['title_separator']              = '|';
	$t['homepage_title']               = 'Internet Empresarial Dedicado en Tijuana y México | Level Wireless';
	$t['homepage_description']         = 'Internet dedicado y simétrico para empresas: fibra óptica, microondas, satelital y telefonía IP. SLA 99.85%, soporte 24/7 e instalación en 24-72 h. ¡Cotiza!';
	$t['pt_post_title']                = '%title% %sep% Blog Level Wireless';
	$t['pt_page_title']                = '%title% %sep% %sitename%';
	$t['pt_post_default_rich_snippet'] = 'article';
	$t['pt_post_default_article_type'] = 'BlogPosting';
	$t['disable_author_archives']      = 'on';
	$t['disable_date_archives']        = 'on';
	$t['noindex_empty_taxonomies']     = 'on';
	update_option( 'rank-math-options-titles', $t );

	$g = get_option( 'rank-math-options-general', array() );
	$g = is_array( $g ) ? $g : array();
	$g['breadcrumbs']              = 'on';
	$g['breadcrumbs_home_label']   = 'Inicio';
	$g['strip_category_base']      = 'on';
	$g['attachment_redirect_urls'] = 'on';
	$g['add_img_alt']              = 'on';
	$g['img_alt_format']           = '%filename%';
	$g['add_img_title']            = 'on';
	$g['nofollow_external_links']  = 'off';
	$g['new_window_external_links'] = 'on';
	update_option( 'rank-math-options-general', $g );

	$sm = get_option( 'rank-math-options-sitemap', array() );
	$sm = is_array( $sm ) ? $sm : array();
	$sm['include_images']        = 'on';
	$sm['pt_page_sitemap']       = 'on';
	$sm['pt_post_sitemap']       = 'on';
	$sm['pt_attachment_sitemap'] = 'off';
	$sm['tax_category_sitemap']  = 'on';
	$sm['tax_post_tag_sitemap']  = 'off';
	update_option( 'rank-math-options-sitemap', $sm );

	$log[] = 'Rank Math: SEO local (ProfessionalService), horario, teléfonos, redes, sitemap con imágenes, breadcrumbs y plantillas de títulos configuradas.';
}
