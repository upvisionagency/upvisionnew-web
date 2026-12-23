<?php
/**
 * Form delivery: POST /wp-json/upv/v1/form.
 * Every valid submission is stored in wp-admin (Dopyty) first and then e-mailed, so nothing is lost when mail fails.
 * Spam protection: hidden trap field, minimum fill time, per-IP rate limit and, once its keys are set, Google reCAPTCHA v3.
 * A failed reCAPTCHA never drops a submission: visitors behind ad blockers or company firewalls cannot load it at all,
 * so such an enquiry is stored and e-mailed with a "possible spam" mark and only the automatic replies are skipped.
 */
if (!defined('ABSPATH')) exit;

add_action('init', function () {
    register_post_type('upv_dopyt', [
        'labels' => ['name' => 'Dopyty', 'singular_name' => 'Dopyt', 'menu_name' => 'Dopyty', 'all_items' => 'Všetky dopyty', 'edit_item' => 'Dopyt', 'search_items' => 'Hľadať v dopytoch', 'not_found' => 'Zatiaľ žiadne dopyty'],
        'public' => false, 'show_ui' => true, 'show_in_menu' => true, 'menu_icon' => 'dashicons-email-alt', 'menu_position' => 26,
        'supports' => ['title', 'editor'], 'capability_type' => 'post', 'capabilities' => ['create_posts' => 'do_not_allow'], 'map_meta_cap' => true,
        'exclude_from_search' => true, 'show_in_rest' => false,
    ]);
});

