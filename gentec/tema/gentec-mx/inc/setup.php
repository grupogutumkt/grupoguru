<?php
/**
 * Configuración en un clic (Apariencia → GENTEC: Configuración).
 *
 * Ejecutar DESPUÉS de importar los dos XML (Herramientas → Importar → WordPress):
 *  Paso A (un clic):
 *   1. Sube las imágenes del tema (assets/img) a la Biblioteca de medios con ALT SEO.
 *   2. Sustituye las imágenes de ejemplo dentro de las páginas de Elementor.
 *   3. Asigna imágenes destacadas de páginas y blog.
 *   4. Asigna idiomas y enlaza traducciones ES ⇄ EN (páginas, entradas, productos, categorías y líneas).
 *   5. Crea los menús ES / EN (Catálogo con sus 4 líneas) y los asigna.
 *   6. Define portada, enlaces permanentes, logo, ícono y título del sitio.
 *   7. Aplica colores y tipografías globales al Kit de Elementor.
 *   8. Configura Rank Math: SEO local, títulos, sitemap de productos y catálogo.
 *  Paso B (por lotes, automático):
 *   9. Imagen destacada de cada producto (desde assets/productos) y galería adicional
 *      descargada de las fotos originales del catálogo.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

const GTC_PLACEHOLDER = 'https://gtc-assets.local/img/';
const GTC_BATCH       = 12;

add_action(
	'admin_menu',
	function () {
		add_theme_page( 'GENTEC: Configuración', 'GENTEC: Configuración', 'manage_options', 'gtc-setup', 'gtc_setup_page' );
	}
);

add_action(
	'admin_notices',
	function () {
		if ( get_option( 'gtc_products_done' ) || ! current_user_can( 'manage_options' ) ) {
			return;
		}
		$screen = get_current_screen();
		if ( $screen && 'appearance_page_gtc-setup' === $screen->id ) {
			return;
		}
		echo '<div class="notice notice-info"><p><strong>GENTEC México:</strong> después de importar los XML, ejecuta la <a href="' . esc_url( admin_url( 'themes.php?page=gtc-setup' ) ) . '">configuración en un clic</a>.</p></div>';
	}
);

function gtc_setup_page() {
	$log      = array();
	$continue = false;
	if ( isset( $_POST['gtc_run_setup'] ) && check_admin_referer( 'gtc_setup' ) && current_user_can( 'manage_options' ) ) {
		$log = gtc_run_setup();
	}
	if ( isset( $_POST['gtc_run_products'] ) && check_admin_referer( 'gtc_setup' ) && current_user_can( 'manage_options' ) ) {
		$gallery  = ! empty( $_POST['gtc_gallery'] );
		$res      = gtc_setup_products_batch( $gallery );
		$log      = $res['log'];
		$continue = $res['remaining'] > 0;
	}
	$plugins = array(
		'Elementor'         => did_action( 'elementor/loaded' ),
		'Elementor Pro'     => defined( 'ELEMENTOR_PRO_VERSION' ),
		'Polylang'          => function_exists( 'pll_set_post_language' ),
		'Rank Math SEO'     => defined( 'RANK_MATH_VERSION' ),
		'Rank Math SEO Pro' => defined( 'RANK_MATH_PRO_VERSION' ),
	);
	$total   = (int) wp_count_posts( 'producto' )->publish;
	$pending = count( gtc_products_pending_ids( 100000 ) );
	?>
	<div class="wrap">
		<h1>GENTEC México — Configuración en un clic</h1>
		<p>Antes de ejecutar: 1) instala y activa los plugins de abajo; 2) en Polylang crea <strong>Español (es_MX) como idioma predeterminado</strong> e <strong>English (en_US)</strong>; 3) importa <code>gentec-paginas-blog.WordPress.xml</code> y <code>gentec-catalogo.WordPress.xml</code> desde Herramientas → Importar → WordPress.</p>
		<table class="widefat striped" style="max-width:560px">
			<tbody>
			<?php foreach ( $plugins as $name => $ok ) : ?>
				<tr><td><?php echo esc_html( $name ); ?></td><td><?php echo $ok ? '✅ Activo' : '⚠️ No detectado'; ?></td></tr>
			<?php endforeach; ?>
				<tr><td>Productos importados</td><td><?php echo esc_html( $total ); ?> (<?php echo esc_html( $pending ); ?> sin imágenes procesadas)</td></tr>
			</tbody>
		</table>
		<form method="post" style="margin-top:20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap" id="gtc-setup-form">
			<?php wp_nonce_field( 'gtc_setup' ); ?>
			<button class="button button-primary button-hero" name="gtc_run_setup" value="1">Paso A · Configurar sitio</button>
			<button class="button button-secondary button-hero" name="gtc_run_products" value="1" id="gtc-products-btn">Paso B · Procesar imágenes de productos</button>
			<label><input type="checkbox" name="gtc_gallery" value="1" <?php checked( ! isset( $_POST['gtc_run_products'] ) || ! empty( $_POST['gtc_gallery'] ) ); ?>> Descargar también la galería adicional (fotos originales)</label>
		</form>
		<?php if ( $log ) : ?>
			<h2>Resultado</h2>
			<ol>
				<?php foreach ( $log as $line ) : ?>
					<li><?php echo esc_html( $line ); ?></li>
				<?php endforeach; ?>
			</ol>
		<?php endif; ?>
		<?php if ( $continue ) : ?>
			<p><strong>Procesando el siguiente lote automáticamente…</strong> (no cierres esta pestaña)</p>
			<script>setTimeout(function(){ document.getElementById('gtc-products-btn').click(); }, 800);</script>
		<?php endif; ?>
	</div>
	<?php
}

/**
 * Paso A. Es idempotente: se puede correr varias veces.
 */
