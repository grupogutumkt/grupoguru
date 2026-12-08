<?php
/**
 * Catálogo GENTEC: tipo de contenido "Producto" y taxonomía "Línea / Categoría".
 *
 * - Producto (CPT `producto`): título, descripción (editor), imagen destacada,
 *   galería (`_gtc_gallery`, IDs separados por coma), modelo/serie (`_gtc_modelo`),
 *   presentaciones (`_gtc_opciones`) y ficha técnica PDF opcional (`_gtc_ficha`).
 * - Categoría (`linea_producto`, jerárquica): Línea Medicinal > Flujómetros, etc.
 *
 * Compatible con Elementor Pro (Theme Builder: Single y Archive), Polylang y Rank Math.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'init',
	function () {
		register_post_type(
			'producto',
			array(
				'labels'        => array(
					'name'               => 'Productos',
					'singular_name'      => 'Producto',
					'add_new'            => 'Agregar producto',
					'add_new_item'       => 'Agregar nuevo producto',
					'edit_item'          => 'Editar producto',
					'new_item'           => 'Nuevo producto',
					'view_item'          => 'Ver producto',
					'search_items'       => 'Buscar productos',
					'not_found'          => 'No se encontraron productos',
					'all_items'          => 'Todos los productos',
					'menu_name'          => 'Catálogo GENTEC',
				),
				'public'        => true,
				'has_archive'   => 'productos',
				'rewrite'       => array( 'slug' => 'producto', 'with_front' => false ),
				'menu_icon'     => 'dashicons-performance',
				'menu_position' => 5,
				'supports'      => array( 'title', 'editor', 'excerpt', 'thumbnail', 'custom-fields', 'revisions', 'elementor' ),
				'show_in_rest'  => true,
				'taxonomies'    => array( 'linea_producto' ),
			)
		);
		register_taxonomy(
			'linea_producto',
			array( 'producto' ),
			array(
				'labels'            => array(
					'name'          => 'Líneas y categorías',
					'singular_name' => 'Categoría de producto',
					'add_new_item'  => 'Agregar categoría',
					'edit_item'     => 'Editar categoría',
					'parent_item'   => 'Línea / categoría superior',
					'menu_name'     => 'Líneas y categorías',
				),
				'hierarchical'      => true,
				'public'            => true,
				'show_admin_column' => true,
				'show_in_rest'      => true,
				'rewrite'           => array( 'slug' => 'catalogo', 'with_front' => false, 'hierarchical' => true ),
			)
		);
		foreach ( array( '_gtc_modelo', '_gtc_opciones', '_gtc_gallery', '_gtc_ficha', '_gtc_marca' ) as $k ) {
			register_post_meta( 'producto', $k, array( 'type' => 'string', 'single' => true, 'show_in_rest' => true ) );
		}
	}
);

/* Polylang: producto y categorías traducibles. */
add_filter(
	'pll_get_post_types',
	function ( $types ) {
		$types['producto'] = 'producto';
		return $types;
	}
);
add_filter(
	'pll_get_taxonomies',
	function ( $tax ) {
		$tax['linea_producto'] = 'linea_producto';
		return $tax;
	}
);

/* 24 productos por página en archivos de categoría. */
add_action(
	'pre_get_posts',
	function ( $q ) {
		if ( ! is_admin() && $q->is_main_query() && ( $q->is_tax( 'linea_producto' ) || $q->is_post_type_archive( 'producto' ) ) ) {
			$q->set( 'posts_per_page', 24 );
			$q->set( 'orderby', array( 'menu_order' => 'ASC', 'title' => 'ASC' ) );
		}
	}
);

/* Metabox simple: modelo, presentaciones, galería y ficha técnica. */
add_action(
	'add_meta_boxes',
	function () {
		add_meta_box( 'gtc_producto', 'Datos del producto GENTEC', 'gtc_producto_metabox', 'producto', 'normal', 'high' );
	}
);

function gtc_producto_metabox( $post ) {
	wp_nonce_field( 'gtc_producto', 'gtc_producto_nonce' );
	$fields = array(
		'_gtc_marca'    => array( 'Marca', 'GENTEC®' ),
		'_gtc_modelo'   => array( 'Modelo / Serie (separados por coma)', '' ),
		'_gtc_opciones' => array( 'Presentaciones / configuraciones (una por línea)', '' ),
		'_gtc_gallery'  => array( 'Galería: IDs de imágenes separados por coma', '' ),
		'_gtc_ficha'    => array( 'URL de ficha técnica (PDF)', '' ),
	);
	echo '<table class="form-table">';
	foreach ( $fields as $k => $f ) {
		$v = get_post_meta( $post->ID, $k, true );
		echo '<tr><th><label for="' . esc_attr( $k ) . '">' . esc_html( $f[0] ) . '</label></th><td>';
		if ( '_gtc_opciones' === $k ) {
			echo '<textarea class="large-text" rows="4" id="' . esc_attr( $k ) . '" name="' . esc_attr( $k ) . '">' . esc_textarea( $v ) . '</textarea>';
		} else {
			echo '<input class="large-text" type="text" id="' . esc_attr( $k ) . '" name="' . esc_attr( $k ) . '" value="' . esc_attr( $v ) . '" placeholder="' . esc_attr( $f[1] ) . '">';
		}
		echo '</td></tr>';
	}
	echo '</table>';
}

