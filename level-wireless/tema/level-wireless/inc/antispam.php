<?php
/**
 * Anti-spam de Level Wireless.
 *
 * 1. Formularios de Elementor Pro: campo trampa (honeypot), trampa de tiempo y de JavaScript,
 *    límite de envíos por IP y filtro de contenido (enlaces, alfabetos ajenos, palabras de spam,
 *    correos sin servidor de correo). Los intentos bloqueados se registran y se ven en el Escritorio.
 * 2. El correo de la empresa se publica ofuscado en todo el contenido (los robots no lo pueden copiar).
 * 3. Comentarios, pingbacks y XML-RPC desactivados (el sitio no los usa y son fuente clásica de spam).
 * 4. Desafíos de seguridad (1.0.20): pregunta aritmética visible + prueba de trabajo invisible que resuelve
 *    el navegador. Sin servicios externos ni claves: el desafío se firma con las claves de WordPress,
 *    caduca y solo sirve una vez.
 *
 * @package level-wireless
 */

defined( 'ABSPATH' ) || exit;

/* ---------------------------------------------------------------- Ajustes */

/** Segundos mínimos que una persona tarda en llenar el formulario. */
const LVW_SPAM_MIN_SECONDS = 4;
/** Envíos permitidos por IP en la ventana de tiempo. */
const LVW_SPAM_MAX_PER_WINDOW = 4;
const LVW_SPAM_WINDOW         = 15 * MINUTE_IN_SECONDS;
/** Puntos a partir de los cuales un envío se considera spam. */
const LVW_SPAM_THRESHOLD = 3;

/** Palabras y frases típicas del spam que llega a formularios de empresas. */
function lvw_spam_keywords() {
	return apply_filters(
		'lvw_spam_keywords',
		array(
			'seo', 'backlink', 'link building', 'guest post', 'rank your website', 'first page of google', 'page 1 of google',
			'web design', 'website design', 'redesign your website', 'web development', 'app development', 'outsourcing',
			'crypto', 'bitcoin', 'btc', 'forex', 'binary option', 'investment opportunity', 'loan', 'casino', 'betting',
			'viagra', 'cialis', 'pharmacy', 'weight loss', 'dating', 'sex', 'porn', 'escort',
			'lead generation', 'email list', 'b2b leads', 'marketing services', 'social media management', 'increase your sales',
			'unsubscribe', 'opt out', 'click here', 'limited time', 'free trial', 'whatsapp me', 'telegram', 'wechat',
			'monkeydigital', 'ahrefs', 'domain authority', 'traffic to your website', 'video explainer', 'ai chatbot for your website',
		)
	);
}

/** Vigencia de un desafío y bits de la prueba de trabajo (14 ≈ 16 mil cálculos, ~1 s en un teléfono). */
const LVW_CAP_TTL      = 2 * HOUR_IN_SECONDS;
const LVW_CAP_POW_BITS = 14;

/* ---------------------------------------------------------------- Utilidades */

function lvw_spam_ip() {
	$ip = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	// Detrás de Cloudflare la IP real llega en esta cabecera.
	if ( ! empty( $_SERVER['HTTP_CF_CONNECTING_IP'] ) ) {
		$ip = sanitize_text_field( wp_unslash( $_SERVER['HTTP_CF_CONNECTING_IP'] ) );
	}
	return filter_var( $ip, FILTER_VALIDATE_IP ) ? $ip : '0.0.0.0';
}

/** IP sin el último bloque, para el registro (privacidad). */
function lvw_spam_ip_anon( $ip ) {
	return function_exists( 'wp_privacy_anonymize_ip' ) ? wp_privacy_anonymize_ip( $ip ) : preg_replace( '/\.\d+$/', '.0', $ip );
}

/** Guarda un intento bloqueado (máx. 100) y suma al contador. */
function lvw_spam_log( $reasons, $email = '' ) {
	$log = get_option( 'lvw_spam_log', array() );
	$log = is_array( $log ) ? $log : array();
	array_unshift(
		$log,
		array(
			't'      => time(),
			'ip'     => lvw_spam_ip_anon( lvw_spam_ip() ),
			'domain' => $email && strpos( $email, '@' ) ? strtolower( substr( strrchr( $email, '@' ), 1 ) ) : '',
			'why'    => implode( ', ', $reasons ),
		)
	);
	update_option( 'lvw_spam_log', array_slice( $log, 0, 100 ), false );
	update_option( 'lvw_spam_count', (int) get_option( 'lvw_spam_count', 0 ) + 1, false );
}

