<?php
/* Newsletter sign-ups go to Mailchimp too: the member is added to the chosen audience (double opt-in by default)
   with the site language and the tags "web" and "web-<LANG>". The API key is entered by the owner in Nastavenia > UPVISION. */
if (!defined('ABSPATH')) exit;

function upv_mc_key(): string { return trim((string) get_option('upv_mc_key', '')); }
function upv_mc_api(string $method, string $path, ?array $body = null) {
    $key = upv_mc_key();
    if (!preg_match('/-([a-z]+\d+)$/', $key, $m)) return new WP_Error('upv_mc_key', 'Chýba alebo je neplatný Mailchimp API kľúč.');
    $r = wp_remote_request('https://' . $m[1] . '.api.mailchimp.com/3.0' . $path, [
        'method' => $method, 'timeout' => 8,
        'headers' => ['Authorization' => 'Basic ' . base64_encode('upv:' . $key), 'Content-Type' => 'application/json'],
        'body' => $body === null ? null : wp_json_encode($body),
    ]);
    if (is_wp_error($r)) return $r;
    $code = (int) wp_remote_retrieve_response_code($r);
    $j = json_decode((string) wp_remote_retrieve_body($r), true);
    if ($code >= 300) return new WP_Error('upv_mc_http', ($j['title'] ?? 'HTTP ' . $code) . (isset($j['detail']) ? ': ' . $j['detail'] : ''), ['status' => $code]);
    return is_array($j) ? $j : [];
}

/** Adds or updates a subscriber. Returns 'pending', 'subscribed', an error message, or '' when Mailchimp is not set up. */
function upv_mc_subscribe(string $email, string $name, string $lang): string {
    $list = trim((string) get_option('upv_mc_list', ''));
    if (upv_mc_key() === '' || $list === '') return '';
    $lang = in_array($lang, ['sk', 'en', 'cs', 'uk', 'de'], true) ? $lang : 'sk';
    $hash = md5(strtolower($email));
    $double = get_option('upv_mc_double', '1') !== '0';
    $parts = preg_split('/\s+/', trim($name), 2);
    $body = ['email_address' => $email, 'status_if_new' => $double ? 'pending' : 'subscribed', 'language' => $lang,
        'merge_fields' => array_filter(['FNAME' => $parts[0] ?? '', 'LNAME' => $parts[1] ?? ''], fn($v) => $v !== '')];
    if (!$body['merge_fields']) unset($body['merge_fields']);
    $res = upv_mc_api('PUT', '/lists/' . rawurlencode($list) . '/members/' . $hash, $body);
    if (is_wp_error($res)) return $res->get_error_message();
    $tag = ['sk' => 'SK', 'en' => 'EN', 'cs' => 'CZ', 'uk' => 'UA', 'de' => 'DE'][$lang];
    upv_mc_api('POST', '/lists/' . rawurlencode($list) . '/members/' . $hash . '/tags', ['tags' => [['name' => 'web', 'status' => 'active'], ['name' => 'web-' . $tag, 'status' => 'active']]]);
    return (string) ($res['status'] ?? 'ok');
}

/**
 * Keeps an enquiry contact in the audience with the tags "web", "web-<LANG>" and the form it came from.
 * $optin = the visitor ticked the newsletter box: the contact is subscribed (double opt-in by default). Otherwise a new contact is
 * stored as "transactional" (non-subscribed) and an existing one keeps its status, so nobody receives campaigns without consent.
 * Returns the Mailchimp status, an error message, or '' when Mailchimp is not set up.
 */
