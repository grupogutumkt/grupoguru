<?php
/**
 * Widget de Elementor: Slider Panorámico 3D con efectos motion.
 * Totalmente editable desde Elementor (imágenes, textos, botones, velocidad, efectos).
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

use Elementor\Controls_Manager;
use Elementor\Repeater;
use Elementor\Widget_Base;

class LVW_Slider_3D_Widget extends Widget_Base {

	public function get_name() {
		return 'lvw-slider-3d';
	}

	public function get_title() {
		return __( 'Slider Panorámico 3D', 'level-wireless' );
	}

	public function get_icon() {
		return 'eicon-slider-3d';
	}

	public function get_categories() {
		return array( 'lvw' );
	}

	public function get_keywords() {
		return array( 'slider', 'hero', '3d', 'panoramico', 'level' );
	}

	public function get_script_depends() {
		return array( 'lvw-swiper', 'lvw-main' );
	}

	public function get_style_depends() {
		return array( 'lvw-swiper', 'lvw-main' );
	}

	protected function register_controls() {
		$this->start_controls_section( 'slides_section', array( 'label' => __( 'Diapositivas', 'level-wireless' ) ) );

		$rep = new Repeater();
		$rep->add_control( 'image', array( 'label' => __( 'Imagen panorámica (2400×1030 recomendado)', 'level-wireless' ), 'type' => Controls_Manager::MEDIA ) );
		$rep->add_control( 'thumb_label', array( 'label' => __( 'Etiqueta de miniatura', 'level-wireless' ), 'type' => Controls_Manager::TEXT, 'default' => 'Servicio' ) );
		$rep->add_control( 'kicker', array( 'label' => __( 'Antetítulo', 'level-wireless' ), 'type' => Controls_Manager::TEXT, 'default' => 'Level Wireless' ) );
		$rep->add_control(
			'title',
			array(
				'label'   => __( 'Título (usa <em> para el texto con degradado)', 'level-wireless' ),
				'type'    => Controls_Manager::TEXTAREA,
				'default' => 'Internet <em>empresarial</em>',
			)
		);
		$rep->add_control( 'text', array( 'label' => __( 'Texto', 'level-wireless' ), 'type' => Controls_Manager::TEXTAREA ) );
		$rep->add_control( 'chips', array( 'label' => __( 'Etiquetas (separadas por coma)', 'level-wireless' ), 'type' => Controls_Manager::TEXT, 'default' => 'Dedicado, Simétrico, SLA 99.85%' ) );
		$rep->add_control( 'btn_text', array( 'label' => __( 'Botón principal', 'level-wireless' ), 'type' => Controls_Manager::TEXT, 'default' => '¡Contrata ahora!' ) );
		$rep->add_control( 'btn_link', array( 'label' => __( 'Enlace principal', 'level-wireless' ), 'type' => Controls_Manager::URL ) );
		$rep->add_control( 'btn2_text', array( 'label' => __( 'Botón secundario', 'level-wireless' ), 'type' => Controls_Manager::TEXT ) );
		$rep->add_control( 'btn2_link', array( 'label' => __( 'Enlace secundario', 'level-wireless' ), 'type' => Controls_Manager::URL ) );
		$rep->add_control(
			'focus',
			array(
				'label'   => __( 'Punto focal de la imagen', 'level-wireless' ),
				'type'    => Controls_Manager::SELECT,
				'default' => 'center center',
				'options' => array(
					'center center' => 'Centro',
					'left center'   => 'Izquierda',
					'right center'  => 'Derecha',
					'center top'    => 'Arriba',
					'center bottom' => 'Abajo',
				),
			)
		);

		$this->add_control(
			'slides',
			array(
				'label'       => __( 'Diapositivas', 'level-wireless' ),
				'type'        => Controls_Manager::REPEATER,
				'fields'      => $rep->get_controls(),
				'title_field' => '{{{ thumb_label }}}',
			)
		);
		$this->end_controls_section();

		$this->start_controls_section( 'settings_section', array( 'label' => __( 'Ajustes', 'level-wireless' ) ) );
		$this->add_control( 'delay', array( 'label' => __( 'Tiempo por diapositiva (ms)', 'level-wireless' ), 'type' => Controls_Manager::NUMBER, 'default' => 7000, 'min' => 2500, 'step' => 500 ) );
		$this->add_control( 'show_thumbs', array( 'label' => __( 'Miniaturas 3D', 'level-wireless' ), 'type' => Controls_Manager::SWITCHER, 'default' => 'yes', 'return_value' => 'yes' ) );
		$this->add_control( 'show_network', array( 'label' => __( 'Red de datos animada', 'level-wireless' ), 'type' => Controls_Manager::SWITCHER, 'default' => 'yes', 'return_value' => 'yes' ) );
		$this->add_control(
			'title_tag',
			array(
				'label'   => __( 'Etiqueta del primer título (SEO)', 'level-wireless' ),
				'type'    => Controls_Manager::SELECT,
				'default' => 'h1',
				'options' => array( 'h1' => 'H1', 'h2' => 'H2' ),
			)
		);
		$this->add_control( 'scroll_label', array( 'label' => __( 'Texto lateral', 'level-wireless' ), 'type' => Controls_Manager::TEXT, 'default' => 'Desliza para explorar' ) );
		$this->end_controls_section();
	}

	private function link_attrs( $link ) {
		if ( empty( $link['url'] ) ) {
			return 'href="#"';
		}
		$a = 'href="' . esc_url( $link['url'] ) . '"';
		if ( ! empty( $link['is_external'] ) ) {
			$a .= ' target="_blank" rel="noopener"';
		}
		return $a;
	}

	protected function render() {
		$s      = $this->get_settings_for_display();
		$slides = ! empty( $s['slides'] ) ? $s['slides'] : array();
		if ( ! $slides ) {
			echo '<p style="padding:40px;text-align:center">' . esc_html__( 'Agrega diapositivas al slider.', 'level-wireless' ) . '</p>';
			return;
		}
		$total   = count( $slides );
		$allowed = array( 'em' => array(), 'strong' => array(), 'br' => array(), 'span' => array( 'class' => array() ) );
		?>
		<section class="lvw-hero" data-delay="<?php echo esc_attr( (int) $s['delay'] ); ?>" aria-roledescription="carousel" aria-label="<?php esc_attr_e( 'Servicios destacados', 'level-wireless' ); ?>">
			<div class="swiper">
				<div class="swiper-wrapper">
					<?php
					foreach ( $slides as $i => $sl ) :
						$img = ! empty( $sl['image']['id'] ) ? wp_get_attachment_image_url( $sl['image']['id'], 'full' ) : ( isset( $sl['image']['url'] ) ? $sl['image']['url'] : '' );
						$tag = ( 0 === $i ) ? $s['title_tag'] : 'h2';
						$chips = ! empty( $sl['chips'] ) ? array_filter( array_map( 'trim', explode( ',', $sl['chips'] ) ) ) : array();
						?>
						<div class="swiper-slide" role="group" aria-label="<?php echo esc_attr( ( $i + 1 ) . ' / ' . $total ); ?>">
							<div class="lvw-hero__depth">
								<div class="lvw-hero__bg" style="background-image:url('<?php echo esc_url( $img ); ?>');background-position:<?php echo esc_attr( $sl['focus'] ); ?>"></div>
							</div>
							<div class="lvw-hero__shade"></div>
							<div class="lvw-hero__content">
								<div class="lvw-hero__content-inner">
									<?php if ( $sl['kicker'] ) : ?>
										<p class="lvw-kicker lvw-hero__kicker lvw-anim"><?php echo esc_html( $sl['kicker'] ); ?></p>
									<?php endif; ?>
									<<?php echo esc_html( $tag ); ?> class="lvw-hero__title"><?php echo wp_kses( $sl['title'], $allowed ); ?></<?php echo esc_html( $tag ); ?>>
									<?php if ( $sl['text'] ) : ?>
										<p class="lvw-hero__text lvw-anim"><?php echo wp_kses( $sl['text'], $allowed ); ?></p>
									<?php endif; ?>
									<?php if ( $chips ) : ?>
										<ul class="lvw-hero__chips lvw-anim">
											<?php foreach ( $chips as $c ) : ?>
												<li><?php echo esc_html( $c ); ?></li>
											<?php endforeach; ?>
										</ul>
									<?php endif; ?>
									<div class="lvw-hero__ctas lvw-anim">
										<?php if ( $sl['btn_text'] ) : ?>
											<a class="lvw-btn" <?php echo $this->link_attrs( $sl['btn_link'] ); // phpcs:ignore ?>><?php echo esc_html( $sl['btn_text'] ); ?></a>
										<?php endif; ?>
										<?php if ( $sl['btn2_text'] ) : ?>
											<a class="lvw-btn lvw-btn--ghost" <?php echo $this->link_attrs( $sl['btn2_link'] ); // phpcs:ignore ?>><?php echo esc_html( $sl['btn2_text'] ); ?></a>
										<?php endif; ?>
									</div>
								</div>
							</div>
						</div>
					<?php endforeach; ?>
				</div>
			</div>
			<?php if ( 'yes' === $s['show_network'] ) : ?>
				<canvas class="lvw-hero__network" aria-hidden="true"></canvas>
			<?php endif; ?>
			<div class="lvw-hero__ui">
				<div class="lvw-hero__count"><b>01</b> / <?php echo esc_html( str_pad( (string) $total, 2, '0', STR_PAD_LEFT ) ); ?></div>
				<div class="lvw-hero__progress"><i></i></div>
				<div class="lvw-hero__arrows">
					<button class="lvw-hero__arrow lvw-hero__arrow--prev" type="button" aria-label="<?php esc_attr_e( 'Anterior', 'level-wireless' ); ?>"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M15 5l-7 7 7 7"/></svg></button>
					<button class="lvw-hero__arrow lvw-hero__arrow--next" type="button" aria-label="<?php esc_attr_e( 'Siguiente', 'level-wireless' ); ?>"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9 5l7 7-7 7"/></svg></button>
				</div>
				<?php if ( 'yes' === $s['show_thumbs'] ) : ?>
					<div class="lvw-hero__thumbs">
						<?php
						foreach ( $slides as $i => $sl ) :
							$th = ! empty( $sl['image']['id'] ) ? wp_get_attachment_image_url( $sl['image']['id'], 'medium' ) : ( isset( $sl['image']['url'] ) ? $sl['image']['url'] : '' );
							?>
							<button class="lvw-hero__thumb" type="button" style="background-image:url('<?php echo esc_url( $th ); ?>')" aria-label="<?php echo esc_attr( $sl['thumb_label'] ); ?>"><span><?php echo esc_html( $sl['thumb_label'] ); ?></span></button>
						<?php endforeach; ?>
					</div>
				<?php endif; ?>
			</div>
			<?php if ( $s['scroll_label'] ) : ?>
				<div class="lvw-hero__scroll" aria-hidden="true"><?php echo esc_html( $s['scroll_label'] ); ?></div>
			<?php endif; ?>
		</section>
		<?php
	}
}