/**
 * Analiza un envío. Devuelve array( puntos, motivos, bloquear_directo ).
 *
 * @param array $f      Campos id => valor.
 * @param array $server Datos de la petición (lvw_js, lvw_t).
 */
/** Proveedores de correo conocidos: no hace falta consultar DNS. */
function lvw_spam_common_domain( $domain ) {
	$domain = strtolower( $domain );
	return (bool) preg_match( '/^(gmail|googlemail|hotmail|outlook|live|msn|yahoo|ymail|icloud|me|aol|proton|protonmail|prodigy|infinitummail)\.(com|com\.mx|mx|es|me|net)$/', $domain );
}

/** Solo se castiga un dominio sin DNS si el servidor sí puede resolver nombres (evita falsos positivos). */
function lvw_spam_dns_ok() {
	static $ok = null;
	if ( null === $ok ) {
		$ok = function_exists( 'checkdnsrr' ) && checkdnsrr( 'gmail.com', 'MX' );
	}
	return $ok;
}

function lvw_spam_score( $f, $server ) {
	$score   = 0;
	$reasons = array();
	$hard    = false;

	// Trampa de JavaScript y de tiempo (la añade level.js al cargar la página).
	if ( empty( $server['lvw_js'] ) ) {
		$score    += 2;
		$reasons[] = 'sin JavaScript';
	} elseif ( isset( $server['lvw_t'] ) && (float) $server['lvw_t'] < LVW_SPAM_MIN_SECONDS ) {
		$hard      = true;
		$reasons[] = sprintf( 'enviado en %.1f s', (float) $server['lvw_t'] );
	}

	$text  = trim( implode( "\n", array_map( 'strval', $f ) ) );
	$msg   = isset( $f['message'] ) ? (string) $f['message'] : '';
	$name  = isset( $f['name'] ) ? (string) $f['name'] : '';
	$email = isset( $f['email'] ) ? strtolower( trim( (string) $f['email'] ) ) : '';

	// Enlaces.
	$links = preg_match_all( '~(https?://|www\.|\[url|<a\s|\.(ru|cn|xyz|top|click|link|shop|online|site)\b)~i', $text );
	if ( $links >= 2 ) {
		$score    += 3;
		$reasons[] = $links . ' enlaces';
	} elseif ( 1 === $links ) {
		$score    += 1;
		$reasons[] = '1 enlace';
	}
	if ( preg_match( '~(https?://|www\.|\.[a-z]{2,6}/)~i', $name ) ) {
		$score    += 3;
		$reasons[] = 'enlace en el nombre';
	}

	// Alfabetos que no usa la clientela (cirílico, chino, japonés, coreano, árabe, tailandés).
	if ( preg_match( '/[\x{0400}-\x{04FF}\x{4E00}-\x{9FFF}\x{3040}-\x{30FF}\x{AC00}-\x{D7AF}\x{0600}-\x{06FF}\x{0E00}-\x{0E7F}]/u', $text ) ) {
		$score    += 3;
		$reasons[] = 'alfabeto extranjero';
	}

	// Palabras de spam (máximo 3 puntos).
	$hay = $msg . ' ' . ( isset( $f['company'] ) ? $f['company'] : '' );
	$hit = array();
	foreach ( lvw_spam_keywords() as $k ) {
		// Palabra completa: «seo» no coincide con «deseo», ni «sex» con «sexto».
		if ( preg_match( '/(?<![\\p{L}\\p{N}])' . preg_quote( $k, '/' ) . '(?![\\p{L}\\p{N}])/iu', $hay ) ) {
			$hit[] = trim( $k );
		}
	}
	if ( $hit ) {
		$score    += min( 3, count( $hit ) * 2 );
		$reasons[] = 'palabras: ' . implode( '/', array_slice( $hit, 0, 3 ) );
	}

	// Mensaje enteramente en inglés (la clientela escribe en español).
	if ( strlen( $msg ) > 60 && preg_match_all( '/\b(the|and|your|you|we|our|with|for|website|business|services)\b/i', $msg ) >= 5
		&& ! preg_match( '/\b(el|la|los|las|que|de|para|con|empresa|internet|hola)\b/i', $msg ) ) {
		$score    += 2;
		$reasons[] = 'mensaje en inglés';
	}

	// Correo: formato y servidor de correo (MX) del dominio.
	if ( $email ) {
		if ( ! is_email( $email ) ) {
			$score    += 3;
			$reasons[] = 'correo inválido';
		} else {
			$domain = substr( strrchr( $email, '@' ), 1 );
			$temp   = array( 'mailinator.com', 'yopmail.com', 'guerrillamail.com', 'tempmail.com', '10minutemail.com', 'sharklasers.com', 'trashmail.com', 'getnada.com', 'temp-mail.org', 'dispostable.com' );
			if ( in_array( $domain, $temp, true ) ) {
				$score    += 3;
				$reasons[] = 'correo desechable';
			} elseif ( ! lvw_spam_common_domain( $domain ) && lvw_spam_dns_ok() && ! checkdnsrr( $domain, 'MX' ) && ! checkdnsrr( $domain, 'A' ) ) {
				$score    += 3;
				$reasons[] = 'dominio de correo inexistente';
			}
		}
	}

	// Teléfono sin dígitos suficientes.
	if ( isset( $f['phone'] ) && '' !== trim( (string) $f['phone'] ) && strlen( preg_replace( '/\D/', '', (string) $f['phone'] ) ) < 7 ) {
		$score    += 1;
		$reasons[] = 'teléfono inválido';
	}

	// Mismo texto en todos los campos (relleno automático).
	$vals = array_filter( array_map( 'trim', array_map( 'strval', $f ) ) );
	if ( count( $vals ) >= 4 && count( array_unique( array_map( 'strtolower', $vals ) ) ) <= 2 ) {
		$score    += 3;
		$reasons[] = 'campos repetidos';
	}

	return array( $score, $reasons, $hard );
}

