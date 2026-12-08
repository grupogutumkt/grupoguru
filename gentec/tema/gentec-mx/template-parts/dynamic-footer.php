<?php
/**
 * Footer del tema (se usa si no hay un Footer de Elementor Pro asignado).
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;
$i = gtc_info();
?>
<footer class="gtc-footer" role="contentinfo">
	<canvas class="gtc-molecules" aria-hidden="true"></canvas>
	<div class="gtc-container">
		<div class="gtc-footer__cta">
			<div>
				<p class="gtc-kicker"><?php echo esc_html( gtc_t( 'Distribuidor autorizado GENTEC® · Genstar Technologies', 'Authorized GENTEC® dealer · Genstar Technologies' ) ); ?></p>
				<h2><?php echo esc_html( gtc_t( '¿Listo para tu próximo proyecto de gases?', 'Ready for your next gas project?' ) ); ?></h2>
			</div>
			<div class="gtc-footer__cta-btns">
				<a class="gtc-btn" href="<?php echo esc_url( gtc_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php echo esc_html( gtc_t( 'Solicitar cotización', 'Request a quote' ) ); ?></a>
				<a class="gtc-btn gtc-btn--ghost" href="https://wa.me/<?php echo esc_attr( $i['whatsapp'] ); ?>" target="_blank" rel="noopener">WhatsApp</a>
			</div>
		</div>
		<div class="gtc-footer__grid">
			<div>
				<a class="gtc-logo gtc-logo--light" href="<?php echo esc_url( gtc_page_url( 'home' ) ); ?>"><img src="<?php echo esc_url( gtc_media_url( 'logo-gentec-blanco.png' ) ); ?>" alt="GENTEC" width="200" height="38" loading="lazy"></a>
				<p class="gtc-footer__about"><?php echo esc_html( gtc_t( 'Equipos, sistemas y accesorios para el manejo seguro de gases medicinales, industriales, especiales y criogénicos. Desde Tijuana, Baja California, para todo México.', 'Equipment, systems and accessories for the safe handling of medical, industrial, specialty and cryogenic gases. From Tijuana, Baja California, to all of Mexico.' ) ); ?></p>
				<p class="gtc-footer__certs"><span>ISO 9001</span><span>ISO 13485</span><span>NOM</span><span>CGA</span></p>
				<div class="gtc-social">
					<?php
					foreach ( array( 'facebook', 'instagram', 'linkedin', 'youtube' ) as $net ) {
						if ( ! empty( $i[ $net ] ) ) {
							printf( '<a href="%1$s" target="_blank" rel="noopener" aria-label="%2$s">%3$s</a>', esc_url( $i[ $net ] ), esc_attr( ucfirst( $net ) ), gtc_icon( $net ) ); // phpcs:ignore WordPress.Security.EscapeOutput
						}
					}
					printf( '<a href="https://wa.me/%1$s" target="_blank" rel="noopener" aria-label="WhatsApp">%2$s</a>', esc_attr( $i['whatsapp'] ), gtc_icon( 'whatsapp' ) ); // phpcs:ignore WordPress.Security.EscapeOutput
					?>
				</div>
			</div>
			<div>
				<h4><?php echo esc_html( gtc_t( 'Catálogo', 'Catalog' ) ); ?></h4>
				<ul>
					<?php foreach ( array( 'medicinal', 'industrial', 'especiales', 'criogenia' ) as $g ) : ?>
						<li><a href="<?php echo esc_url( gtc_line_url( $g ) ); ?>"><?php echo esc_html( gtc_line_label( $g ) ); ?></a></li>
					<?php endforeach; ?>
				</ul>
			</div>
			<div>
				<h4><?php echo esc_html( gtc_t( 'Empresa', 'Company' ) ); ?></h4>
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
				<h4><?php echo esc_html( gtc_t( 'Contacto', 'Contact' ) ); ?></h4>
				<ul class="gtc-footer__contact">
					<li><?php echo gtc_icon( 'pin' ); // phpcs:ignore ?><a href="<?php echo esc_url( $i['maps_url'] ); ?>" target="_blank" rel="noopener"><?php echo esc_html( $i['street'] . ', ' . $i['colony'] . ', ' . $i['city'] . ', ' . $i['region_code'] . ' ' . $i['zip'] ); ?></a></li>
					<li><?php echo gtc_icon( 'phone' ); // phpcs:ignore ?><a href="tel:<?php echo esc_attr( $i['phone_e164'] ); ?>"><?php echo esc_html( $i['phone'] ); ?></a> · <a href="tel:<?php echo esc_attr( $i['phone2_e164'] ); ?>"><?php echo esc_html( $i['phone2'] ); ?></a></li>
					<li><?php echo gtc_icon( 'mail' ); // phpcs:ignore ?><a href="mailto:<?php echo esc_attr( antispambot( $i['email'] ) ); ?>"><?php echo esc_html( antispambot( $i['email'] ) ); ?></a></li>
					<li><?php echo gtc_icon( 'clock' ); // phpcs:ignore ?><span><?php echo esc_html( gtc_t( $i['hours_es'], $i['hours_en'] ) ); ?></span></li>
				</ul>
			</div>
		</div>
		<div class="gtc-footer__giant" aria-hidden="true">GENTEC</div>
		<div class="gtc-footer__bottom">
			<span>© <?php echo esc_html( gmdate( 'Y' ) ); ?> GENTEC México · <?php echo esc_html( $i['legal'] ); ?>. <?php echo esc_html( gtc_t( 'Todos los derechos reservados. GENTEC® es marca registrada de Genstar Technologies.', 'All rights reserved. GENTEC® is a registered trademark of Genstar Technologies.' ) ); ?></span>
			<span><a href="<?php echo esc_url( gtc_page_url( 'privacidad' ) ); ?>"><?php echo esc_html( gtc_t( 'Aviso de privacidad', 'Privacy policy' ) ); ?></a></span>
		</div>
	</div>
</footer>
