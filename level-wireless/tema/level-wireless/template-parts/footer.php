<?php
/**
 * Footer del tema (se usa si no hay un Footer de Elementor Pro asignado).
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;
$i = lvw_info();
$services = array(
	'internet-dedicado' => 'Internet dedicado y simétrico',
	'fibra-optica'      => 'Internet por fibra óptica',
	'microondas'        => 'Enlaces por microondas',
	'satelital'         => 'Internet satelital',
	'telefonia-ip'      => 'Telefonía IP (SIP)',
	'soluciones'        => 'Redes, Wi-Fi y videovigilancia',
);
?>
<footer class="lvw-footer" role="contentinfo">
	<div class="lvw-container">
		<div class="lvw-footer__cta">
			<div>
				<p class="lvw-footer__eyebrow"><?php esc_html_e( '¿Listo para conectar tu empresa?', 'level-wireless' ); ?></p>
				<p class="lvw-footer__cta-title"><?php echo wp_kses( __( 'Prueba nuestro servicio <em>sin costo</em> e instálalo en 24 a 72 horas.', 'level-wireless' ), array( 'em' => array() ) ); ?></p>
			</div>
			<div class="lvw-footer__cta-actions">
				<a class="lvw-btn" href="<?php echo esc_url( lvw_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php esc_html_e( 'Solicita tu prueba gratis', 'level-wireless' ); ?></a>
				<a class="lvw-btn lvw-btn--ghost" href="tel:<?php echo esc_attr( $i['phone_e164'] ); ?>"><?php echo esc_html( $i['phone'] ); ?></a>
			</div>
		</div>
		<div class="lvw-footer__grid">
			<div>
				<?php echo lvw_logo_html(); // phpcs:ignore WordPress.Security.EscapeOutput ?>
				<p class="lvw-footer__about"><?php esc_html_e( 'Somos tu socio estratégico en conectividad empresarial. Más de 10 años conectando empresas en México con internet dedicado, fibra óptica, microondas, satelital y telefonía IP.', 'level-wireless' ); ?></p>
				<div class="lvw-social">
					<?php
					foreach ( array( 'facebook', 'instagram', 'linkedin' ) as $net ) {
						if ( ! empty( $i[ $net ] ) ) {
							printf( '<a href="%1$s" target="_blank" rel="noopener" aria-label="%2$s">%3$s</a>', esc_url( $i[ $net ] ), esc_attr( ucfirst( $net ) ), lvw_icon( $net ) ); // phpcs:ignore WordPress.Security.EscapeOutput
						}
					}
					?>
				</div>
			</div>
			<div>
				<h4><?php esc_html_e( 'Servicios', 'level-wireless' ); ?></h4>
				<ul>
					<?php foreach ( $services as $g => $label ) : ?>
						<li><a href="<?php echo esc_url( lvw_page_url( $g ) ); ?>"><?php echo esc_html( $label ); ?></a></li>
					<?php endforeach; ?>
				</ul>
			</div>
			<div>
				<h4><?php esc_html_e( 'Empresa', 'level-wireless' ); ?></h4>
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
				<h4><?php esc_html_e( 'Contacto', 'level-wireless' ); ?></h4>
				<ul class="lvw-footer__contact">
					<li><?php echo lvw_icon( 'pin' ); // phpcs:ignore ?><a href="<?php echo esc_url( $i['maps_url'] ); ?>" target="_blank" rel="noopener"><?php echo esc_html( $i['street'] . ', ' . $i['colony'] . ', ' . $i['zip'] . ' ' . $i['city'] . ', ' . $i['region_code'] ); ?></a></li>
					<li><?php echo lvw_icon( 'phone' ); // phpcs:ignore ?><a href="tel:<?php echo esc_attr( $i['phone_e164'] ); ?>"><?php echo esc_html( $i['phone'] ); ?></a></li>
					<li><?php echo lvw_icon( 'mail' ); // phpcs:ignore ?><a href="mailto:<?php echo esc_attr( antispambot( $i['email'] ) ); ?>"><?php echo esc_html( antispambot( $i['email'] ) ); ?></a></li>
					<li><?php echo lvw_icon( 'clock' ); // phpcs:ignore ?><span><?php echo esc_html( $i['hours'] ); ?></span></li>
				</ul>
			</div>
		</div>
		<div class="lvw-footer__bottom">
			<span>© <?php echo esc_html( gmdate( 'Y' ) ); ?> <?php echo esc_html( $i['name'] ); ?>. <?php esc_html_e( 'Todos los derechos reservados.', 'level-wireless' ); ?></span>
			<span><a href="<?php echo esc_url( lvw_page_url( 'privacidad' ) ); ?>"><?php esc_html_e( 'Aviso de privacidad', 'level-wireless' ); ?></a> · <?php esc_html_e( 'Desarrollo web por Grupo Gurú', 'level-wireless' ); ?></span>
		</div>
	</div>
</footer>
