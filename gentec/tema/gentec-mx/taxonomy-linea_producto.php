<?php
/**
 * Archivo de Línea / Categoría del catálogo GENTEC.
 * Muestra hero con descripción SEO, subcategorías y la rejilla de productos.
 * Si existe una plantilla "Archivo" en Elementor Pro → Theme Builder, ésta tiene prioridad.
 *
 * @package gentec-mx
 */

defined( 'ABSPATH' ) || exit;

get_header();

if ( function_exists( 'elementor_theme_do_location' ) && elementor_theme_do_location( 'archive' ) ) {
	get_footer();
	return;
}

$term     = get_queried_object();
$children = get_terms(
	array(
		'taxonomy'   => 'linea_producto',
		'parent'     => $term->term_id,
		'hide_empty' => false,
	)
);
$hero     = get_term_meta( $term->term_id, '_gtc_hero', true );
$root     = $term;
while ( $root->parent ) {
	$root = get_term( $root->parent, 'linea_producto' );
}
if ( ! $hero ) {
	$hero = get_term_meta( $root->term_id, '_gtc_hero', true );
}
$hero_url = $hero ? gtc_media_url( $hero ) : '';
?>
<main id="content" class="site-main gtc-archive">
	<header class="gtc-page-hero gtc-page-hero--cat">
		<?php if ( $hero_url ) : ?>
			<div class="gtc-page-hero__bg gtc-parallax" data-gtc-speed="0.12" style="background-image:url('<?php echo esc_url( $hero_url ); ?>')"></div>
		<?php endif; ?>
		<canvas class="gtc-molecules" aria-hidden="true"></canvas>
		<div class="gtc-container gtc-page-hero__inner">
			<nav class="gtc-crumbs gtc-crumbs--light">
				<?php
				if ( function_exists( 'rank_math_the_breadcrumbs' ) ) {
					rank_math_the_breadcrumbs();
				} else {
					echo '<a href="' . esc_url( gtc_page_url( 'home' ) ) . '">' . esc_html( gtc_t( 'Inicio', 'Home' ) ) . '</a> / <a href="' . esc_url( gtc_page_url( 'catalogo' ) ) . '">' . esc_html( gtc_t( 'Catálogo', 'Catalog' ) ) . '</a>';
				}
				?>
			</nav>
			<p class="gtc-kicker gtc-reveal"><?php echo esc_html( $root->term_id === $term->term_id ? gtc_t( 'Catálogo GENTEC®', 'GENTEC® Catalog' ) : $root->name ); ?></p>
			<h1 class="gtc-reveal"><?php echo esc_html( $term->name ); ?></h1>
			<?php if ( $term->description ) : ?>
				<div class="gtc-page-hero__text gtc-reveal"><?php echo wp_kses_post( wpautop( $term->description ) ); ?></div>
			<?php endif; ?>
		</div>
	</header>

	<div class="gtc-container gtc-archive__body">
		<?php if ( $children && ! is_wp_error( $children ) ) : ?>
			<section class="gtc-archive__cats">
				<h2 class="gtc-h-sm"><?php echo esc_html( gtc_t( 'Categorías', 'Categories' ) ); ?></h2>
				<div class="gtc-cgrid gtc-stagger">
					<?php
					foreach ( $children as $c ) {
						echo gtc_term_card( $c ); // phpcs:ignore
					}
					?>
				</div>
			</section>
		<?php endif; ?>

		<?php if ( have_posts() ) : ?>
			<section class="gtc-archive__products">
				<h2 class="gtc-h-sm"><?php echo esc_html( sprintf( gtc_t( 'Productos de %s', '%s products' ), $term->name ) ); ?></h2>
				<div class="gtc-pgrid gtc-stagger">
					<?php
					while ( have_posts() ) {
						the_post();
						echo gtc_product_card( get_post() ); // phpcs:ignore
					}
					?>
				</div>
				<?php
				the_posts_pagination(
					array(
						'prev_text' => '←',
						'next_text' => '→',
						'class'     => 'gtc-pagination',
					)
				);
				?>
			</section>
		<?php endif; ?>

		<section class="gtc-cta-band gtc-reveal">
			<div>
				<p class="gtc-kicker"><?php echo esc_html( gtc_t( '¿No encuentras tu modelo?', "Can't find your model?" ) ); ?></p>
				<h2><?php echo esc_html( gtc_t( 'Te lo conseguimos directo de fábrica', 'We source it factory-direct' ) ); ?></h2>
			</div>
			<a class="gtc-btn" href="<?php echo esc_url( gtc_page_url( 'contacto' ) . '#cotizar' ); ?>"><?php echo esc_html( gtc_t( 'Solicitar cotización', 'Request a quote' ) ); ?></a>
		</section>
	</div>
</main>
<?php
get_footer();
