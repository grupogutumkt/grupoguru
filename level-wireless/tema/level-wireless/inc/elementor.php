<?php
/**
 * Integración con Elementor: categoría propia y widget "Slider Panorámico 3D".
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'elementor/elements/categories_registered',
	function ( $manager ) {
		$manager->add_category(
			'lvw',
			array(
				'title' => __( 'Level Wireless', 'level-wireless' ),
				'icon'  => 'eicon-wifi',
			)
		);
	}
);

add_action(
	'elementor/widgets/register',
	function ( $widgets_manager ) {
		require_once LVW_DIR . 'inc/widgets/class-lvw-slider-3d.php';
		$widgets_manager->register( new \LVW_Slider_3D_Widget() );
	}
);

/* Carga los estilos del tema dentro del editor de Elementor. */
add_action(
	'elementor/preview/enqueue_styles',
	function () {
		wp_enqueue_style( 'lvw-main' );
	}
);