function gtc_run_setup() {
	$log = array();
	@set_time_limit( 600 ); // phpcs:ignore

	$map   = gtc_setup_media( $log );
	$posts = get_posts(
		array(
			'post_type'        => array( 'page', 'post', 'elementor_library' ),
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'lang'             => '',
			'meta_key'         => '_gtc_group', // phpcs:ignore
		)
	);
	$extra = get_posts(
		array(
			'post_type'        => array( 'page', 'post', 'elementor_library' ),
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'lang'             => '',
			'meta_query'       => array( // phpcs:ignore
				array( 'key' => '_elementor_data', 'value' => 'gtc-assets.local', 'compare' => 'LIKE' ),
			),
		)
	);
	$ids = wp_list_pluck( $posts, 'ID' );
	foreach ( $extra as $e ) {
		if ( ! in_array( $e->ID, $ids, true ) ) {
			$posts[] = $e;
		}
	}
	$log[] = sprintf( 'Páginas, entradas y plantillas GENTEC encontradas: %d.', count( $posts ) );

	gtc_setup_elementor_data( $posts, $map, $log );
	gtc_setup_featured( $posts, $map, $log );
	gtc_setup_polylang( $posts, $log );
	$pages = gtc_setup_index_pages( $posts );
	gtc_setup_menus( $pages, $log );
	gtc_setup_reading( $pages, $map, $log );
	gtc_setup_elementor_kit( $log );
	gtc_setup_rank_math( $map, $log );

	if ( class_exists( '\Elementor\Plugin' ) ) {
		\Elementor\Plugin::$instance->files_manager->clear_cache();
		$log[] = 'Caché CSS de Elementor regenerada.';
	}
	update_option( 'gtc_setup_done', time() );
	$log[] = '¡Listo! Ahora ejecuta el Paso B para las imágenes de los productos.';
	return $log;
}

/* 1. Imágenes del tema → Biblioteca de medios ------------------------------ */
function gtc_setup_media( &$log ) {
	gtc_require_media();
	$alts = gtc_image_alts();
	$map  = get_option( 'gtc_media_map', array() );
	$new  = 0;
	foreach ( glob( GTC_DIR . 'assets/img/*.{jpg,jpeg,png,webp}', GLOB_BRACE ) as $file ) {
		$name = basename( $file );
		if ( ! empty( $map[ $name ] ) && get_post( $map[ $name ] ) ) {
			continue;
		}
		$key = pathinfo( $name, PATHINFO_FILENAME );
		$id  = gtc_sideload_file( $file, isset( $alts[ $key ] ) ? $alts[ $key ] : '' );
		if ( is_wp_error( $id ) ) {
			$log[] = 'Error al subir ' . $name . ': ' . $id->get_error_message();
			continue;
		}
		$map[ $name ] = $id;
		$new++;
	}
	update_option( 'gtc_media_map', $map );
	$log[] = sprintf( 'Imágenes del sitio en la biblioteca: %d (%d nuevas).', count( $map ), $new );
	return $map;
}

function gtc_require_media() {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
}

