<?php
/**
 * Configuración en un clic (Apariencia → Museo de Cera: Configuración).
 *
 * Ejecutar DESPUÉS de importar el XML (Herramientas → Importar → WordPress):
 *  1. Sube las imágenes del tema a la Biblioteca de medios.
 *  2. Sustituye las imágenes de ejemplo dentro de las páginas de Elementor.
 *  3. Asigna imágenes destacadas.
 *  4. Asigna idiomas y enlaza traducciones ES ⇄ EN (Polylang).
 *  5. Crea los menús ES / EN con submenús y los asigna.
 *  6. Define portada, enlaces permanentes, logo y título del sitio.
 *  7. Aplica colores y tipografías globales al Kit de Elementor.
 *  8. Configura SEO Local en Rank Math (Museo, dirección, horario, teléfono).
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

const MCT_PLACEHOLDER = 'https://mct-assets.local/img/';

add_action(
	'admin_menu',
	function () {
		add_theme_page(
			__( 'Museo de Cera: Configuración', 'museo-cera-tijuana' ),
			__( 'Museo de Cera: Configuración', 'museo-cera-tijuana' ),
			'manage_options',
			'mct-setup',
			'mct_setup_page'
		);
	}
);

add_action(
	'admin_notices',
	function () {
		if ( get_option( 'mct_setup_done' ) || ! current_user_can( 'manage_options' ) ) {
			return;
		}
		$screen = get_current_screen();
		if ( $screen && 'appearance_page_mct-setup' === $screen->id ) {
			return;
		}
		echo '<div class="notice notice-info"><p><strong>Museo de Cera Tijuana:</strong> después de importar el XML, ejecuta la <a href="' . esc_url( admin_url( 'themes.php?page=mct-setup' ) ) . '">configuración en un clic</a>.</p></div>';
	}
);

function mct_setup_page() {
	$log = array();
	if ( isset( $_POST['mct_run_setup'] ) && check_admin_referer( 'mct_setup' ) && current_user_can( 'manage_options' ) ) {
		$log = mct_run_setup();
	}
	$plugins = array(
		'Elementor'          => did_action( 'elementor/loaded' ),
		'Elementor Pro'      => defined( 'ELEMENTOR_PRO_VERSION' ),
		'Polylang'           => function_exists( 'pll_set_post_language' ),
		'Rank Math SEO'      => defined( 'RANK_MATH_VERSION' ),
		'Rank Math SEO Pro'  => defined( 'RANK_MATH_PRO_VERSION' ),
	);
	?>
	<div class="wrap">
		<h1>Museo de Cera Tijuana — Configuración en un clic</h1>
		<p>Antes de ejecutar: 1) instala y activa los plugins de abajo; 2) en Polylang crea <strong>Español (es_MX) como idioma predeterminado</strong> e <strong>English (en_US)</strong>; 3) importa <code>museo-de-cera-tijuana.WordPress.xml</code> desde Herramientas → Importar → WordPress.</p>
		<table class="widefat striped" style="max-width:520px">
			<tbody>
			<?php foreach ( $plugins as $name => $ok ) : ?>
				<tr><td><?php echo esc_html( $name ); ?></td><td><?php echo $ok ? '✅ Activo' : '⚠️ No detectado'; ?></td></tr>
			<?php endforeach; ?>
			</tbody>
		</table>
		<form method="post" style="margin-top:20px">
			<?php wp_nonce_field( 'mct_setup' ); ?>
			<button class="button button-primary button-hero" name="mct_run_setup" value="1">Ejecutar configuración</button>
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
function mct_run_setup() {
	$log = array();
	@set_time_limit( 300 ); // phpcs:ignore

	mct_setup_elementor_features( $log );
	$map   = mct_setup_media( $log );
	$posts = get_posts(
		array(
			'post_type'        => array( 'page', 'post', 'elementor_library' ),
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'lang'             => '',
			'meta_key'         => '_mct_group', // phpcs:ignore
		)
	);
	// También plantillas importadas desde los JSON de Elementor (sin metadatos del museo).
	$extra = get_posts(
		array(
			'post_type'        => array( 'page', 'post', 'elementor_library' ),
			'post_status'      => 'any',
			'posts_per_page'   => -1,
			'suppress_filters' => true,
			'lang'             => '',
			'meta_query'       => array( // phpcs:ignore
				array( 'key' => '_elementor_data', 'value' => 'mct-assets.local', 'compare' => 'LIKE' ),
			),
		)
	);
	$ids = wp_list_pluck( $posts, 'ID' );
	foreach ( $extra as $e ) {
		if ( ! in_array( $e->ID, $ids, true ) ) {
			$posts[] = $e;
		}
	}
	$log[] = sprintf( 'Contenido del museo encontrado: %d entradas/páginas.', count( $posts ) );

	mct_setup_elementor_data( $posts, $map, $log );
	mct_setup_featured( $posts, $map, $log );
	mct_setup_polylang( $posts, $log );
	$pages = mct_setup_index_pages( $posts );
	mct_setup_menus( $pages, $log );
	mct_setup_reading( $pages, $map, $log );
	mct_setup_elementor_kit( $log );
	mct_setup_rank_math( $map, $log );

	if ( class_exists( '\Elementor\Plugin' ) ) {
		\Elementor\Plugin::$instance->files_manager->clear_cache();
		$log[] = 'Caché CSS de Elementor regenerada.';
	}
	update_option( 'mct_setup_done', time() );
	$log[] = '¡Listo! Revisa la portada y ajusta horarios/tarifas reales.';
	return $log;
}

/* 1. Imágenes del tema → Biblioteca de medios ------------------------------ */
function mct_setup_media( &$log ) {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';

	$alts = mct_image_alts();
	$map  = get_option( 'mct_media_map', array() );
	$dir  = MCT_DIR . 'assets/img/';
	$new  = 0;
	foreach ( glob( $dir . '*.{jpg,jpeg,png,webp}', GLOB_BRACE ) as $file ) {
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
	update_option( 'mct_media_map', $map );
	$log[] = sprintf( 'Imágenes en biblioteca: %d (%d nuevas).', count( $map ), $new );
	return $map;
}

/** Textos ALT optimizados para SEO de imágenes. */
function mct_image_alts() {
	return array(
		'fachada-museo-de-cera-tijuana'      => 'Edificio del Museo de Cera de Tijuana con su torre de reloj en la Zona Centro',
		'fachada-entrada-museo'              => 'Entrada del Museo de Cera de Tijuana, Wax Museum',
		'fachada-torre-reloj'                => 'Torre de reloj del Museo de Cera de Tijuana en la Calle 1ª',
		'banner-calle-museo'                 => 'Museo de Cera de Tijuana visto desde la Calle 1ª, Zona Centro',
		'sala-historia-prehispanica'         => 'Figuras de cera de la época prehispánica en la Sala de Historia',
		'figura-miguel-hidalgo'              => 'Figura de cera de Miguel Hidalgo tocando la campana de Dolores',
		'figura-venustiano-carranza'         => 'Figura de cera de Venustiano Carranza en la Sala de Política',
		'figura-mahatma-gandhi'              => 'Figura de cera de Mahatma Gandhi en el Museo de Cera de Tijuana',
		'figura-cantinflas'                  => 'Figura de cera de Cantinflas en la Sala de Celebridades',
		'sala-celebridades'                  => 'Sala de Celebridades del Museo de Cera de Tijuana',
		'figura-maria-felix'                 => 'Figura de cera de María Félix, La Doña',
		'figura-lola-beltran'                => 'Figura de cera de Lola Beltrán en el Museo de Cera de Tijuana',
		'figura-ramon-ayala'                 => 'Figura de cera de Ramón Ayala con su acordeón',
		'figura-harrison-ford'               => 'Figura de cera de Harrison Ford en el Museo de Cera de Tijuana',
		'figura-leonardo-da-vinci'           => 'Detalle de la figura de cera de Leonardo da Vinci',
		'sala-terror-hombre-lobo'            => 'Figura de cera del Hombre Lobo en la Mazmorra del Terror',
		'sala-terror-vampiro'                => 'Figura de cera de vampiro en la Mazmorra del Terror',
		'textura-collage-figuras'            => 'Collage de figuras de cera del Museo de Cera de Tijuana',
		'og-museo-de-cera-tijuana'           => 'Museo de Cera de Tijuana: el segundo museo de cera de Latinoamérica',
		'logo-oficial-museo-de-cera'         => 'Logotipo del Museo de Cera de Tijuana',
		'logo-oficial-museo-de-cera-claro'   => 'Logotipo del Museo de Cera de Tijuana',
		'icono-sitio-museo-de-cera'          => 'Ícono del Museo de Cera de Tijuana',
	);
}

/* 2. Imágenes de ejemplo dentro de Elementor → imágenes reales -------------- */
function mct_replace_placeholders( &$node, $map ) {
	if ( is_array( $node ) ) {
		if ( isset( $node['url'] ) && is_string( $node['url'] ) && 0 === strpos( $node['url'], MCT_PLACEHOLDER ) ) {
			$file = substr( $node['url'], strlen( MCT_PLACEHOLDER ) );
			if ( ! empty( $map[ $file ] ) ) {
				$node['id']  = (int) $map[ $file ];
				$node['url'] = wp_get_attachment_url( $map[ $file ] );
			}
		}
		foreach ( $node as &$child ) {
			mct_replace_placeholders( $child, $map );
		}
	} elseif ( is_string( $node ) && false !== strpos( $node, MCT_PLACEHOLDER ) ) {
		$node = preg_replace_callback(
			'#' . preg_quote( MCT_PLACEHOLDER, '#' ) . '([a-z0-9\-_\.]+)#i',
			function ( $m ) use ( $map ) {
				return ! empty( $map[ $m[1] ] ) ? wp_get_attachment_url( $map[ $m[1] ] ) : MCT_URI . 'assets/img/' . $m[1];
			},
			$node
		);
	}
}

function mct_setup_elementor_data( $posts, $map, &$log ) {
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
		mct_replace_placeholders( $data, $map );
		mct_fix_layout( $data );
		update_post_meta( $p->ID, '_elementor_data', wp_slash( wp_json_encode( $data ) ) );
		update_post_meta( $p->ID, '_elementor_edit_mode', 'builder' );
		delete_post_meta( $p->ID, '_elementor_css' );
		$n++;
	}
	$log[] = sprintf( 'Páginas de Elementor actualizadas: %d.', $n );
}

