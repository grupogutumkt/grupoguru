<?php
/**
 * Entrada individual del blog con hero cinematográfico, tiempo de lectura,
 * CTA de visita y artículos relacionados. Si existe una plantilla "Single"
 * de Elementor Pro, ésta tiene prioridad.
 *
 * @package museo-cera-tijuana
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
	<main id="content" class="site-main mct-single">
		<header class="mct-single__hero">
			<?php if ( $img ) : ?>
				<div class="mct-single__hero-bg" style="background-image:url('<?php echo esc_url( $img ); ?>')"></div>
			<?php endif; ?>
			<div class="mct-container">
				<div class="mct-single__meta mct-reveal">
					<?php if ( $cats ) : ?>
						<span><?php echo esc_html( $cats[0]->name ); ?></span>
					<?php endif; ?>
					<span><?php echo esc_html( get_the_date() ); ?></span>
					<span><?php echo esc_html( sprintf( mct_t( '%d min de lectura', '%d min read' ), $mins ) ); ?></span>
				</div>
				<h1 class="mct-reveal" style="max-width:20ch;margin-top:18px"><?php the_title(); ?></h1>
			</div>
		</header>

		<article <?php post_class( 'mct-single__body' ); ?>>
			<?php the_content(); ?>

			<aside class="mct-single__cta mct-glass mct-reveal">
				<p class="mct-kicker"><?php echo esc_html( mct_t( 'Vive la experiencia', 'Live the experience' ) ); ?></p>
				<h2 style="margin-top:0"><?php echo esc_html( mct_t( 'Más de 80 personajes te esperan', 'More than 80 characters await you' ) ); ?></h2>
				<p><?php echo esc_html( mct_t( mct_info( 'hours_es' ), mct_info( 'hours_en' ) ) ); ?> · <?php echo esc_html( mct_info( 'street' ) ); ?></p>
				<a class="mct-btn" href="<?php echo esc_url( mct_page_url( 'visita' ) ); ?>"><?php echo esc_html( mct_t( 'Planea tu visita', 'Plan your visit' ) ); ?></a>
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
			<section class="mct-related mct-stagger" aria-label="<?php echo esc_attr( mct_t( 'Artículos relacionados', 'Related articles' ) ); ?>">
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