/** Copia un archivo local a la biblioteca con título/ALT. */
function gtc_sideload_file( $file, $alt = '', $parent = 0 ) {
	$tmp = wp_tempnam( basename( $file ) );
	copy( $file, $tmp );
	$id = media_handle_sideload( array( 'name' => basename( $file ), 'tmp_name' => $tmp ), $parent );
	if ( is_wp_error( $id ) ) {
		@unlink( $tmp ); // phpcs:ignore
		return $id;
	}
	if ( $alt ) {
		update_post_meta( $id, '_wp_attachment_image_alt', $alt );
		wp_update_post( array( 'ID' => $id, 'post_title' => $alt, 'post_excerpt' => $alt ) );
	}
	return $id;
}

/** Textos ALT optimizados para SEO de imágenes. */
function gtc_image_alts() {
	return array(
		'hero-gases-medicinales-hospital'          => 'Tomas de gases medicinales, flujómetro y caja de seccionamiento en pasillo de hospital',
		'hero-oxicorte-industrial'                 => 'Equipo de oxicorte industrial con regulador y antorcha GENTEC cortando acero',
		'hero-gases-especiales-alta-pureza'        => 'Panel de gases especiales y reguladores de alta pureza en laboratorio',
		'hero-criogenia'                           => 'Termos Dewar y válvulas criogénicas para nitrógeno líquido',
		'hero-manifold-oxigeno'                    => 'Manifold automático para oxígeno medicinal con banco de cilindros',
		'seccion-instalacion-red-gases'            => 'Instalación de red de gases medicinales con tubería de cobre',
		'seccion-compresores-medicinales'          => 'Compresores de aire medicinal y bombas de vacío en cuarto de máquinas de hospital',
		'seccion-almacen-distribucion'             => 'Almacén de distribución de equipos para gases GENTEC México en Tijuana',
		'certificado-distribuidor-autorizado-genstar' => 'Certificado de distribuidor autorizado Genstar Technologies para GENTEC México',
		'regulador-gentec-alta-presion'            => 'Regulador de alta presión marca GENTEC',
		'equipos-gases-medicinales-hospital-1'     => 'Flujómetros y equipos para gases medicinales GENTEC',
		'equipos-gases-medicinales-hospital-2'     => 'Equipos para gases medicinales GENTEC instalados en hospital',
		'equipos-gases-medicinales-hospital-3'     => 'Mantenimiento de equipos para gases medicinales',
		'og-gentec-mexico'                         => 'GENTEC México: equipos para gases medicinales e industriales',
		'logo-gentec'                              => 'Logotipo GENTEC',
		'logo-gentec-blanco'                       => 'Logotipo GENTEC',
		'icono-gentec'                             => 'Ícono GENTEC',
	);
}

/* 2. Imágenes de ejemplo dentro de Elementor → imágenes reales -------------- */
function gtc_replace_placeholders( &$node, $map ) {
	if ( is_array( $node ) ) {
		if ( isset( $node['url'] ) && is_string( $node['url'] ) && 0 === strpos( $node['url'], GTC_PLACEHOLDER ) ) {
			$file = substr( $node['url'], strlen( GTC_PLACEHOLDER ) );
			if ( ! empty( $map[ $file ] ) ) {
				$node['id']  = (int) $map[ $file ];
				$node['url'] = wp_get_attachment_url( $map[ $file ] );
				$alt         = get_post_meta( $map[ $file ], '_wp_attachment_image_alt', true );
				if ( array_key_exists( 'alt', $node ) && $alt ) {
					$node['alt'] = $alt;
				}
			} else {
				$node['url'] = GTC_URI . 'assets/img/' . $file;
			}
		}
		foreach ( $node as &$child ) {
			gtc_replace_placeholders( $child, $map );
		}
	} elseif ( is_string( $node ) && false !== strpos( $node, GTC_PLACEHOLDER ) ) {
		$node = preg_replace_callback(
			'#' . preg_quote( GTC_PLACEHOLDER, '#' ) . '([a-z0-9\-_\.]+)#i',
			function ( $m ) use ( $map ) {
				return ! empty( $map[ $m[1] ] ) ? wp_get_attachment_url( $map[ $m[1] ] ) : GTC_URI . 'assets/img/' . $m[1];
			},
			$node
		);
	}
}

function gtc_setup_elementor_data( $posts, $map, &$log ) {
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
		gtc_replace_placeholders( $data, $map );
		update_post_meta( $p->ID, '_elementor_data', wp_slash( wp_json_encode( $data ) ) );
		update_post_meta( $p->ID, '_elementor_edit_mode', 'builder' );
		delete_post_meta( $p->ID, '_elementor_css' );
		$n++;
	}
	$log[] = sprintf( 'Páginas de Elementor actualizadas: %d.', $n );
}