/* ---------------------------------------------------------------- Desafíos de seguridad */

function lvw_cap_key() {
	return hash( 'sha256', wp_salt( 'auth' ) . '|lvw-cap' );
}

function lvw_cap_sign( $id, $exp, $answer ) {
	return hash_hmac( 'sha256', $id . '|' . $exp . '|' . (int) $answer, lvw_cap_key() );
}

/** Crea un desafío nuevo: pregunta, token firmado (id.caducidad.firma) y dificultad de la prueba de trabajo. */
function lvw_cap_new() {
	$a = wp_rand( 2, 9 );
	$b = wp_rand( 1, 9 );
	if ( wp_rand( 0, 1 ) && $a > $b ) {
		$q   = sprintf( '¿Cuánto es %d menos %d?', $a, $b );
		$ans = $a - $b;
	} else {
		$q   = sprintf( '¿Cuánto es %d más %d?', $a, $b );
		$ans = $a + $b;
	}
	$id  = strtolower( wp_generate_password( 20, false, false ) );
	$exp = time() + LVW_CAP_TTL;
	return array(
		'q'     => $q,
		'token' => $id . '.' . $exp . '.' . lvw_cap_sign( $id, $exp, $ans ),
		'bits'  => LVW_CAP_POW_BITS,
	);
}

/** Cuántos bits en cero tiene al inicio un hash hexadecimal. */
function lvw_cap_zero_bits( $hex ) {
	$bits = 0;
	foreach ( str_split( $hex ) as $c ) {
		$v = hexdec( $c );
		if ( 0 === $v ) {
			$bits += 4;
			continue;
		}
		$bits += 3 - (int) floor( log( $v, 2 ) );
		break;
	}
	return $bits;
}

/**
 * Verifica el desafío. Devuelve array( estado, puntos_extra ) donde estado es
 * 'ok', 'missing' (no hay desafío: el navegador no ejecutó JavaScript), 'expired', 'used' o 'wrong'.
 */