function upv_mc_lead(string $email, string $name, string $lang, string $source, bool $optin): string {
    $list = trim((string) get_option('upv_mc_list', ''));
    if (upv_mc_key() === '' || $list === '') return '';
    $lang = in_array($lang, ['sk', 'en', 'cs', 'uk', 'de'], true) ? $lang : 'sk';
    $hash = md5(strtolower($email));
    $want = get_option('upv_mc_double', '1') !== '0' ? 'pending' : 'subscribed';
    $parts = preg_split('/\s+/', trim($name), 2);
    $body = ['email_address' => $email, 'status_if_new' => $optin ? $want : 'transactional', 'language' => $lang,
        'merge_fields' => array_filter(['FNAME' => $parts[0] ?? '', 'LNAME' => $parts[1] ?? ''], fn($v) => $v !== '')];
    if (!$body['merge_fields']) unset($body['merge_fields']);
    $path = '/lists/' . rawurlencode($list) . '/members/' . $hash;
    $res = upv_mc_api('PUT', $path, $body);
    if (is_wp_error($res)) return $res->get_error_message();
    $status = (string) ($res['status'] ?? 'ok');
    // A contact stored earlier without consent who now asks for the tips gets the confirmation e-mail.
    if ($optin && $status === 'transactional') { $r2 = upv_mc_api('PATCH', $path, ['status' => $want]); if (!is_wp_error($r2)) $status = (string) ($r2['status'] ?? $want); }
    $tag = ['sk' => 'SK', 'en' => 'EN', 'cs' => 'CZ', 'uk' => 'UA', 'de' => 'DE'][$lang];
    $tags = [['name' => 'web', 'status' => 'active'], ['name' => 'web-' . $tag, 'status' => 'active'], ['name' => $source, 'status' => 'active']];
    upv_mc_api('POST', $path . '/tags', ['tags' => $tags]);
    return $status . ' (' . $source . ')';
}

/* Settings: key, audience (picked from the account's audiences once the key works) and double opt-in. */
add_action('admin_init', function () {
    register_setting('upv_settings', 'upv_mc_key', ['sanitize_callback' => 'sanitize_text_field']);
    register_setting('upv_settings', 'upv_mc_list', ['sanitize_callback' => 'sanitize_text_field']);
    register_setting('upv_settings', 'upv_mc_double', ['sanitize_callback' => fn($v) => $v === '1' ? '1' : '0']);
});
add_action('upv_settings_extra', function () {
    $key = upv_mc_key();
    $list = (string) get_option('upv_mc_list', '');
    echo '<h2>Mailchimp (newsletter „Marketingové tipy“ a kontakty z dopytov)</h2><p>Kontakty z dopytových formulárov sa do publika ukladajú so štítkom formulára. Bez zaškrtnutého odberu tipov sú uložené ako neprihlásené (transactional), kampane im Mailchimp neposiela.</p><table class="form-table" role="presentation">';
    echo '<tr><th scope="row"><label for="upv_mc_key">Mailchimp API kľúč</label></th><td><input type="password" class="regular-text" id="upv_mc_key" name="upv_mc_key" value="' . esc_attr($key) . '" autocomplete="off">'
        . '<p class="description">Mailchimp > Profil > Extras > API keys > Create A Key. Kľúč končí napr. „-us21“.</p></td></tr>';
    $opts = '';
    if ($key !== '') {
        $r = upv_mc_api('GET', '/lists?count=100&fields=lists.id,lists.name,lists.stats.member_count');
        if (is_wp_error($r)) echo '<tr><th></th><td><p style="color:#b32d2e">' . esc_html($r->get_error_message()) . '</p></td></tr>';
        else foreach ((array) ($r['lists'] ?? []) as $l) $opts .= '<option value="' . esc_attr($l['id']) . '"' . selected($list, $l['id'], false) . '>' . esc_html($l['name'] . ' (' . (int) ($l['stats']['member_count'] ?? 0) . ' kontaktov)') . '</option>';
    }
    echo '<tr><th scope="row"><label for="upv_mc_list">Publikum (audience)</label></th><td>'
        . ($opts !== '' ? '<select id="upv_mc_list" name="upv_mc_list"><option value="">– vyberte –</option>' . $opts . '</select>' : '<input type="text" class="regular-text" id="upv_mc_list" name="upv_mc_list" value="' . esc_attr($list) . '"><p class="description">Po uložení API kľúča sa tu zobrazí zoznam publík.</p>')
        . '</td></tr>';
    echo '<tr><th scope="row">Potvrdenie e-mailom (double opt-in)</th><td><input type="hidden" name="upv_mc_double" value="0"><label><input type="checkbox" name="upv_mc_double" value="1"' . checked(get_option('upv_mc_double', '1') !== '0', true, false) . '> Nový odberateľ dostane od Mailchimpu potvrdzovací e-mail (odporúčané kvôli GDPR).</label></td></tr>';
    echo '</table>';
});