/* 3. Imágenes destacadas de páginas y blog ----------------------------------- */
function gtc_setup_featured( $posts, $map, &$log ) {
	$n = 0;
	foreach ( $posts as $p ) {
		$f = get_post_meta( $p->ID, '_gtc_featured', true );
		if ( $f && ! empty( $map[ $f ] ) ) {
			set_post_thumbnail( $p->ID, $map[ $f ] );
			$n++;
		}
	}
	$log[] = sprintf( 'Imágenes destacadas asignadas: %d.', $n );
}

/* 4. Polylang: idiomas y traducciones ---------------------------------------- */
function gtc_setup_polylang( $posts, &$log ) {
	if ( ! function_exists( 'pll_set_post_language' ) ) {
		$log[] = 'Polylang no está activo: se omitió el enlace de traducciones (el tema filtra por idioma igualmente).';
		return;
	}
	$langs = function_exists( 'pll_languages_list' ) ? pll_languages_list() : array();
	if ( ! in_array( 'es', $langs, true ) || ! in_array( 'en', $langs, true ) ) {
		$log[] = 'Faltan idiomas en Polylang. Crea Español (es) y English (en) en Idiomas → Idiomas y vuelve a ejecutar.';
		return;
	}
	// Activa traducción del CPT y la taxonomía.
	$opt                = get_option( 'polylang', array() );
	$opt['post_types']  = array_values( array_unique( array_merge( isset( $opt['post_types'] ) ? (array) $opt['post_types'] : array(), array( 'producto' ) ) ) );
	$opt['taxonomies']  = array_values( array_unique( array_merge( isset( $opt['taxonomies'] ) ? (array) $opt['taxonomies'] : array(), array( 'linea_producto' ) ) ) );
	$opt['hide_default'] = 1;
	$opt['force_lang']   = 1;
	update_option( 'polylang', $opt );

	$products = get_posts(
		array(
			'post_type'        => 'producto',
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'lang'             => '',
			'meta_key'         => '_gtc_group', // phpcs:ignore
		)
	);
	$groups = array();
	foreach ( array_merge( $posts, $products ) as $p ) {
		$lang = get_post_meta( $p->ID, '_gtc_lang', true );
		$grp  = get_post_meta( $p->ID, '_gtc_group', true );
		if ( ! $lang ) {
			continue;
		}
		pll_set_post_language( $p->ID, $lang );
		$groups[ $p->post_type . ':' . $grp ][ $lang ] = $p->ID;
	}
	foreach ( $groups as $g ) {
		if ( count( $g ) > 1 ) {
			pll_save_post_translations( $g );
		}
	}
	$tgroups = array();
	foreach ( get_terms( array( 'taxonomy' => array( 'category', 'linea_producto' ), 'hide_empty' => false, 'lang' => '' ) ) as $t ) {
		$lang = get_term_meta( $t->term_id, '_gtc_lang', true );
		$grp  = get_term_meta( $t->term_id, '_gtc_group', true );
		if ( ! $lang ) {
			continue;
		}
		pll_set_term_language( $t->term_id, $lang );
		$tgroups[ $t->taxonomy . ':' . $grp ][ $lang ] = $t->term_id;
	}
	foreach ( $tgroups as $g ) {
		if ( count( $g ) > 1 ) {
			pll_save_term_translations( $g );
		}
	}
	$log[] = sprintf( 'Polylang: %d grupos de contenido y %d de categorías enlazados ES⇄EN (incluye %d productos).', count( $groups ), count( $tgroups ), count( $products ) );
}

function gtc_setup_index_pages( $posts ) {
	$pages = array();
	foreach ( $posts as $p ) {
		if ( 'page' !== $p->post_type ) {
			continue;
		}
		$pages[ get_post_meta( $p->ID, '_gtc_lang', true ) ][ get_post_meta( $p->ID, '_gtc_group', true ) ] = $p->ID;
	}
	return $pages;
}

/** Término raíz de una línea en un idioma. */
function gtc_setup_line_term( $group, $lang ) {
	$t = get_terms(
		array(
			'taxonomy'   => 'linea_producto',
			'hide_empty' => false,
			'lang'       => '',
			'meta_query' => array( // phpcs:ignore
				'relation' => 'AND',
				array( 'key' => '_gtc_group', 'value' => $group ),
				array( 'key' => '_gtc_lang', 'value' => $lang ),
			),
		)
	);
	return ( ! is_wp_error( $t ) && $t ) ? $t[0] : null;
}

/* 5. Menús ES / EN ---------------------------------------------------------- */
function gtc_add_menu_item( $menu_id, $args, $parent = 0 ) {
	$args = wp_parse_args( $args, array( 'menu-item-status' => 'publish', 'menu-item-parent-id' => $parent ) );
	return wp_update_nav_menu_item( $menu_id, 0, $args );
}