add_action(
	'save_post_producto',
	function ( $post_id ) {
		if ( ! isset( $_POST['gtc_producto_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['gtc_producto_nonce'] ) ), 'gtc_producto' ) ) {
			return;
		}
		if ( ! current_user_can( 'edit_post', $post_id ) ) {
			return;
		}
		foreach ( array( '_gtc_marca', '_gtc_modelo', '_gtc_gallery', '_gtc_ficha' ) as $k ) {
			if ( isset( $_POST[ $k ] ) ) {
				update_post_meta( $post_id, $k, sanitize_text_field( wp_unslash( $_POST[ $k ] ) ) );
			}
		}
		if ( isset( $_POST['_gtc_opciones'] ) ) {
			update_post_meta( $post_id, '_gtc_opciones', sanitize_textarea_field( wp_unslash( $_POST['_gtc_opciones'] ) ) );
		}
	}
);

/**
 * Tarjeta de producto (usada en archivos, relacionados y shortcode [gtc_productos]).
 */
function gtc_product_card( $post ) {
	$post  = get_post( $post );
	$model = get_post_meta( $post->ID, '_gtc_modelo', true );
	$terms = get_the_terms( $post, 'linea_producto' );
	$cat   = ( $terms && ! is_wp_error( $terms ) ) ? $terms[0]->name : '';
	$img   = get_the_post_thumbnail( $post, 'gtc-product', array( 'loading' => 'lazy', 'class' => 'gtc-pcard__img' ) );
	if ( ! $img ) {
		$f   = get_post_meta( $post->ID, '_gtc_featured', true );
		$img = $f ? '<img class="gtc-pcard__img" loading="lazy" src="' . esc_url( GTC_URI . 'assets/productos/' . $f ) . '" alt="' . esc_attr( get_the_title( $post ) ) . '">' : '';
	}
	$out  = '<a class="gtc-pcard gtc-tilt" href="' . esc_url( get_permalink( $post ) ) . '">';
	$out .= '<span class="gtc-pcard__media">' . $img . '</span>';
	$out .= '<span class="gtc-pcard__body">';
	if ( $cat ) {
		$out .= '<span class="gtc-pcard__cat">' . esc_html( $cat ) . '</span>';
	}
	$out .= '<span class="gtc-pcard__title">' . esc_html( get_the_title( $post ) ) . '</span>';
	if ( $model ) {
		$out .= '<span class="gtc-pcard__model">' . esc_html( $model ) . '</span>';
	}
	$out .= '<span class="gtc-pcard__more">' . esc_html( gtc_t( 'Ver ficha y cotizar', 'View details & quote' ) ) . ' →</span>';
	$out .= '</span></a>';
	return $out;
}

/**
 * Tarjeta de categoría.
 */
function gtc_term_card( $term ) {
	$img_id = (int) get_term_meta( $term->term_id, '_gtc_thumb_id', true );
	$img    = $img_id ? wp_get_attachment_image( $img_id, 'gtc-product', false, array( 'loading' => 'lazy' ) ) : '';
	if ( ! $img ) {
		$f   = get_term_meta( $term->term_id, '_gtc_thumb', true );
		$img = $f ? '<img loading="lazy" src="' . esc_url( GTC_URI . 'assets/productos/' . $f ) . '" alt="' . esc_attr( $term->name ) . '">' : '';
	}
	$count = (int) $term->count;
	return '<a class="gtc-ccard gtc-tilt" href="' . esc_url( get_term_link( $term ) ) . '"><span class="gtc-ccard__media">' . $img . '</span><span class="gtc-ccard__body"><span class="gtc-ccard__title">' . esc_html( $term->name ) . '</span><span class="gtc-ccard__count">' . esc_html( sprintf( gtc_t( '%d productos', '%d products' ), $count ) ) . '</span></span></a>';
}

/* /productos/ (archivo del CPT) → página Catálogo del idioma actual. */
add_action(
	'template_redirect',
	function () {
		if ( is_post_type_archive( 'producto' ) ) {
			wp_safe_redirect( gtc_page_url( 'catalogo' ), 301 );
			exit;
		}
	}
);
