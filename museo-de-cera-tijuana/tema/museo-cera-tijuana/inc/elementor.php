<?php
/**
 * Integración con Elementor: categoría propia y widget "Slider Panorámico 3D".
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'elementor/elements/categories_registered',
	function ( $manager ) {
		$manager->add_category(
			'mct',
			array(
				'title' => __( 'Museo de Cera', 'museo-cera-tijuana' ),
				'icon'  => 'eicon-star',
			)
		);
	}
);

add_action(
	'elementor/widgets/register',
	function ( $widgets_manager ) {
		require_once MCT_DIR . 'inc/widgets/class-mct-slider-3d.php';
		$widgets_manager->register( new \MCT_Slider_3D_Widget() );
	}
);

/* Carga los estilos del tema dentro del editor de Elementor. */
add_action(
	'elementor/preview/enqueue_styles',
	function () {
		wp_enqueue_style( 'mct-main' );
	}
);