function upv_form_types(): array {
    return ['contact' => 'Kontakt', 'audit' => 'Bezplatný audit', 'full' => 'Dopyt', 'short' => 'Krátky dopyt', 'newsletter' => 'Newsletter', 'career' => 'Kariéra', 'training' => 'Prihláška na školenie', 'calc' => 'Kalkulačka ROAS a PNO', 'quiz' => 'Test zdravia marketingu'];
}
/** Result of a free tool (ROAS and PNO calculator, marketing health test) as sent by its page (JSON in x.calc): two headline numbers, a verdict, detail rows and optional recommendations. */
function upv_calc_result($raw): array {
    $j = is_string($raw) ? json_decode($raw, true) : null;
    if (!is_array($j)) return [];
    $c = fn($v, int $max) => mb_substr(trim(sanitize_text_field((string) (is_scalar($v) ? $v : ''))), 0, $max);
    $out = ['roas' => $c($j['roas'] ?? '', 20), 'pno' => $c($j['pno'] ?? '', 20), 'state' => in_array($j['state'] ?? '', ['good', 'edge', 'bad'], true) ? $j['state'] : 'none',
        'lr' => $c($j['lr'] ?? '', 20) ?: 'ROAS', 'lp' => $c($j['lp'] ?? '', 20) ?: 'PNO', 'title' => $c($j['vt'] ?? '', 120), 'text' => $c($j['vd'] ?? '', 600), 'rows' => []];
    foreach (array_slice((array) ($j['rows'] ?? []), 0, 16) as $r) {
        if (!is_array($r) || count($r) < 2) continue;
        [$k, $v] = [$c($r[0], 120), $c($r[1], 40)];
        if ($k !== '' && $v !== '') $out['rows'][] = [$k, $v];
    }
    // The marketing health test adds recommendations (title, text). Links are dropped: this text is e-mailed to the address in the form.
    $out['tips'] = [];
    foreach (array_slice((array) ($j['tips'] ?? []), 0, 3) as $r) {
        if (!is_array($r) || count($r) < 2) continue;
        [$k, $v] = [$c($r[0], 160), $c($r[1], 500)];
        if ($k !== '' && $v !== '' && !preg_match('#https?:|www\.|://#i', $k . ' ' . $v)) $out['tips'][] = [$k, $v];
    }
    return $out['roas'] !== '' && $out['pno'] !== '' ? $out : [];
}
/** Mailchimp tag that says which form a contact came from. */
function upv_form_source_tag(string $type, string $goal): string {
    if ($type === 'calc') return 'kalkulacka';
    if ($type === 'quiz') return 'test-marketingu';
    if (str_contains($goal, 'exit popup')) return 'exit-popup';
    if (str_starts_with($goal, 'Krátky formulár')) return 'kratky-formular';
    if (str_starts_with($goal, 'Landing page')) return 'landing-page';
    return ['audit' => 'audit', 'contact' => 'kontakt', 'full' => 'dopyt', 'short' => 'dopyt', 'training' => 'skolenie'][$type] ?? 'dopyt';
}
function upv_form_ts(): string {
    $t = (string) time();
    return $t . '.' . substr(hash_hmac('sha256', $t, wp_salt('nonce')), 0, 16);
}
function upv_form_ts_ok(string $ts): bool {
    [$t, $sig] = array_pad(explode('.', $ts, 2), 2, '');
    if (!ctype_digit($t) || !hash_equals(substr(hash_hmac('sha256', $t, wp_salt('nonce')), 0, 16), $sig)) return false;
    $age = time() - (int) $t;
    return $age >= 3 && $age < DAY_IN_SECONDS; // nobody fills a form in under 3 seconds
}
/** reCAPTCHA runs only on the live domains the key is registered for; the test web keeps the trap, timer and rate limit. */
function upv_recaptcha_active(): bool {
    if (trim((string) get_option('upv_recaptcha_secret', '')) === '' || trim((string) get_option('upv_recaptcha_site', '')) === '') return false;
    $host = strtolower((string) parse_url(home_url(), PHP_URL_HOST));
    return (bool) preg_match('/(^|\.)upvision\.(sk|digital)$/', $host) || (bool) preg_match('/(^|\.)upvision\.(sk|digital)$/', strtolower((string) ($_SERVER['HTTP_HOST'] ?? '')));
}
/** Empty string = passed. Otherwise a short Slovak reason shown to the site owner next to the stored enquiry. */
function upv_recaptcha_doubt(string $token): string {
    $secret = trim((string) get_option('upv_recaptcha_secret', ''));
    if (!upv_recaptcha_active()) return ''; // not configured, or not a live domain
    if ($token === '') return 'reCAPTCHA sa návštevníkovi nenačítala (blokovač reklám alebo firemná sieť)';
    $r = wp_remote_post('https://www.google.com/recaptcha/api/siteverify', ['timeout' => 8, 'body' => ['secret' => $secret, 'response' => $token]]);
    if (is_wp_error($r)) return ''; // Google unreachable: the other protections still apply
    $b = json_decode((string) wp_remote_retrieve_body($r), true);
    if (empty($b['success'])) return 'reCAPTCHA overenie neprešlo';
    if (($b['action'] ?? 'form') !== 'form') return 'reCAPTCHA overenie neprešlo';
    $score = (float) ($b['score'] ?? 0);
    return $score >= 0.5 ? '' : 'nízke skóre reCAPTCHA (' . number_format($score, 1, ',', '') . ' z 1)';
}