/* 0. Requisitos de Elementor: contenedores Flexbox activos y avisos --------- */
function mct_setup_elementor_features( &$log ) {
	foreach ( array( 'container', 'nested-elements' ) as $exp ) {
		if ( 'active' !== get_option( 'elementor_experiment-' . $exp ) ) {
			update_option( 'elementor_experiment-' . $exp, 'active' );
			$log[] = 'Elementor: se activó la función "' . $exp . '" (contenedores Flexbox).';
		}
	}
	if ( ! defined( 'ELEMENTOR_VERSION' ) ) {
		$log[] = 'AVISO: Elementor no está activo. Actívalo y vuelve a ejecutar la configuración.';
	} elseif ( defined( 'ELEMENTOR_PRO_VERSION' ) && version_compare( ELEMENTOR_PRO_VERSION, '3.20', '<' ) ) {
		$log[] = 'AVISO: Elementor Pro ' . ELEMENTOR_PRO_VERSION . ' es muy antiguo para Elementor ' . ELEMENTOR_VERSION . '. Actualízalo.';
	}
	if ( ! class_exists( 'RankMath' ) ) {
		$log[] = 'AVISO: Rank Math no está activo. Instálalo y vuelve a ejecutar la configuración para aplicar el SEO.';
	}
	if ( ! function_exists( 'pll_set_post_language' ) ) {
		$log[] = 'AVISO: Polylang no está activo. Actívalo y vuelve a ejecutar la configuración para enlazar Español/English.';
	}
}

