<?php
/**
 * Footer del tema (se usa si no hay un Footer de Elementor Pro asignado).
 *
 * @package museo-cera-tijuana
 */

defined( 'ABSPATH' ) || exit;
$i = mct_info();
?>
<footer class="mct-footer" role="contentinfo">
	<div class="mct-container">
		<div class="mct-footer__grid">
			<div>
				<?php echo mct_logo_html(); // phpcs:ignore WordPress.Security.EscapeOutput ?>
				<p style="margin-top:20px;max-width:36ch">
					<?php echo esc_html( mct_t( 'Desde 1993, el segundo museo de cera más importante de Latinoamérica. Más de 80 figuras de cera en el corazón del Centro de Tijuana.', 'Since 1993, the second most important wax museum in Latin America. More than 80 wax figures in the heart of Downtown Tijuana.' ) ); ?>
				</p>
				<div class="mct-social">
					<?php
					foreach ( array( 'facebook', 'instagram', 'tiktok', 'tripadvisor' ) as $net ) {
						if ( ! empty( $i[ $net ] ) ) {
							printf( '<a href="%1$s" target="_blank" rel="noopener" aria-label="%2$s">%3$s</a>', esc_url( $i[ $net ] ), esc_attr( ucfirst( $net ) ), mct_icon( $net ) ); // phpcs:ignore WordPress.Security.EscapeOutput
						}
					}
					?>
				</div>
			</div>
			<div>
				<h4><?php echo esc_html( mct_t( 'Explora', 'Explore' ) ); ?></h4>
				<?php
				wp_nav_menu(
					array(
						'theme_location' => 'menu-2',
						'container'      => false,
						'fallback_cb'    => false,
						'depth'          => 1,
					)
				);
				?>
			</div>
			<div>
				<h4><?php echo esc_html( mct_t( 'Horario', 'Opening hours' ) ); ?></h4>
				<p><?php echo esc_html( mct_t( $i['hours_es'], $i['hours_en'] ) ); ?></p>
				<p><a href="<?php echo esc_url( mct_page_url( 'visita' ) . '#tarifas' ); ?>"><?php echo esc_html( mct_t( 'Ver tarifas →', 'See ticket prices →' ) ); ?></a></p>
			</div>
			<div>
				<h4><?php echo esc_html( mct_t( 'Visítanos', 'Visit us' ) ); ?></h4>
				<ul>
					<li><a href="<?php echo esc_url( $i['maps_url'] ); ?>" target="_blank" rel="noopener"><?php echo esc_html( $i['street'] . ', ' . $i['colony'] . ', ' . $i['city'] . ', ' . $i['region_code'] . ' ' . $i['zip'] ); ?></a></li>
					<li><a href="tel:<?php echo esc_attr( $i['phone_e164'] ); ?>"><?php echo esc_html( $i['phone'] ); ?></a></li>
					<li><a href="mailto:<?php echo esc_attr( antispambot( $i['email'] ) ); ?>"><?php echo esc_html( antispambot( $i['email'] ) ); ?></a></li>
				</ul>
			</div>
		</div>
		<div class="mct-footer__giant" aria-hidden="true">Museo de Cera</div>
		<div class="mct-footer__bottom">
			<span>© <?php echo esc_html( gmdate( 'Y' ) ); ?> <?php echo esc_html( $i['name'] ); ?>. <?php echo esc_html( mct_t( 'Todos los derechos reservados.', 'All rights reserved.' ) ); ?></span>
			<span><a href="<?php echo esc_url( mct_page_url( 'privacidad' ) ); ?>"><?php echo esc_html( mct_t( 'Aviso de privacidad', 'Privacy policy' ) ); ?></a></span>
		</div>
	</div>
</footer>