function gtc_menu_page( $menu_id, $page_id, $title, $parent = 0 ) {
	if ( ! $page_id ) {
		return 0;
	}
	return gtc_add_menu_item(
		$menu_id,
		array(
			'menu-item-title'     => $title,
			'menu-item-object'    => 'page',
			'menu-item-object-id' => $page_id,
			'menu-item-type'      => 'post_type',
		),
		$parent
	);
}

function gtc_setup_menus( $pages, &$log ) {
	$locations = array();
	foreach ( array( 'es', 'en' ) as $lang ) {
		if ( empty( $pages[ $lang ] ) ) {
			continue;
		}
		$es = 'es' === $lang;
		$p  = $pages[ $lang ];
		foreach ( array( 'main', 'footer' ) as $kind ) {
			$name = ( 'main' === $kind ? 'Menú principal' : 'Menú pie' ) . ' ' . strtoupper( $lang );
			$old  = wp_get_nav_menu_object( $name );
			if ( $old ) {
				wp_delete_nav_menu( $old->term_id );
			}
			$menu_id = wp_create_nav_menu( $name );
			if ( is_wp_error( $menu_id ) ) {
				continue;
			}
			if ( 'main' === $kind ) {
				gtc_menu_page( $menu_id, isset( $p['home'] ) ? $p['home'] : 0, $es ? 'Inicio' : 'Home' );
				gtc_menu_page( $menu_id, isset( $p['nosotros'] ) ? $p['nosotros'] : 0, $es ? 'Nosotros' : 'About' );
				$cat = gtc_menu_page( $menu_id, isset( $p['catalogo'] ) ? $p['catalogo'] : 0, $es ? 'Catálogo' : 'Catalog' );
				foreach ( array( 'medicinal', 'industrial', 'especiales', 'criogenia' ) as $g ) {
					$t = gtc_setup_line_term( $g, $lang );
					if ( $t ) {
						gtc_add_menu_item(
							$menu_id,
							array(
								'menu-item-title'     => $t->name,
								'menu-item-object'    => 'linea_producto',
								'menu-item-object-id' => $t->term_id,
								'menu-item-type'      => 'taxonomy',
							),
							$cat
						);
					}
				}
				gtc_menu_page( $menu_id, isset( $p['servicios'] ) ? $p['servicios'] : 0, $es ? 'Servicios' : 'Services' );
				gtc_menu_page( $menu_id, isset( $p['blog'] ) ? $p['blog'] : 0, 'Blog' );
				gtc_menu_page( $menu_id, isset( $p['contacto'] ) ? $p['contacto'] : 0, $es ? 'Contacto' : 'Contact' );
				$locations['menu-1'][ $lang ] = $menu_id;
			} else {
				foreach ( array( 'nosotros', 'catalogo', 'servicios', 'blog', 'contacto', 'privacidad' ) as $g ) {
					if ( isset( $p[ $g ] ) ) {
						gtc_menu_page( $menu_id, $p[ $g ], get_the_title( $p[ $g ] ) );
					}
				}
				$locations['menu-2'][ $lang ] = $menu_id;
			}
		}
	}
	$theme_locs = get_theme_mod( 'nav_menu_locations', array() );
	foreach ( $locations as $loc => $by_lang ) {
		if ( isset( $by_lang['es'] ) ) {
			$theme_locs[ $loc ] = $by_lang['es'];
		}
	}
	set_theme_mod( 'nav_menu_locations', $theme_locs );
	if ( function_exists( 'pll_set_post_language' ) ) {
		$opt = get_option( 'polylang', array() );
		foreach ( $locations as $loc => $by_lang ) {
			$opt['nav_menus'][ get_stylesheet() ][ $loc ] = $by_lang;
		}
		update_option( 'polylang', $opt );
	}
	$log[] = 'Menús principal y de pie creados en ES y EN (Catálogo con submenú de las 4 líneas).';
}

