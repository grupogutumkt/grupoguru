<?php
/**
 * Header del tema (se usa si no hay un Header de Elementor Pro asignado).
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;
?>
<header class="mct-header" role="banner">
	<div class="mct-header__inner">
		<?php echo mct_logo_html(); // phpcs:ignore WordPress.Security.EscapeOutput ?>
		<?php
		wp_nav_menu(
			array(
				'theme_location'  => 'menu-1',
				'container'       => 'nav',
				'container_class' => 'mct-nav',
				'container_id'    => 'mct-nav',
				'fallback_cb'     => false,
				'depth'           => 2,
			)
		);
		?>
		<div class="mct-header__actions">
			<?php echo mct_lang_switcher_html(); // phpcs:ignore WordPress.Security.EscapeOutput ?>
			<a class="mct-btn" href="<?php echo esc_url( mct_page_url( 'visita' ) . '#tarifas' ); ?>"><?php echo esc_html( mct_t( 'Boletos', 'Tickets' ) ); ?></a>
			<button class="mct-burger" type="button" aria-controls="mct-nav" aria-expanded="false" aria-label="<?php echo esc_attr( mct_t( 'Abrir menú', 'Open menu' ) ); ?>"><span></span></button>
		</div>
	</div>
</header>
