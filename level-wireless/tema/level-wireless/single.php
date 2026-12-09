<?php
/**
 * Entrada individual del blog: hero con imagen, tiempo de lectura, CTA de cotización
 * y artículos relacionados. Si existe una plantilla "Single" de Elementor Pro, ésta tiene prioridad.
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

get_header();

if ( function_exists( 'elementor_theme_do_location' ) && elementor_theme_do_location( 'single' ) ) {
	get_footer();
	return;
}

while ( have_posts() ) :
	the_post();
	$img   = get_the_post_thumbnail_url( null, 'full' );
	$words = str_word_count( wp_strip_all_tags( get_the_content() ) );
	$mins  = max( 1, (int) ceil( $words / 220 ) );
	$cats  = get_the_category();
	?>
	<main id="content" class="site-main lvw-single">
		<header class="lvw-single__hero">
			<?php if ( $img ) : ?>
				<div class="lvw-single__hero-bg" style="background-image:url('<?php echo esc_url( $img ); ?>')"></div>
			<?php endif; ?>
			<div class="lvw-container">
				<?php
				if ( function_exists( 'rank_math_the_breadcrumbs' ) ) {
					rank_math_the_breadcrumbs();
				}
				?>
				<div class="lvw-single__meta lvw-reveal">
					<?php if ( $cats ) : ?>
						<span><?php echo esc_html( $cats[0]->name ); ?></span>
					<?php endif; ?>
					<span><?php echo esc_html( get_the_date() ); ?></span>
					<span><?php echo esc_html( sprintf( '%d min de lectura', $mins ) ); ?></span>
				</div>
				<h1 class="lvw-reveal"><?php the_title(); ?></h1>
			</div>
		</header>

		<article <?php post_class( 'lvw-single__body' ); ?>>
			<?php the_content(); ?>

			<aside class="lvw-single__cta lvw-glass lvw-reveal">
				<p class="lvw-kicker"><?php esc_html_e( 'Conectividad empresarial', 'level-wireless' ); ?></p>
				<h2><?php echo wp_kses( __( '¿Tu empresa necesita un internet <em>que no se detenga</em>?', 'level-wireless' ), array( 'em' => array() ) ); ?></h2>
				<p><?php esc_html_e( 'Internet dedicado y simétrico, SLA de 99.85%, instalación en 24 a 72 horas y soporte técnico 24/7. Prueba el servicio sin costo.', 'level-wireless' ); ?></p>
				<a class="lvw-btn" href="<?php echo esc_url( lvw_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php esc_html_e( '¡Cotiza ahora!', 'level-wireless' ); ?></a>
			</aside>
		</article>

		<?php
		$related = get_posts(
			array(
				'posts_per_page' => 3,
				'post__not_in'   => array( get_the_ID() ),
				'category__in'   => wp_list_pluck( $cats, 'term_id' ),
			)
		);
		if ( $related ) :
			?>
			<section class="lvw-related" aria-label="<?php esc_attr_e( 'Artículos relacionados', 'level-wireless' ); ?>">
				<h2><?php echo wp_kses( __( 'Sigue <em>leyendo</em>', 'level-wireless' ), array( 'em' => array() ) ); ?></h2>
				<div class="lvw-related__grid lvw-stagger">
					<?php foreach ( $related as $r ) : ?>
						<a class="lvw-related__card" href="<?php echo esc_url( get_permalink( $r ) ); ?>">
							<?php echo get_the_post_thumbnail( $r, 'medium_large', array( 'loading' => 'lazy' ) ); ?>
							<h3><?php echo esc_html( get_the_title( $r ) ); ?></h3>
						</a>
					<?php endforeach; ?>
				</div>
			</section>
		<?php endif; ?>
	</main>
	<?php
endwhile;

get_footer();
