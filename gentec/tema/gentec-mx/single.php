<?php
/**
 * Entrada individual del blog con hero cinematográfico, tiempo de lectura,
 * CTA de cotización y artículos relacionados. Si existe una plantilla "Single"
 * de Elementor Pro, ésta tiene prioridad.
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
	$img   = get_the_post_thumbnail_url( null, 'full' );
	$words = str_word_count( wp_strip_all_tags( get_the_content() ) );
	$mins  = max( 1, (int) ceil( $words / 220 ) );
	$cats  = get_the_category();
	?>
	<main id="content" class="site-main gtc-single">
		<header class="gtc-single__hero">
			<?php if ( $img ) : ?>
				<div class="gtc-single__hero-bg" style="background-image:url('<?php echo esc_url( $img ); ?>')"></div>
			<?php endif; ?>
			<div class="gtc-container">
				<div class="gtc-single__meta gtc-reveal">
					<?php if ( $cats ) : ?>
						<span><?php echo esc_html( $cats[0]->name ); ?></span>
					<?php endif; ?>
					<span><?php echo esc_html( get_the_date() ); ?></span>
					<span><?php echo esc_html( sprintf( gtc_t( '%d min de lectura', '%d min read' ), $mins ) ); ?></span>
				</div>
				<h1 class="gtc-reveal" style="max-width:20ch;margin-top:18px"><?php the_title(); ?></h1>
			</div>
		</header>

		<article <?php post_class( 'gtc-single__body' ); ?>>
			<?php the_content(); ?>

			<aside class="gtc-single__cta gtc-glass gtc-reveal">
				<p class="gtc-kicker"><?php echo esc_html( gtc_t( 'Asesoría técnica GENTEC', 'GENTEC technical advice' ) ); ?></p>
				<h2 style="margin-top:0"><?php echo esc_html( gtc_t( '¿Tienes un proyecto de gases?', 'Planning a gas project?' ) ); ?></h2>
				<p><?php echo esc_html( gtc_t( 'Cotiza equipos GENTEC® directo de fábrica con envío a todo México.', 'Quote GENTEC® equipment factory-direct with shipping across Mexico.' ) ); ?></p>
				<a class="gtc-btn" href="<?php echo esc_url( gtc_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php echo esc_html( gtc_t( 'Solicitar cotización', 'Request a quote' ) ); ?></a>
				<a class="gtc-btn gtc-btn--line" href="<?php echo esc_url( gtc_page_url( 'catalogo' ) ); ?>"><?php echo esc_html( gtc_t( 'Ver catálogo', 'View catalog' ) ); ?></a>
			</aside>
		</article>

		<?php
		$related = get_posts(
			array(
				'posts_per_page' => 3,
				'post__not_in'   => array( get_the_ID() ),
				'category__in'   => wp_list_pluck( $cats, 'term_id' ),
				'post_type'      => 'post',
			)
		);
		if ( $related ) :
			?>
			<section class="gtc-related-posts gtc-stagger" aria-label="<?php echo esc_attr( gtc_t( 'Artículos relacionados', 'Related articles' ) ); ?>">
				<?php foreach ( $related as $r ) : ?>
					<a href="<?php echo esc_url( get_permalink( $r ) ); ?>">
						<?php echo get_the_post_thumbnail( $r, 'medium_large', array( 'loading' => 'lazy' ) ); ?>
						<h3><?php echo esc_html( get_the_title( $r ) ); ?></h3>
					</a>
				<?php endforeach; ?>
			</section>
		<?php endif; ?>
	</main>
	<?php
endwhile;

get_footer();