/**
 * Corrige el layout de contenedores: los hijos con ancho en % pasan a "ancho completo"
 * y las filas reciben la clase mct-row. Idempotente (marca `_mct_w`).
 */
function mct_fix_layout( &$elements, $parent_row = false, $depth = 0 ) {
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
			if ( ! in_array( 'mct-row', preg_split( '/\s+/', $cls ), true ) ) {
				$s['css_classes'] = trim( $cls . ' mct-row' );
			}
		}
		if ( $depth > 0 && isset( $s['width'] ) ) {
			$s['content_width'] = 'full';
			if ( $parent_row && empty( $s['_mct_w'] ) ) {
				foreach ( array( 'width', 'width_tablet' ) as $k ) {
					if ( isset( $s[ $k ]['size'] ) && '' !== $s[ $k ]['size'] && (float) $s[ $k ]['size'] < 100 ) {
						$s[ $k ]['size'] = (float) $s[ $k ]['size'] - 3;
					}
				}
				$s['_mct_w'] = '1';
			}
		}
		unset( $s );
		if ( isset( $el['elements'] ) ) {
			mct_fix_layout( $el['elements'], $row, $depth + 1 );
		}
	}
	unset( $el );
}

/* 3. Imágenes destacadas ------------------------------------------------------ */
function mct_setup_featured( $posts, $map, &$log ) {
	$n = 0;
	foreach ( $posts as $p ) {
		$f = get_post_meta( $p->ID, '_mct_featured', true );
		if ( $f && ! empty( $map[ $f ] ) ) {
			set_post_thumbnail( $p->ID, $map[ $f ] );
			$n++;
		}
	}
	$log[] = sprintf( 'Imágenes destacadas asignadas: %d.', $n );
}