add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/form-token', ['methods' => 'GET', 'permission_callback' => '__return_true', 'callback' => function () {
        $res = new WP_REST_Response(['ts' => upv_form_ts(), 'recaptcha' => upv_recaptcha_active() ? trim((string) get_option('upv_recaptcha_site', '')) : '']);
        $res->header('Cache-Control', 'no-store');
        return $res;
    }]);
    register_rest_route('upv/v1', '/form', ['methods' => 'POST', 'permission_callback' => '__return_true', 'callback' => function (WP_REST_Request $r) {
        $p = (array) $r->get_json_params();
        $s = fn(string $k, int $max = 200) => mb_substr(trim(sanitize_text_field((string) ($p[$k] ?? ''))), 0, $max);
        // Messages follow the language of the page the form was sent from, not WPML's REST/admin guess.
        $fl = $s('lang', 5);
        if (in_array($fl, ['sk', 'en', 'cs', 'uk', 'de'], true)) $GLOBALS['upv_lang_override'] = $fl;
        $type = $s('formType', 20);
        $types = upv_form_types();
        if (!isset($types[$type])) return new WP_Error('upv_type', upv_t('Neznámy formulár.'), ['status' => 400]);
        // Bots get a success answer and nothing is stored or sent.
        if ($s('fax') !== '' || !upv_form_ts_ok((string) ($p['ts'] ?? ''))) return ['ok' => true];

        $ip = (string) ($_SERVER['REMOTE_ADDR'] ?? '');
        $key = 'upv_form_' . md5($ip);
        $n = (int) get_transient($key);
        // Logged-in editors testing forms are never rate limited (REST calls here carry no nonce, so read the login cookie).
        $uid = defined('LOGGED_IN_COOKIE') && !empty($_COOKIE[LOGGED_IN_COOKIE]) ? (int) wp_validate_auth_cookie($_COOKIE[LOGGED_IN_COOKIE], 'logged_in') : 0;
        if ($uid && user_can($uid, 'edit_posts')) $n = 0;
        if ($n >= 5) return new WP_Error('upv_rate', upv_t('Priveľa pokusov. Skúste to prosím o chvíľu.'), ['status' => 429]);

        $email = sanitize_email((string) ($p['email'] ?? ''));
        $errors = [];
        if (!is_email($email)) $errors['email'] = upv_t('Zadajte platný e-mail.');
        if ($type !== 'newsletter' && $s('name') === '') $errors['name'] = 'Zadajte meno.';
        if (empty($p['consent'])) $errors['consent'] = upv_t('Bez súhlasu správu nemôžeme prijať.');
        // Training sign-up also needs billing details.
        $x = (array) ($p['x'] ?? []);
        $xs = fn(string $k, int $max = 200) => mb_substr(trim(sanitize_text_field((string) ($x[$k] ?? ''))), 0, $max);
        if ($type === 'training') foreach (['company' => 'Zadajte názov firmy.', 'ico' => 'Zadajte IČO.', 'address' => 'Zadajte fakturačnú adresu.'] as $k => $m) if ($xs($k) === '') $errors[$k] = upv_t($m);
        if ($errors) return new WP_REST_Response(['ok' => false, 'errors' => $errors], 422);
        $doubt = upv_recaptcha_doubt((string) ($p['recaptcha'] ?? ''));
        set_transient($key, $n + 1, 10 * MINUTE_IN_SECONDS);

        $message = mb_substr(trim(sanitize_textarea_field((string) ($p['message'] ?? ''))), 0, 5000);
        $calc = in_array($type, ['calc', 'quiz'], true) ? upv_calc_result($x['calc'] ?? '') : [];
        $calcText = '';
        if ($calc) {
            $calcText = $calc['lr'] . ' ' . $calc['roas'] . ', ' . $calc['lp'] . ' ' . $calc['pno'];
            foreach ($calc['rows'] as [$k, $v]) $calcText .= '; ' . $k . ': ' . $v;
            $calcText .= '. ' . $calc['title'];
        }
        $rows = array_filter([
            'Formulár' => $types[$type], 'Meno' => $s('name'), 'E-mail' => $email, 'Telefón' => $s('phone', 40), 'Web' => $s('web'),
            'Odvetvie' => $s('industry'), 'Cieľ' => $s('goal'), 'Pozícia' => $s('position'),
            'Školenie' => $xs('training'), 'Firma' => $xs('company'), 'IČO' => $xs('ico', 20), 'DIČ' => $xs('dic', 20), 'IČ DPH' => $xs('icdph', 20), 'Fakturačná adresa' => $xs('address', 300), 'Počet účastníkov' => $xs('seats', 5),
            'Výsledok kalkulačky' => $type === 'calc' ? $calcText : '', 'Výsledok testu' => $type === 'quiz' ? $calcText : '', 'Odber tipov' => $xs('newsletter') === '1' ? 'áno, chce dostávať tipy e-mailom' : '',
            'Správa' => $message,
            'Stránka' => $s('page', 300), 'Jazyk' => $s('lang', 5),
        ], fn($v) => $v !== '');
        $body = '';
        foreach ($rows as $k => $v) $body .= $k . ': ' . $v . "\n";

        $who = $s('name') !== '' ? $s('name') : $email;
        if ($doubt !== '') $body .= "\nPozor, možný spam: " . $doubt . ". Ďakovný e-mail sme neposlali.\n";
        $id = wp_insert_post(['post_type' => 'upv_dopyt', 'post_status' => 'private', 'post_title' => ($doubt !== '' ? 'Možný spam – ' : '') . $types[$type] . ': ' . $who, 'post_content' => wp_slash($body)], true);
        if (is_wp_error($id)) return new WP_Error('upv_store', upv_t('Správu sa nepodarilo uložiť.'), ['status' => 500]);
        update_post_meta($id, '_upv_form_type', $type);
        update_post_meta($id, '_upv_email', $email);
        if ($doubt !== '') update_post_meta($id, '_upv_doubt', $doubt);

        $lang_tag = ['sk' => 'SK', 'en' => 'EN', 'cs' => 'CZ', 'uk' => 'UA', 'de' => 'DE'][$fl] ?? 'SK';
        $sent = wp_mail(upv_form_mailbox(), '[UPVISION web ' . $lang_tag . '] ' . ($doubt !== '' ? 'Možný spam – ' : '') . $types[$type] . ': ' . $who, $body, array_merge(['Reply-To: ' . $email], array_map(fn($c) => 'Cc: ' . $c, upv_form_cc())));
        update_post_meta($id, '_upv_mailed', $sent ? '1' : '0');
        // Unverified senders get no automatic reply and no newsletter sign-up, so the form cannot be used to mail strangers.
        if ($doubt !== '') return ['ok' => true];
        $thanked = upv_send_thanks($type, $s('lang', 5) ?: upv_lang(), $email, $s('name'), $rows, $calc);
        update_post_meta($id, '_upv_thanked', $thanked ? '1' : '0');
        // Enquiries are kept in the Mailchimp audience too, tagged by form. Without the newsletter box ticked the contact is stored
        // as non-subscribed ("transactional"), so campaigns cannot be sent to it; job applications never go there.
        if (!in_array($type, ['newsletter', 'career'], true) && function_exists('upv_mc_lead')) { $mc = upv_mc_lead($email, $s('name'), $fl ?: 'sk', upv_form_source_tag($type, $s('goal')), $xs('newsletter') === '1'); if ($mc !== '') update_post_meta($id, '_upv_mailchimp', $mc); }
        if ($type === 'newsletter' && function_exists('upv_mc_subscribe')) { $mc = upv_mc_subscribe($email, $s('name'), $fl ?: 'sk'); if ($mc !== '') update_post_meta($id, '_upv_mailchimp', $mc); }
        return ['ok' => true];
    }]);
});

/* Dopyty list: show whether the e-mail went out. */
add_filter('manage_upv_dopyt_posts_columns', fn($c) => array_merge(array_slice($c, 0, 2), ['upv_mail' => 'E-mail odoslaný', 'upv_thx' => 'Ďakovný e-mail'], array_slice($c, 2)));
add_action('manage_upv_dopyt_posts_custom_column', function ($col, $id) {
    if ($col === 'upv_mail') echo get_post_meta($id, '_upv_mailed', true) === '1' ? 'áno' : 'NIE (skontrolujte SMTP)';
    if ($col === 'upv_thx' && get_post_meta($id, '_upv_doubt', true) !== '') { echo 'neposlaný (možný spam)'; return; }
    if ($col === 'upv_thx' && ($mc = get_post_meta($id, '_upv_mailchimp', true)) !== '') echo 'Mailchimp: ' . esc_html($mc) . '<br>';
    if ($col === 'upv_thx') echo ['1' => 'áno', '0' => 'NIE'][get_post_meta($id, '_upv_thanked', true)] ?? '–';
}, 10, 2);
