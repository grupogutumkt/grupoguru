<?php
/**
 * Ficha de producto GENTEC: galería con zoom, modelos, presentaciones,
 * descripción técnica, CTA de cotización (WhatsApp / correo) y relacionados.
 * Si existe una plantilla "Producto individual" en Elementor Pro → Theme Builder, ésta tiene prioridad.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

get_header();

if ( function_exists( 'elementor_theme_do_location' ) && elementor_theme_do_location( 'single' ) ) {
	get_footer();
	return;
}

while ( have_posts() ) :
	the_post();
	$pid     = get_the_ID();
	$model   = get_post_meta( $pid, '_gtc_modelo', true );
	$brand   = get_post_meta( $pid, '_gtc_marca', true );
	$opts    = array_filter( array_map( 'trim', explode( "\n", (string) get_post_meta( $pid, '_gtc_opciones', true ) ) ) );
	$ficha   = get_post_meta( $pid, '_gtc_ficha', true );
	$terms   = get_the_terms( $pid, 'linea_producto' );
	$term    = ( $terms && ! is_wp_error( $terms ) ) ? $terms[0] : null;
	$gallery = array();
	if ( has_post_thumbnail() ) {
		$gallery[] = array( get_the_post_thumbnail_url( $pid, 'full' ), get_the_post_thumbnail_url( $pid, 'medium' ) );
	}
	foreach ( array_filter( array_map( 'absint', explode( ',', (string) get_post_meta( $pid, '_gtc_gallery', true ) ) ) ) as $aid ) {
		if ( (int) get_post_thumbnail_id() === $aid ) {
			continue;
		}
		$gallery[] = array( wp_get_attachment_image_url( $aid, 'full' ), wp_get_attachment_image_url( $aid, 'medium' ) );
	}
	if ( ! $gallery ) {
		foreach ( array_filter( explode( ',', (string) get_post_meta( $pid, '_gtc_images', true ) ) ) as $f ) {
			$u         = GTC_URI . 'assets/productos/' . trim( $f );
			$gallery[] = array( $u, $u );
		}
	}
	$wa = 'https://wa.me/' . gtc_info( 'whatsapp' ) . '?text=' . rawurlencode( gtc_t( '¡Hola GENTEC! Quiero cotizar: ', 'Hello GENTEC! I would like a quote for: ' ) . get_the_title() . ( $model ? ' (' . $model . ')' : '' ) );
	?>
	<main id="content" class="site-main gtc-product">
		<div class="gtc-product__top">
			<div class="gtc-container">
				<nav class="gtc-crumbs" aria-label="<?php echo esc_attr( gtc_t( 'Ruta de navegación', 'Breadcrumb' ) ); ?>">
					<?php
					if ( function_exists( 'rank_math_the_breadcrumbs' ) ) {
						rank_math_the_breadcrumbs();
					} else {
						echo '<a href="' . esc_url( gtc_page_url( 'home' ) ) . '">' . esc_html( gtc_t( 'Inicio', 'Home' ) ) . '</a> / <a href="' . esc_url( gtc_page_url( 'catalogo' ) ) . '">' . esc_html( gtc_t( 'Catálogo', 'Catalog' ) ) . '</a>';
						if ( $term ) {
							echo ' / <a href="' . esc_url( get_term_link( $term ) ) . '">' . esc_html( $term->name ) . '</a>';
						}
					}
					?>
				</nav>
				<div class="gtc-product__grid">
					<div class="gtc-product__gallery gtc-reveal-left">
						<div class="gtc-product__stage gtc-zoom-stage">
							<?php if ( $gallery ) : ?>
								<img src="<?php echo esc_url( $gallery[0][0] ); ?>" alt="<?php echo esc_attr( get_the_title() . ' — ' . gtc_t( 'equipo GENTEC para manejo de gases', 'GENTEC gas handling equipment' ) ); ?>" fetchpriority="high" class="gtc-product__main">
							<?php endif; ?>
							<span class="gtc-product__badge">GENTEC®</span>
						</div>
						<?php if ( count( $gallery ) > 1 ) : ?>
							<div class="gtc-product__thumbs">
								<?php foreach ( $gallery as $i => $g ) : ?>
									<button type="button" class="gtc-product__thumb<?php echo 0 === $i ? ' is-active' : ''; ?>" data-full="<?php echo esc_url( $g[0] ); ?>" aria-label="<?php echo esc_attr( sprintf( gtc_t( 'Ver imagen %d', 'View image %d' ), $i + 1 ) ); ?>"><img src="<?php echo esc_url( $g[1] ); ?>" alt="" loading="lazy"></button>
								<?php endforeach; ?>
							</div>
						<?php endif; ?>
					</div>
					<div class="gtc-product__info gtc-reveal-right">
						<?php if ( $term ) : ?>
							<a class="gtc-kicker" href="<?php echo esc_url( get_term_link( $term ) ); ?>"><?php echo esc_html( $term->name ); ?></a>
						<?php endif; ?>
						<h1 class="gtc-product__title"><?php the_title(); ?></h1>
						<ul class="gtc-product__facts">
							<li><span><?php echo esc_html( gtc_t( 'Marca', 'Brand' ) ); ?></span><b><?php echo esc_html( $brand ? $brand : 'GENTEC®' ); ?></b></li>
							<?php if ( $model ) : ?>
								<li><span><?php echo esc_html( gtc_t( 'Modelo / Serie', 'Model / Series' ) ); ?></span><b class="gtc-mono"><?php echo esc_html( $model ); ?></b></li>
							<?php endif; ?>
							<li><span><?php echo esc_html( gtc_t( 'Origen', 'Origin' ) ); ?></span><b><?php echo esc_html( gtc_t( 'Directo de fábrica · Genstar Technologies', 'Factory direct · Genstar Technologies' ) ); ?></b></li>
							<li><span><?php echo esc_html( gtc_t( 'Envío', 'Shipping' ) ); ?></span><b><?php echo esc_html( gtc_t( 'A toda la República Mexicana', 'Nationwide across Mexico' ) ); ?></b></li>
						</ul>
						<?php if ( has_excerpt() ) : ?>
							<p class="gtc-product__lead"><?php echo esc_html( get_the_excerpt() ); ?></p>
						<?php endif; ?>
						<?php if ( $opts ) : ?>
							<div class="gtc-product__opts">
								<?php $opts_label = (string) get_post_meta( $pid, '_gtc_opciones_label', true ); ?>
								<p class="gtc-product__opts-label"><?php echo esc_html( $opts_label ? $opts_label : gtc_t( 'Presentaciones disponibles', 'Available configurations' ) ); ?></p>
								<div class="gtc-chips">
									<?php foreach ( $opts as $o ) : ?>
										<span class="gtc-chip"><?php echo esc_html( $o ); ?></span>
									<?php endforeach; ?>
								</div>
							</div>
						<?php endif; ?>
						<div class="gtc-product__ctas">
							<a class="gtc-btn" href="<?php echo esc_url( $wa ); ?>" target="_blank" rel="noopener"><?php echo gtc_icon( 'whatsapp' ); // phpcs:ignore ?> <?php echo esc_html( gtc_t( 'Cotizar por WhatsApp', 'Quote on WhatsApp' ) ); ?></a>
							<a class="gtc-btn gtc-btn--ghost" href="<?php echo esc_url( gtc_page_url( 'contacto' ) . '?producto=' . rawurlencode( get_the_title() ) . '#cotizar' ); ?>"><?php echo esc_html( gtc_t( 'Solicitar cotización', 'Request a quote' ) ); ?></a>
							<?php if ( $ficha ) : ?>
								<a class="gtc-btn gtc-btn--line" href="<?php echo esc_url( $ficha ); ?>" target="_blank" rel="noopener"><?php echo gtc_icon( 'download' ); // phpcs:ignore ?> <?php echo esc_html( gtc_t( 'Ficha técnica', 'Datasheet' ) ); ?></a>
							<?php endif; ?>
						</div>
						<ul class="gtc-product__trust">
							<li><?php echo gtc_icon( 'shield' ); // phpcs:ignore ?> <?php echo esc_html( gtc_t( 'Fabricado en plantas ISO 9001 · ISO 13485', 'Made in ISO 9001 · ISO 13485 plants' ) ); ?></li>
							<li><?php echo gtc_icon( 'truck' ); // phpcs:ignore ?> <?php echo esc_html( gtc_t( 'Precios directos de fábrica', 'Factory-direct pricing' ) ); ?></li>
						</ul>
					</div>
				</div>
			</div>
		</div>

		<section class="gtc-container gtc-product__body">
			<div class="gtc-product__content gtc-reveal">
				<h2><?php echo esc_html( gtc_t( 'Descripción y especificaciones', 'Description & specifications' ) ); ?></h2>
				<?php the_content(); ?>
			</div>
			<aside class="gtc-product__aside gtc-glass gtc-reveal">
				<p class="gtc-kicker"><?php echo esc_html( gtc_t( 'Asesoría técnica', 'Technical advice' ) ); ?></p>
				<h3><?php echo esc_html( gtc_t( '¿Necesitas una configuración especial?', 'Need a custom configuration?' ) ); ?></h3>
				<p><?php echo esc_html( gtc_t( 'Proyectos a la medida y pedidos de mayoreo. Te ayudamos a elegir conexión, rango de presión y materiales.', 'Custom projects and wholesale orders. We help you choose connection, pressure range and materials.' ) ); ?></p>
				<p><a href="tel:<?php echo esc_attr( gtc_info( 'phone_e164' ) ); ?>"><?php echo gtc_icon( 'phone' ); // phpcs:ignore ?> <?php echo esc_html( gtc_info( 'phone' ) ); ?></a><br><a href="mailto:<?php echo esc_attr( antispambot( gtc_info( 'email' ) ) ); ?>"><?php echo gtc_icon( 'mail' ); // phpcs:ignore ?> <?php echo esc_html( antispambot( gtc_info( 'email' ) ) ); ?></a></p>
			</aside>
		</section>

		<?php
		if ( $term ) :
			$related = get_posts(
				array(
					'post_type'      => 'producto',
					'posts_per_page' => 4,
					'post__not_in'   => array( $pid ),
					'tax_query'      => array( array( 'taxonomy' => 'linea_producto', 'terms' => $term->term_id ) ), // phpcs:ignore
				)
			);
			if ( $related ) :
				?>
				<section class="gtc-container gtc-related">
					<p class="gtc-kicker"><?php echo esc_html( gtc_t( 'También te puede interesar', 'You may also need' ) ); ?></p>
					<h2><?php echo esc_html( $term->name ); ?></h2>
					<div class="gtc-pgrid gtc-stagger">
						<?php
						foreach ( $related as $r ) {
							echo gtc_product_card( $r ); // phpcs:ignore
						}
						?>
					</div>
				</section>
				<?php
			endif;
		endif;
		?>
	</main>
	<?php
endwhile;

get_footer();
