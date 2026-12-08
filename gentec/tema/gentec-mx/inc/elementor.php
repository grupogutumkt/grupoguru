<?php
/**
 * Integración con Elementor: categoría propia y widget "Slider Panorámico 3D".
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'elementor/elements/categories_registered',
	function ( $manager ) {
		$manager->add_category(
			'gtc',
			array(
				'title' => __( 'GENTEC', 'gentec-mx' ),
				'icon'  => 'eicon-gallery-grid',
			)
		);
	}
);

add_action(
	'elementor/widgets/register',
	function ( $widgets_manager ) {
		require_once GTC_DIR . 'inc/widgets/class-gtc-slider-3d.php';
		$widgets_manager->register( new \GTC_Slider_3D_Widget() );
	}
);

/* Carga los estilos del tema dentro del editor de Elementor. */
add_action(
	'elementor/preview/enqueue_styles',
	function () {
		wp_enqueue_style( 'gtc-main' );
	}
);