function lvw_cap_verify( $token, $answer, $pow ) {
	$parts = explode( '.', (string) $token );
	if ( 3 !== count( $parts ) || ! preg_match( '/^[a-z0-9]{20}$/', $parts[0] ) ) {
		return array( 'missing', 0 );
	}
	list( $id, $exp, $sig ) = $parts;
	$exp = (int) $exp;
	if ( $exp < time() ) {
		return array( 'expired', 0 );
	}
	// Cada desafío sirve para un solo intento, acertado o no (impide probar todas las respuestas).
	if ( get_transient( 'lvw_cap_' . $id ) ) {
		return array( 'used', 0 );
	}
	set_transient( 'lvw_cap_' . $id, 1, LVW_CAP_TTL );
	$answer = trim( (string) $answer );
	if ( ! preg_match( '/^-?\d{1,3}$/', $answer ) || ! hash_equals( lvw_cap_sign( $id, $exp, (int) $answer ), (string) $sig ) ) {
		return array( 'wrong', 0 );
	}
	// Prueba de trabajo: si falta (navegador muy antiguo) solo suma puntos; si es falsa, también.
	$pow = (string) $pow;
	if ( '' === $pow || ! ctype_digit( $pow ) || lvw_cap_zero_bits( hash( 'sha256', $id . ':' . $pow ) ) < LVW_CAP_POW_BITS ) {
		return array( 'ok', 2 );
	}
	return array( 'ok', 0 );
}

/** Endpoint AJAX (sin caché) que entrega un desafío nuevo. */
function lvw_cap_ajax() {
	nocache_headers();
	wp_send_json_success( lvw_cap_new() );
}
add_action( 'wp_ajax_lvw_challenge', 'lvw_cap_ajax' );
add_action( 'wp_ajax_nopriv_lvw_challenge', 'lvw_cap_ajax' );

/* ---------------------------------------------------------------- 1. Formularios de Elementor Pro */

add_action(
	'elementor_pro/forms/validation',
	function ( $record, $ajax_handler ) {
		$fields = array();
		foreach ( (array) $record->get( 'fields' ) as $id => $field ) {
			if ( isset( $field['type'] ) && 'honeypot' === $field['type'] ) {
				continue; // Elementor valida su propio campo trampa.
			}
			$fields[ $id ] = isset( $field['value'] ) && ! is_array( $field['value'] ) ? (string) $field['value'] : '';
		}
		// phpcs:disable WordPress.Security.NonceVerification.Missing -- Elementor ya verificó la petición.
		$server = array(
			'lvw_js' => isset( $_POST['lvw_js'] ) ? sanitize_text_field( wp_unslash( $_POST['lvw_js'] ) ) : '',
			'lvw_t'  => isset( $_POST['lvw_t'] ) ? (float) $_POST['lvw_t'] : 0,
		);
		$trap   = ! empty( $_POST['lvw_web'] ); // Campo trampa propio (invisible para personas).
		list( $cap, $cap_pts ) = lvw_cap_verify(
			isset( $_POST['lvw_cap_token'] ) ? sanitize_text_field( wp_unslash( $_POST['lvw_cap_token'] ) ) : '',
			isset( $_POST['lvw_cap'] ) ? sanitize_text_field( wp_unslash( $_POST['lvw_cap'] ) ) : '',
			isset( $_POST['lvw_pow'] ) ? sanitize_text_field( wp_unslash( $_POST['lvw_pow'] ) ) : ''
		);
		// phpcs:enable

		$reasons = array();
		$block   = false;

		// Límite de envíos por IP (cuenta también los intentos con el desafío mal resuelto).
		$key  = 'lvw_rl_' . md5( lvw_spam_ip() );
		$hits = (int) get_transient( $key );
		if ( $hits >= LVW_SPAM_MAX_PER_WINDOW ) {
			$block     = true;
			$reasons[] = 'demasiados envíos desde la misma IP';
		}
		set_transient( $key, $hits + 1, LVW_SPAM_WINDOW );

		// Desafío de seguridad: una persona que se equivoca recibe un aviso claro y una pregunta nueva.
		if ( ! $block && in_array( $cap, array( 'wrong', 'expired', 'used' ), true ) ) {
			$msg = 'wrong' === $cap
				? __( 'La respuesta de la verificación de seguridad no es correcta. Te pusimos una pregunta nueva.', 'level-wireless' )
				: __( 'La verificación de seguridad caducó. Responde la pregunta nueva y envía otra vez.', 'level-wireless' );
			lvw_spam_log( array( 'desafío: ' . $cap ), isset( $fields['email'] ) ? $fields['email'] : '' );
			$ajax_handler->add_error_message( $msg );
			$ajax_handler->add_error( 'lvw_cap', $msg );
			return;
		}

		if ( $trap ) {
			$block     = true;
			$reasons[] = 'campo trampa lleno';
		}

		list( $score, $why, $hard ) = lvw_spam_score( $fields, $server );
		$reasons = array_merge( $reasons, $why );
		if ( 'missing' === $cap ) {
			$score    += 3;
			$reasons[] = 'sin desafío de seguridad';
		} elseif ( $cap_pts ) {
			$score    += $cap_pts;
			$reasons[] = 'sin prueba de trabajo';
		}
		if ( $hard || $score >= LVW_SPAM_THRESHOLD ) {
			$block = true;
		}

		if ( $block ) {
			lvw_spam_log( $reasons, isset( $fields['email'] ) ? $fields['email'] : '' );
			$ajax_handler->add_error_message(
				__( 'No pudimos enviar tu mensaje. Si eres una persona, escríbenos por WhatsApp o llámanos al +52 (664) 641 0640.', 'level-wireless' )
			);
			$first = array_key_first( $fields );
			if ( $first ) {
				$ajax_handler->add_error( $first, __( 'Revisa la información.', 'level-wireless' ) );
			}
		}
	},
	10,
	2
);

