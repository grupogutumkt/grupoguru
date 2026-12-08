<?php
/**
 * Header del tema (se usa si no hay un Header de Elementor Pro asignado).
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;
$i = gtc_info();
?>
<div class="gtc-topbar">
	<div class="gtc-topbar__inner">
		<span><?php echo gtc_icon( 'truck' ); // phpcs:ignore ?> <?php echo esc_html( gtc_t( 'Envíos a toda la República Mexicana · Directo de fábrica', 'Nationwide shipping across Mexico · Factory direct' ) ); ?></span>
		<span class="gtc-topbar__links">
			<a href="tel:<?php echo esc_attr( $i['phone_e164'] ); ?>"><?php echo gtc_icon( 'phone' ); // phpcs:ignore ?> <?php echo esc_html( $i['phone'] ); ?></a>
			<a href="mailto:<?php echo esc_attr( antispambot( $i['email'] ) ); ?>"><?php echo gtc_icon( 'mail' ); // phpcs:ignore ?> <?php echo esc_html( antispambot( $i['email'] ) ); ?></a>
		</span>
	</div>
</div>
<header class="gtc-header" role="banner">
	<div class="gtc-header__inner">
		<?php echo gtc_logo_html(); // phpcs:ignore WordPress.Security.EscapeOutput ?>
		<?php
		wp_nav_menu(
			array(
				'theme_location'  => 'menu-1',
				'container'       => 'nav',
				'container_class' => 'gtc-nav',
				'container_id'    => 'gtc-nav',
				'fallback_cb'     => false,
				'depth'           => 2,
			)
		);
		?>
		<div class="gtc-header__actions">
			<?php echo gtc_lang_switcher_html(); // phpcs:ignore WordPress.Security.EscapeOutput ?>
			<a class="gtc-btn gtc-btn--sm" href="<?php echo esc_url( gtc_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php echo esc_html( gtc_t( 'Cotizar', 'Get a quote' ) ); ?></a>
			<button class="gtc-burger" type="button" aria-controls="gtc-nav" aria-expanded="false" aria-label="<?php echo esc_attr( gtc_t( 'Abrir menú', 'Open menu' ) ); ?>"><span></span></button>
		</div>
	</div>
</header>
