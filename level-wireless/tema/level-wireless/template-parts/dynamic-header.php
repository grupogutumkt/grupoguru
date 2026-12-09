<?php
/**
 * Header del tema (se usa si no hay un Header de Elementor Pro asignado).
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;
$i = lvw_info();
?>
<div class="lvw-topbar">
	<div class="lvw-topbar__inner">
		<span><?php echo lvw_icon( 'pin' ); // phpcs:ignore ?> <?php echo esc_html( $i['city'] . ', ' . $i['region_code'] . ' · Cobertura en toda la República Mexicana' ); ?></span>
		<span class="lvw-topbar__right">
			<a href="mailto:<?php echo esc_attr( antispambot( $i['email'] ) ); ?>"><?php echo lvw_icon( 'mail' ); // phpcs:ignore ?> <?php echo esc_html( antispambot( $i['email'] ) ); ?></a>
			<span><?php echo lvw_icon( 'clock' ); // phpcs:ignore ?> <?php esc_html_e( 'Soporte técnico 24/7', 'level-wireless' ); ?></span>
		</span>
	</div>
</div>
<header class="lvw-header" role="banner">
	<div class="lvw-header__inner">
		<?php echo lvw_logo_html( 'color' ); // phpcs:ignore WordPress.Security.EscapeOutput ?>
		<?php
		wp_nav_menu(
			array(
				'theme_location'  => 'menu-1',
				'container'       => 'nav',
				'container_class' => 'lvw-nav',
				'container_id'    => 'lvw-nav',
				'fallback_cb'     => false,
				'depth'           => 2,
			)
		);
		?>
		<div class="lvw-header__actions">
			<a class="lvw-header__phone" href="tel:<?php echo esc_attr( $i['phone_e164'] ); ?>"><?php echo lvw_icon( 'phone' ); // phpcs:ignore ?><span><?php echo esc_html( $i['phone'] ); ?></span></a>
			<a class="lvw-btn lvw-btn--sm" href="<?php echo esc_url( lvw_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php esc_html_e( 'Cotiza ahora', 'level-wireless' ); ?></a>
			<button class="lvw-burger" type="button" aria-controls="lvw-nav" aria-expanded="false" aria-label="<?php esc_attr_e( 'Abrir menú', 'level-wireless' ); ?>"><span></span></button>
		</div>
	</div>
</header>