/* ---------------------------------------------------------------- 2. Correo ofuscado en el contenido */

/**
 * Ofusca el correo de la empresa (y los mailto:) en el HTML, sin tocar los <script> (JSON-LD).
 */
function lvw_obfuscate_emails( $html ) {
	if ( ! is_string( $html ) || false === strpos( $html, '@' ) || is_admin() ) {
		return $html;
	}
	$parts = preg_split( '~(<script\b[^>]*>.*?</script>)~is', $html, -1, PREG_SPLIT_DELIM_CAPTURE );
	foreach ( $parts as $i => $p ) {
		if ( 0 === stripos( $p, '<script' ) ) {
			continue;
		}
		$parts[ $i ] = preg_replace_callback(
			'/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/',
			function ( $m ) {
				return antispambot( $m[0] );
			},
			$p
		);
	}
	return implode( '', $parts );
}
add_filter( 'the_content', 'lvw_obfuscate_emails', 99 );
add_filter( 'elementor/frontend/the_content', 'lvw_obfuscate_emails', 99 );
add_filter( 'widget_text', 'lvw_obfuscate_emails', 99 );

/* ---------------------------------------------------------------- 3. Comentarios, pingbacks y XML-RPC */

add_filter( 'comments_open', '__return_false', 20 );
add_filter( 'pings_open', '__return_false', 20 );
add_filter( 'comments_array', '__return_empty_array', 10 );
add_filter( 'xmlrpc_enabled', '__return_false' );
add_filter(
	'wp_headers',
	function ( $h ) {
		unset( $h['X-Pingback'] );
		return $h;
	}
);
add_filter(
	'xmlrpc_methods',
	function ( $m ) {
		unset( $m['pingback.ping'], $m['pingback.extensions.getPingbacks'] );
		return $m;
	}
);

/* ---------------------------------------------------------------- 4. Panel en el Escritorio */

add_action(
	'wp_dashboard_setup',
	function () {
		if ( ! current_user_can( 'manage_options' ) ) {
			return;
		}
		wp_add_dashboard_widget(
			'lvw_spam_widget',
			__( 'Level Wireless: spam bloqueado', 'level-wireless' ),
			function () {
				$log = (array) get_option( 'lvw_spam_log', array() );
				printf( '<p><strong>%d</strong> %s</p>', (int) get_option( 'lvw_spam_count', 0 ), esc_html__( 'envíos de spam bloqueados en los formularios desde que se activó la protección.', 'level-wireless' ) );
				if ( ! $log ) {
					echo '<p>' . esc_html__( 'Aún no hay intentos bloqueados.', 'level-wireless' ) . '</p>';
					return;
				}
				echo '<table class="widefat striped"><thead><tr><th>Fecha</th><th>Motivo</th><th>Dominio</th><th>IP</th></tr></thead><tbody>';
				foreach ( array_slice( $log, 0, 15 ) as $r ) {
					printf(
						'<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>',
						esc_html( wp_date( 'd/m H:i', (int) $r['t'] ) ),
						esc_html( $r['why'] ),
						esc_html( $r['domain'] ),
						esc_html( $r['ip'] )
					);
				}
				echo '</tbody></table>';
			}
		);
	}
);