/* 6. Portada, enlaces permanentes, logo, título ---------------------------- */
function gtc_setup_reading( $pages, $map, &$log ) {
	if ( ! empty( $pages['es']['home'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $pages['es']['home'] );
	}
	update_option( 'blogname', 'GENTEC México' );
	update_option( 'blogdescription', 'Equipos para gases medicinales, industriales, especiales y criogenia' );
	update_option( 'permalink_structure', '/%postname%/' );
	update_option( 'timezone_string', 'America/Tijuana' );
	update_option( 'WPLANG', 'es_MX' );
	if ( ! empty( $map['logo-gentec.png'] ) && ! has_custom_logo() ) {
		set_theme_mod( 'custom_logo', (int) $map['logo-gentec.png'] );
	}
	if ( ! empty( $map['icono-gentec.png'] ) && ! get_option( 'site_icon' ) ) {
		update_option( 'site_icon', (int) $map['icono-gentec.png'] );
	}
	if ( ! empty( $map['hero-gases-medicinales-hospital.jpg'] ) ) {
		update_option( 'gtc_hero_preload', wp_get_attachment_url( $map['hero-gases-medicinales-hospital.jpg'] ) );
	}
	flush_rewrite_rules();
	$log[] = 'Portada estática, enlaces /%postname%/, zona horaria America/Tijuana, logo e ícono configurados.';
}

/* 7. Kit de Elementor: colores y tipografías globales ---------------------- */
function gtc_setup_elementor_kit( &$log ) {
	update_option( 'elementor_cpt_support', array( 'page', 'post', 'producto' ) );
	update_option( 'elementor_disable_color_schemes', 'yes' );
	update_option( 'elementor_disable_typography_schemes', 'yes' );
	update_option( 'elementor_experiment-container', 'active' );
	update_option( 'elementor_load_fa4_shim', 'yes' );

	$kit_id = (int) get_option( 'elementor_active_kit' );
	if ( ! $kit_id ) {
		$log[] = 'No se encontró el Kit activo de Elementor.';
		return;
	}
	$s = get_post_meta( $kit_id, '_elementor_page_settings', true );
	$s = is_array( $s ) ? $s : array();

	$s['system_colors']     = array(
		array( '_id' => 'primary', 'title' => 'Azul petróleo GENTEC', 'color' => '#0089A9' ),
		array( '_id' => 'secondary', 'title' => 'Rojo GENTEC', 'color' => '#D41B29' ),
		array( '_id' => 'text', 'title' => 'Texto', 'color' => '#20323E' ),
		array( '_id' => 'accent', 'title' => 'Cian', 'color' => '#3FD8EE' ),
	);
	$s['custom_colors']     = array(
		array( '_id' => 'gtcnavy', 'title' => 'Azul noche', 'color' => '#061823' ),
		array( '_id' => 'gtcnavy3', 'title' => 'Azul acero', 'color' => '#10344A' ),
		array( '_id' => 'gtcice', 'title' => 'Blanco hielo', 'color' => '#F2F7FA' ),
		array( '_id' => 'gtcmuted', 'title' => 'Gris texto', 'color' => '#5B7180' ),
		array( '_id' => 'gtcsteel', 'title' => 'Acero', 'color' => '#8AA1AF' ),
	);
	$s['system_typography'] = array(
		array( '_id' => 'primary', 'title' => 'Títulos', 'typography_typography' => 'custom', 'typography_font_family' => 'Sora', 'typography_font_weight' => '700' ),
		array( '_id' => 'secondary', 'title' => 'Subtítulos', 'typography_typography' => 'custom', 'typography_font_family' => 'Sora', 'typography_font_weight' => '600' ),
		array( '_id' => 'text', 'title' => 'Texto', 'typography_typography' => 'custom', 'typography_font_family' => 'Inter', 'typography_font_weight' => '400' ),
		array( '_id' => 'accent', 'title' => 'Botones', 'typography_typography' => 'custom', 'typography_font_family' => 'Inter', 'typography_font_weight' => '700' ),
	);
	$s['body_background_background'] = 'classic';
	$s['body_background_color']      = '#FFFFFF';
	$s['body_color']                 = '#20323E';
	$s['link_normal_color']          = '#0089A9';
	$s['link_hover_color']           = '#D41B29';
	$s['container_width']            = array( 'unit' => 'px', 'size' => 1280 );
	$s['site_name']                  = 'GENTEC México';
	update_post_meta( $kit_id, '_elementor_page_settings', $s );
	$log[] = 'Kit de Elementor: paleta GENTEC (azul petróleo, rojo, azul noche, hielo) y tipografías Sora + Inter aplicadas.';
}

/* 8. Rank Math: SEO local + títulos + sitemap -------------------------------- */
function gtc_setup_rank_math( $map, &$log ) {
	if ( ! defined( 'RANK_MATH_VERSION' ) ) {
		$log[] = 'Rank Math no está activo: se omitió la configuración SEO (el tema imprime metadatos y schema de respaldo).';
		return;
	}
	$i = gtc_info();

	$modules = get_option( 'rank_math_modules', array() );
	foreach ( array( 'local-seo', 'rich-snippet', 'sitemap', 'image-seo', 'link-counter', '404-monitor', 'redirections', 'analytics', 'seo-analysis' ) as $m ) {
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
	$t['website_alternate_name'] = 'Special Gas Accessories';
	$t['local_business_type']    = 'Store';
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
		array( 'type' => 'sales', 'number' => $i['phone_e164'] ),
		array( 'type' => 'customer support', 'number' => $i['phone2_e164'] ),
	);
	$t['email']          = $i['email'];
	$t['price_range']    = '$$';
	$t['opening_hours']  = array();
	foreach ( array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ) as $d ) {
		$t['opening_hours'][] = array( 'day' => $d, 'time' => '08:00-18:00' );
	}
	$t['opening_hours'][]       = array( 'day' => 'Saturday', 'time' => '08:00-13:00' );
	$t['opening_hours_format']  = 'off';
	$t['geo']                   = $i['lat'] . ', ' . $i['lng'];
	if ( ! empty( $map['logo-gentec.png'] ) ) {
		$t['knowledgegraph_logo']    = wp_get_attachment_url( $map['logo-gentec.png'] );
		$t['knowledgegraph_logo_id'] = $map['logo-gentec.png'];
	}
	if ( ! empty( $map['og-gentec-mexico.jpg'] ) ) {
		$t['open_graph_image']    = wp_get_attachment_url( $map['og-gentec-mexico.jpg'] );
		$t['open_graph_image_id'] = $map['og-gentec-mexico.jpg'];
	}
	$t['title_separator']              = '|';
	$t['homepage_title']               = 'Equipos para Gases Medicinales e Industriales | GENTEC México';
	$t['homepage_description']         = 'Distribuidor autorizado GENTEC® en México: flujómetros, reguladores, manifolds, tomas medicinales, alta pureza y criogenia. Envío a todo México.';
	$t['pt_post_title']                = '%title% %sep% Blog GENTEC México';
	$t['pt_page_title']                = '%title% %sep% %sitename%';
	$t['pt_post_default_rich_snippet'] = 'article';
	$t['pt_post_default_article_type'] = 'BlogPosting';
	$t['pt_producto_title']            = '%title% %sep% %sitename%';
	$t['pt_producto_description']      = '%excerpt%';
	$t['pt_producto_default_rich_snippet'] = 'off'; // El tema genera el schema Product (marca, modelo, fabricante).
	$t['pt_producto_add_meta_box']     = 'on';
	$t['pt_producto_robots']           = array( 'index' );
	$t['tax_linea_producto_title']     = '%term% %sep% Catálogo GENTEC México';
	$t['tax_linea_producto_description'] = '%term_description%';
	$t['tax_linea_producto_add_meta_box'] = 'on';
	$t['tax_linea_producto_robots']    = array( 'index' );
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
	$g['img_alt_format']           = '%title%';
	$g['add_img_title']            = 'on';
	$g['img_title_format']         = '%title%';
	update_option( 'rank-math-options-general', $g );

	$sm = get_option( 'rank-math-options-sitemap', array() );
	$sm = is_array( $sm ) ? $sm : array();
	$sm['include_images']            = 'on';
	$sm['pt_page_sitemap']           = 'on';
	$sm['pt_post_sitemap']           = 'on';
	$sm['pt_producto_sitemap']       = 'on';
	$sm['pt_attachment_sitemap']     = 'off';
	$sm['tax_category_sitemap']      = 'on';
	$sm['tax_linea_producto_sitemap'] = 'on';
	$sm['tax_post_tag_sitemap']      = 'off';
	$sm['items_per_page']            = 200;
	update_option( 'rank-math-options-sitemap', $sm );

	$log[] = 'Rank Math: SEO local (Store) con horario, teléfonos y geo; plantillas de títulos de productos y catálogo; sitemap con productos, líneas e imágenes; breadcrumbs.';
}