/* 4. Polylang: idiomas y traducciones ---------------------------------------- */
function mct_setup_polylang( $posts, &$log ) {
	if ( ! function_exists( 'pll_set_post_language' ) ) {
		$log[] = 'Polylang no está activo: se omitió el enlace de traducciones.';
		return;
	}
	$langs = function_exists( 'pll_languages_list' ) ? pll_languages_list() : array();
	if ( ! in_array( 'es', $langs, true ) || ! in_array( 'en', $langs, true ) ) {
		$log[] = 'Faltan idiomas en Polylang. Crea Español (es) y English (en) en Idiomas → Idiomas y vuelve a ejecutar.';
		return;
	}
	$groups = array();
	foreach ( $posts as $p ) {
		$lang = get_post_meta( $p->ID, '_mct_lang', true );
		$grp  = get_post_meta( $p->ID, '_mct_group', true );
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
	// Categorías y etiquetas.
	$tgroups = array();
	foreach ( get_terms( array( 'taxonomy' => array( 'category', 'post_tag' ), 'hide_empty' => false, 'lang' => '' ) ) as $t ) {
		$lang = get_term_meta( $t->term_id, '_mct_lang', true );
		$grp  = get_term_meta( $t->term_id, '_mct_group', true );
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
	$log[] = sprintf( 'Polylang: %d grupos de traducción ES⇄EN enlazados.', count( $groups ) + count( $tgroups ) );
}

function mct_setup_index_pages( $posts ) {
	$pages = array();
	foreach ( $posts as $p ) {
		if ( 'page' !== $p->post_type ) {
			continue;
		}
		$pages[ get_post_meta( $p->ID, '_mct_lang', true ) ][ get_post_meta( $p->ID, '_mct_group', true ) ] = $p->ID;
	}
	return $pages;
}

/* 5. Menús ES / EN ---------------------------------------------------------- */
function mct_menu_structure( $lang ) {
	$es = 'es' === $lang;
	return array(
		array( 'home', $es ? 'Inicio' : 'Home' ),
		array(
			'historia',
			$es ? 'Nosotros' : 'About',
			array(
				array( 'historia', $es ? 'Historia' : 'Our history', '' ),
				array( 'historia', $es ? '¿Por qué te gustará?' : 'Why you will love it', '#por-que' ),
				array( 'historia', $es ? 'El arte de la cera' : 'The art of wax', '#arte' ),
			),
		),
		array(
			'salas',
			$es ? 'Salas' : 'Exhibits',
			array(
				array( 'salas', $es ? 'Sala de Historia' : 'History Hall', '#historia' ),
				array( 'salas', $es ? 'Sala de Política' : 'Politics Hall', '#politica' ),
				array( 'salas', $es ? 'Sala de Celebridades' : 'Celebrities Hall', '#celebridades' ),
				array( 'salas', $es ? 'Mazmorra del Terror' : 'Horror Dungeon', '#terror' ),
			),
		),
		array( 'galeria', $es ? 'Galería' : 'Gallery' ),
		array(
			'visita',
			$es ? 'Visítanos' : 'Visit',
			array(
				array( 'visita', $es ? 'Horarios y Tarifas' : 'Hours & Tickets', '#tarifas' ),
				array( 'visita', $es ? 'Cómo llegar' : 'How to get here', '#como-llegar' ),
				array( 'grupos', $es ? 'Grupos y Escuelas' : 'Groups & Schools', '' ),
				array( 'visita', $es ? 'Preguntas frecuentes' : 'FAQ', '#faq' ),
			),
		),
		array( 'blog', 'Blog' ),
		array( 'contacto', $es ? 'Contacto' : 'Contact' ),
	);
}

function mct_add_menu_item( $menu_id, $page_id, $title, $anchor = '', $parent = 0 ) {
	if ( ! $page_id ) {
		return 0;
	}
	if ( $anchor ) {
		return wp_update_nav_menu_item(
			$menu_id,
			0,
			array(
				'menu-item-title'     => $title,
				'menu-item-url'       => get_permalink( $page_id ) . $anchor,
				'menu-item-type'      => 'custom',
				'menu-item-status'    => 'publish',
				'menu-item-parent-id' => $parent,
			)
		);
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

function mct_setup_menus( $pages, &$log ) {
	$locations = array();
	foreach ( array( 'es', 'en' ) as $lang ) {
		if ( empty( $pages[ $lang ] ) ) {
			continue;
		}
		$p = $pages[ $lang ];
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
				foreach ( mct_menu_structure( $lang ) as $item ) {
					$parent = mct_add_menu_item( $menu_id, isset( $p[ $item[0] ] ) ? $p[ $item[0] ] : 0, $item[1] );
					if ( ! empty( $item[2] ) ) {
						foreach ( $item[2] as $sub ) {
							mct_add_menu_item( $menu_id, isset( $p[ $sub[0] ] ) ? $p[ $sub[0] ] : 0, $sub[1], $sub[2], $parent );
						}
					}
				}
				$locations['menu-1'][ $lang ] = $menu_id;
			} else {
				foreach ( array( 'historia', 'salas', 'galeria', 'visita', 'grupos', 'blog', 'contacto', 'privacidad' ) as $g ) {
					if ( isset( $p[ $g ] ) ) {
						mct_add_menu_item( $menu_id, $p[ $g ], get_the_title( $p[ $g ] ) );
					}
				}
				$locations['menu-2'][ $lang ] = $menu_id;
			}
		}
	}
	// Asignación de ubicaciones (por idioma con Polylang).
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
	$log[] = 'Menús principal y de pie creados en ES y EN (con submenús de Salas, El Museo y Visítanos).';
}

/* 6. Portada, enlaces permanentes, logo, título ---------------------------- */
function mct_setup_reading( $pages, $map, &$log ) {
	if ( ! empty( $pages['es']['home'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $pages['es']['home'] );
		update_option( 'page_for_posts', 0 ); // El Blog es una página de Elementor con el widget Entradas.
	}
	update_option( 'blogname', 'Museo de Cera de Tijuana' );
	update_option( 'blogdescription', 'Más de 80 figuras de cera de personajes históricos y leyendas desde 1993' );
	update_option( 'permalink_structure', '/%postname%/' );
	update_option( 'timezone_string', 'America/Tijuana' );
	update_option( 'WPLANG', 'es_MX' );
	if ( ! empty( $map['logo-oficial-museo-de-cera-claro.png'] ) && ! has_custom_logo() ) {
		set_theme_mod( 'custom_logo', (int) $map['logo-oficial-museo-de-cera-claro.png'] );
	}
	if ( ! empty( $map['icono-sitio-museo-de-cera.png'] ) && ! get_option( 'site_icon' ) ) {
		update_option( 'site_icon', (int) $map['icono-sitio-museo-de-cera.png'] );
	}
	if ( ! empty( $map['fachada-museo-de-cera-tijuana.jpg'] ) ) {
		update_option( 'mct_hero_preload', wp_get_attachment_url( $map['fachada-museo-de-cera-tijuana.jpg'] ) );
	}
	flush_rewrite_rules();
	$log[] = 'Portada estática, enlaces /%postname%/, zona horaria America/Tijuana y logo configurados.';
}

/* 7. Kit de Elementor: colores y tipografías globales ---------------------- */
function mct_setup_elementor_kit( &$log ) {
	$kit_id = (int) get_option( 'elementor_active_kit' );
	if ( ! $kit_id ) {
		$log[] = 'No se encontró el Kit activo de Elementor.';
		return;
	}
	$s = get_post_meta( $kit_id, '_elementor_page_settings', true );
	$s = is_array( $s ) ? $s : array();

	$s['system_colors']     = array(
		array( '_id' => 'primary', 'title' => 'Oro antiguo', 'color' => '#C9A15B' ),
		array( '_id' => 'secondary', 'title' => 'Carmesí', 'color' => '#8E1B23' ),
		array( '_id' => 'text', 'title' => 'Texto cera', 'color' => '#D9C8AA' ),
		array( '_id' => 'accent', 'title' => 'Marfil', 'color' => '#F3E6CF' ),
	);
	$s['custom_colors']     = array(
		array( '_id' => 'mctnegro', 'title' => 'Negro museo', 'color' => '#0B0907' ),
		array( '_id' => 'mctnegro2', 'title' => 'Negro cálido', 'color' => '#15110D' ),
		array( '_id' => 'mctoroclaro', 'title' => 'Oro claro', 'color' => '#E8C98A' ),
		array( '_id' => 'mctjade', 'title' => 'Jade prehispánico', 'color' => '#1F6F5C' ),
		array( '_id' => 'mctrosa', 'title' => 'Rosa mexicano', 'color' => '#D6336C' ),
	);
	$s['system_typography'] = array(
		array( '_id' => 'primary', 'title' => 'Títulos', 'typography_typography' => 'custom', 'typography_font_family' => 'Cinzel', 'typography_font_weight' => '600' ),
		array( '_id' => 'secondary', 'title' => 'Acento', 'typography_typography' => 'custom', 'typography_font_family' => 'Playfair Display', 'typography_font_weight' => '500', 'typography_font_style' => 'italic' ),
		array( '_id' => 'text', 'title' => 'Texto', 'typography_typography' => 'custom', 'typography_font_family' => 'Manrope', 'typography_font_weight' => '400' ),
		array( '_id' => 'accent', 'title' => 'Botones', 'typography_typography' => 'custom', 'typography_font_family' => 'Manrope', 'typography_font_weight' => '800', 'typography_text_transform' => 'uppercase', 'typography_letter_spacing' => array( 'unit' => 'em', 'size' => 0.18 ) ),
	);
	$s['body_background_background'] = 'classic';
	$s['body_background_color']      = '#0B0907';
	$s['body_color']                 = '#D9C8AA';
	$s['link_normal_color']          = '#E8C98A';
	$s['container_width']            = array( 'unit' => 'px', 'size' => 1280 );
	$s['site_name']                  = 'Museo de Cera de Tijuana';
	update_post_meta( $kit_id, '_elementor_page_settings', $s );

	update_option( 'elementor_disable_color_schemes', 'yes' );
	update_option( 'elementor_disable_typography_schemes', 'yes' );
	update_option( 'elementor_cpt_support', array( 'page', 'post' ) );
	update_option( 'elementor_experiment-container', 'active' );
	update_option( 'elementor_load_fa4_shim', 'yes' );
	$log[] = 'Kit de Elementor: paleta (oro, carmesí, marfil, jade) y tipografías (Cinzel, Playfair, Manrope) aplicadas.';
}

/* 8. Rank Math: SEO local + títulos -------------------------------------- */
function mct_setup_rank_math( $map, &$log ) {
	if ( ! defined( 'RANK_MATH_VERSION' ) ) {
		$log[] = 'Rank Math no está activo: se omitió la configuración SEO local.';
		return;
	}
	$i = mct_info();

	$modules = get_option( 'rank_math_modules', array() );
	foreach ( array( 'local-seo', 'rich-snippet', 'sitemap', 'image-seo', 'link-counter', '404-monitor', 'redirections', 'analytics' ) as $m ) {
		if ( ! in_array( $m, $modules, true ) ) {
			$modules[] = $m;
		}
	}
	update_option( 'rank_math_modules', $modules );

	$t = get_option( 'rank-math-options-titles', array() );
	$t = is_array( $t ) ? $t : array();
	$t['knowledgegraph_type'] = 'company';
	$t['knowledgegraph_name'] = $i['name'];
	$t['website_name']        = $i['name'];
	$t['website_alternate_name'] = 'Tijuana Wax Museum';
	$t['local_business_type'] = 'Museum';
	$t['local_address']       = array(
		'streetAddress'   => $i['street'],
		'addressLocality' => $i['city'],
		'addressRegion'   => $i['region'],
		'postalCode'      => $i['zip'],
		'addressCountry'  => $i['country'],
	);
	$t['local_address_format'] = '{address} {locality}, {region} {postalcode}';
	$t['phone']                = $i['phone_e164'];
	$t['phone_numbers']        = array( array( 'type' => 'customer support', 'number' => $i['phone_e164'] ) );
	$t['email']                = $i['email'];
	$t['price_range']          = $i['price_range'];
	$t['opening_hours']        = array();
	// Horario de invierno (el más corto) para no anunciar horas en que el museo pudiera estar cerrado.
	foreach ( array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ) as $d ) {
		$t['opening_hours'][] = array( 'day' => $d, 'time' => '10:00-17:00' );
	}
	foreach ( array( 'Saturday', 'Sunday' ) as $d ) {
		$t['opening_hours'][] = array( 'day' => $d, 'time' => '10:00-18:00' );
	}
	$t['opening_hours_format'] = 'off';
	$t['geo']                  = $i['lat'] . ', ' . $i['lng'];
	if ( ! empty( $map['logo-oficial-museo-de-cera-claro.png'] ) ) {
		$t['knowledgegraph_logo']    = wp_get_attachment_url( $map['logo-oficial-museo-de-cera-claro.png'] );
		$t['knowledgegraph_logo_id'] = $map['logo-oficial-museo-de-cera-claro.png'];
	}
	if ( ! empty( $map['og-museo-de-cera-tijuana.jpg'] ) ) {
		$t['open_graph_image']    = wp_get_attachment_url( $map['og-museo-de-cera-tijuana.jpg'] );
		$t['open_graph_image_id'] = $map['og-museo-de-cera-tijuana.jpg'];
	}
	$t['title_separator']       = '|';
	$t['homepage_title']        = 'Museo de Cera de Tijuana | +80 Figuras de Cera desde 1993';
	$t['homepage_description']  = 'Visita el Museo de Cera de Tijuana en la Zona Centro: más de 80 figuras de héroes de México, estrellas del cine y la mazmorra del terror. ¡Planea tu visita!';
	$t['pt_post_title']         = '%title% %sep% Blog Museo de Cera Tijuana';
	$t['pt_page_title']         = '%title% %sep% %sitename%';
	$t['pt_post_default_rich_snippet'] = 'article';
	$t['pt_post_default_article_type'] = 'BlogPosting';
	$t['disable_author_archives'] = 'on';
	$t['disable_date_archives']   = 'on';
	$t['noindex_empty_taxonomies'] = 'on';
	update_option( 'rank-math-options-titles', $t );

	$g = get_option( 'rank-math-options-general', array() );
	$g = is_array( $g ) ? $g : array();
	$g['breadcrumbs']             = 'on';
	$g['strip_category_base']     = 'on';
	$g['attachment_redirect_urls'] = 'on';
	$g['add_img_alt']             = 'on';
	$g['img_alt_format']          = '%filename%';
	$g['add_img_title']           = 'on';
	update_option( 'rank-math-options-general', $g );

	$sm = get_option( 'rank-math-options-sitemap', array() );
	$sm = is_array( $sm ) ? $sm : array();
	$sm['include_images']         = 'on';
	$sm['pt_page_sitemap']        = 'on';
	$sm['pt_post_sitemap']        = 'on';
	$sm['pt_attachment_sitemap']  = 'off';
	$sm['tax_category_sitemap']   = 'on';
	$sm['tax_post_tag_sitemap']   = 'off';
	update_option( 'rank-math-options-sitemap', $sm );

	$log[] = 'Rank Math: SEO local (Museum), horario, teléfono, geo, sitemap con imágenes, breadcrumbs y plantillas de títulos configuradas.';
}