/* 9. Productos: imagen destacada + galería (por lotes) ------------------------ */
function gtc_products_pending_ids( $limit ) {
	return get_posts(
		array(
			'post_type'        => 'producto',
			'post_status'      => 'any',
			'posts_per_page'   => $limit,
			'fields'           => 'ids',
			'suppress_filters' => true,
			'lang'             => '',
			'orderby'          => 'ID',
			'order'            => 'ASC',
			'meta_query'       => array( // phpcs:ignore
				array( 'key' => '_gtc_img_done', 'compare' => 'NOT EXISTS' ),
			),
		)
	);
}

function gtc_setup_products_batch( $gallery ) {
	gtc_require_media();
	@set_time_limit( 300 ); // phpcs:ignore
	$log    = array();
	$fmap   = get_option( 'gtc_product_media', array() ); // archivo local → ID.
	$rmap   = get_option( 'gtc_remote_media', array() );  // md5(url) → ID.
	$ids    = gtc_products_pending_ids( GTC_BATCH );
	$thumbs = 0;
	$gal    = 0;
	foreach ( $ids as $pid ) {
		$title = get_the_title( $pid );
		$f     = get_post_meta( $pid, '_gtc_featured', true );
		if ( $f && file_exists( GTC_DIR . 'assets/productos/' . $f ) ) {
			if ( empty( $fmap[ $f ] ) || ! get_post( $fmap[ $f ] ) ) {
				$aid = gtc_sideload_file( GTC_DIR . 'assets/productos/' . $f, $title . ' – GENTEC' );
				if ( ! is_wp_error( $aid ) ) {
					$fmap[ $f ] = $aid;
				}
			}
			if ( ! empty( $fmap[ $f ] ) ) {
				set_post_thumbnail( $pid, $fmap[ $f ] );
				$thumbs++;
			}
		}
		if ( $gallery ) {
			$urls = array_filter( array_map( 'trim', explode( "\n", (string) get_post_meta( $pid, '_gtc_gallery_src', true ) ) ) );
			$gids = array();
			foreach ( $urls as $n => $url ) {
				$k = md5( $url );
				if ( empty( $rmap[ $k ] ) || ! get_post( $rmap[ $k ] ) ) {
					$tmp = download_url( $url, 60 );
					if ( is_wp_error( $tmp ) ) {
						continue;
					}
					$ext  = strtolower( pathinfo( wp_parse_url( rawurldecode( $url ), PHP_URL_PATH ), PATHINFO_EXTENSION ) );
					$ext  = in_array( $ext, array( 'jpg', 'jpeg', 'png', 'webp', 'gif' ), true ) ? $ext : 'jpg';
					$base = get_post_field( 'post_name', $pid );
					$aid  = media_handle_sideload( array( 'name' => $base . '-' . ( $n + 2 ) . '.' . $ext, 'tmp_name' => $tmp ), 0 );
					if ( is_wp_error( $aid ) ) {
						@unlink( $tmp ); // phpcs:ignore
						continue;
					}
					$alt = $title . ' – ' . ( $n + 2 );
					update_post_meta( $aid, '_wp_attachment_image_alt', $alt );
					wp_update_post( array( 'ID' => $aid, 'post_title' => $alt ) );
					$rmap[ $k ] = $aid;
				}
				$gids[] = (int) $rmap[ $k ];
				$gal++;
			}
			if ( $gids ) {
				update_post_meta( $pid, '_gtc_gallery', implode( ',', $gids ) );
			}
		}
		update_post_meta( $pid, '_gtc_img_done', 1 );
	}
	update_option( 'gtc_product_media', $fmap, false );
	update_option( 'gtc_remote_media', $rmap, false );

	$remaining = count( gtc_products_pending_ids( 100000 ) );
	$log[]     = sprintf( 'Lote procesado: %d productos · %d imágenes destacadas · %d imágenes de galería.', count( $ids ), $thumbs, $gal );
	$log[]     = sprintf( 'Pendientes: %d productos.', $remaining );

	if ( 0 === $remaining ) {
		// Miniaturas de categorías.
		$n = 0;
		foreach ( get_terms( array( 'taxonomy' => 'linea_producto', 'hide_empty' => false, 'lang' => '' ) ) as $t ) {
			$f = get_term_meta( $t->term_id, '_gtc_thumb', true );
			if ( ! $f || get_term_meta( $t->term_id, '_gtc_thumb_id', true ) || ! file_exists( GTC_DIR . 'assets/productos/' . $f ) ) {
				continue;
			}
			if ( empty( $fmap[ $f ] ) ) {
				$aid = gtc_sideload_file( GTC_DIR . 'assets/productos/' . $f, $t->name . ' – GENTEC' );
				if ( is_wp_error( $aid ) ) {
					continue;
				}
				$fmap[ $f ] = $aid;
			}
			update_term_meta( $t->term_id, '_gtc_thumb_id', (int) $fmap[ $f ] );
			$n++;
		}
		update_option( 'gtc_product_media', $fmap, false );
		update_option( 'gtc_products_done', time() );
		$log[] = sprintf( 'Miniaturas de categorías asignadas: %d. ¡Catálogo completo!', $n );
	}
	return array( 'log' => $log, 'remaining' => $remaining );
}
