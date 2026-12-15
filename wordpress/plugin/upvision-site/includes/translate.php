<?php
/*
 * Translations through WPML (admin only).
 *   POST /upv/v1/wpml-setup                -> our post types and taxonomies become translatable; untagged content is marked Slovak
 *   GET  /upv/v1/translate?type=page       -> SK items of a type with their translation ids
 *   POST /upv/v1/translate {source, lang, title, slug, ...} -> creates or updates the translation of one item
 *        optional: status, excerpt, content (HTML), blocks (import format), elementor (array), page_settings, meta {key: value},
 *                  seo {title, desc, focuskw}, terms {taxonomy: [source term ids]}
 *   POST /upv/v1/translate-term {source, taxonomy, lang, name, slug, description}
 */
if (!defined('ABSPATH')) exit;

const UPV_TR_TYPES = ['page', 'post', 'upv_referencia', 'upv_video', 'upv_kariera', 'elementor-hf'];
const UPV_TR_TAX = ['category', 'post_tag'];

/** WPML's stored code for a short code: 'en' may be kept as 'en-us'. */
function upv_wpml_code(string $lang): string {
    $all = (array) apply_filters('wpml_active_languages', null, 'skip_missing=0');
    if (isset($all[$lang])) return $lang;
    foreach (array_keys($all) as $c) if (str_starts_with($c, $lang . '-')) return $c;
    return $lang;
}

function upv_tr_lookup(int $id, string $type, string $lang): int {
    return (int) apply_filters('wpml_object_id', $id, $type, false, $lang);
}

function upv_tr_trid(int $id, string $elType): int {
    return (int) apply_filters('wpml_element_trid', null, $id, $elType);
}

/** Files that still point to Lovable are swapped for the copies already in the media library. */
function upv_tr_local_media(string $s): string {
    if (strpos($s, 'lovable.app') === false) return $s;
    $plain = str_replace('\\/', '/', $s);
    preg_match_all('#https://upvisionnew\.lovable\.app/__l5e/[^"\'\s)\\\\<>]+#', $plain, $m);
    foreach (array_unique($m[0]) as $u) {
        $id = function_exists('upv_media_by_source') ? upv_media_by_source($u) : 0;
        if (!$id) continue;
        $new = wp_get_attachment_url($id);
        $s = str_replace([$u, str_replace('/', '\\/', $u)], [$new, str_replace('/', '\\/', $new)], $s);
    }
    return $s;
}

add_action('rest_api_init', function () {
    $perm = fn() => current_user_can('manage_options');

    register_rest_route('upv/v1', '/wpml-setup', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function () {
        global $sitepress, $wpdb;
        if (!$sitepress) return new WP_Error('no_wpml', 'WPML is not active', ['status' => 400]);
        $def = $sitepress->get_default_language();
        $cp = (array) $sitepress->get_setting('custom_posts_sync_option', []);
        foreach (UPV_TR_TYPES as $t) $cp[$t] = 1;
        foreach (['upv_kariera', 'upv_video'] as $t) $cp[$t] = 2;  // shown in Slovak until translated (job ads, video cards)
        $sitepress->set_setting('custom_posts_sync_option', $cp);
        $tx = (array) $sitepress->get_setting('taxonomies_sync_option', []);
        foreach (UPV_TR_TAX as $t) $tx[$t] = 1;
        $sitepress->set_setting('taxonomies_sync_option', $tx);
        // Translated URL bases: /en/reference/<slug>/, /en/job/<slug>/
        $st = (array) $sitepress->get_setting('posts_slug_translation', []);
        $st['on'] = 1;
        $slugs = ['upv_referencia' => ['referencia', ['en' => 'reference', 'cs' => 'reference', 'uk' => 'keis', 'de' => 'referenz']],
                  'upv_kariera' => ['pracovna-pozicia', ['en' => 'job', 'cs' => 'pracovni-pozice', 'uk' => 'vakansiia', 'de' => 'stellenangebot']]];
        foreach ($slugs as $t => $_) $st['types'][$t] = 1;
        $sitepress->set_setting('posts_slug_translation', $st);
        $sitepress->save_settings();
        $slugRes = [];
        if (function_exists('icl_register_string') && function_exists('icl_add_string_translation')) {
            $active = array_keys((array) apply_filters('wpml_active_languages', [], 'skip_missing=0'));
            foreach ($slugs as $t => [$skSlug, $tr]) {
                $sid = icl_register_string('WordPress', 'URL slug: ' . $t, $skSlug, false, $def);
                if (!$sid) continue;
                foreach ($tr as $l => $slug) {
                    $code = upv_wpml_code($l);
                    if (in_array($code, $active, true)) $slugRes[$t][$l] = icl_add_string_translation($sid, $code, $slug, 10);
                }
            }
        }
        flush_rewrite_rules(false);
        $marked = [];
        foreach (UPV_TR_TYPES as $t) {
            $ids = $wpdb->get_col($wpdb->prepare(
                "SELECT p.ID FROM {$wpdb->posts} p LEFT JOIN {$wpdb->prefix}icl_translations t ON t.element_id = p.ID AND t.element_type = %s
                 WHERE p.post_type = %s AND p.post_status NOT IN ('auto-draft','inherit') AND t.translation_id IS NULL", 'post_' . $t, $t));
            foreach ($ids as $id) do_action('wpml_set_element_language_details', ['element_id' => (int) $id, 'element_type' => 'post_' . $t, 'trid' => false, 'language_code' => $def]);
            $marked[$t] = count($ids);
        }
        foreach (UPV_TR_TAX as $tax) {
            $ids = $wpdb->get_col($wpdb->prepare(
                "SELECT tt.term_taxonomy_id FROM {$wpdb->term_taxonomy} tt LEFT JOIN {$wpdb->prefix}icl_translations t ON t.element_id = tt.term_taxonomy_id AND t.element_type = %s
                 WHERE tt.taxonomy = %s AND t.translation_id IS NULL", 'tax_' . $tax, $tax));
            foreach ($ids as $id) do_action('wpml_set_element_language_details', ['element_id' => (int) $id, 'element_type' => 'tax_' . $tax, 'trid' => false, 'language_code' => $def]);
            $marked['tax_' . $tax] = count($ids);
        }
        return ['slugs' => $slugRes, 'default' => $def, 'languages' => array_keys((array) apply_filters('wpml_active_languages', [], 'skip_missing=0')), 'marked' => $marked];
    }]);

    /* {id, lang}: fix the language of one post (a page created over REST takes the admin's WPML language). */
    register_rest_route('upv/v1', '/set-lang', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $id = (int) $r->get_param('id');
        $p = get_post($id);
        if (!$p) return new WP_Error('upv_id', 'No post', ['status' => 404]);
        $lang = upv_wpml_code(sanitize_key((string) $r->get_param('lang')));
        do_action('wpml_set_element_language_details', ['element_id' => $id, 'element_type' => 'post_' . $p->post_type, 'trid' => false, 'language_code' => $lang, 'source_language_code' => null]);
        return ['id' => $id, 'lang' => apply_filters('wpml_element_language_code', null, ['element_id' => $id, 'element_type' => 'post_' . $p->post_type])];
    }]);

    /* {add: ['cs','uk','de']} activates WPML languages (directories /cs/ …); {live: ['sk','en']} sets what visitors can switch to. */
    register_rest_route('upv/v1', '/languages', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        global $sitepress;
        if (!$sitepress) return new WP_Error('no_wpml', 'WPML is not active', ['status' => 400]);
        $out = [];
        $add = array_map('sanitize_key', (array) $r->get_param('add'));
        if ($add && method_exists($sitepress, 'set_active_languages')) {
            $cur = array_keys((array) $sitepress->get_active_languages());
            $codes = array_values(array_unique(array_merge($cur, $add)));
            $out['activated'] = $sitepress->set_active_languages($codes);
            $order = (array) $sitepress->get_setting('languages_order', []);
            foreach ($codes as $c) if (!in_array($c, $order, true)) $order[] = $c;
            $sitepress->set_setting('languages_order', $order);
            $sitepress->save_settings();
            if (function_exists('icl_cache_clear')) icl_cache_clear();
        }
        if ($r->get_param('live') !== null) update_option('upv_live_langs', array_values(array_map('sanitize_key', (array) $r->get_param('live'))));
        $out['active'] = array_keys((array) $sitepress->get_active_languages(true));
        $out['live'] = upv_live_langs();
        return $out;
    }]);

    register_rest_route('upv/v1', '/translate', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $type = sanitize_key($r->get_param('type') ?: 'page');
        $lang = upv_wpml_code(sanitize_key($r->get_param('lang') ?: 'en'));
        $def = apply_filters('wpml_default_language', 'sk');
        do_action('wpml_switch_language', $def);
        $ids = get_posts(['post_type' => $type, 'post_status' => ['publish', 'draft', 'private'], 'numberposts' => -1, 'fields' => 'ids', 'suppress_filters' => false]);
        do_action('wpml_switch_language', null);
        $out = [];
        foreach ($ids as $id) {
            $tr = upv_tr_lookup($id, $type, $lang);
            $out[] = ['id' => $id, 'slug' => get_post_field('post_name', $id), 'parent' => (int) get_post_field('post_parent', $id), 'path' => wp_make_link_relative(get_permalink($id)), $lang => $tr ?: null, $lang . '_path' => $tr ? wp_make_link_relative(get_permalink($tr)) : null];
        }
        return $out;
    }]);

    register_rest_route('upv/v1', '/translate', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => 'upv_translate_item']);

    register_rest_route('upv/v1', '/translate-term', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $src = (int) $r->get_param('source');
        $tax = sanitize_key($r->get_param('taxonomy') ?: 'category');
        $lang = upv_wpml_code(sanitize_key($r->get_param('lang') ?: 'en'));
        $term = get_term($src, $tax);
        if (!$term || is_wp_error($term)) return new WP_Error('bad_source', 'Unknown term', ['status' => 400]);
        $args = ['slug' => sanitize_title($r->get_param('slug') ?: $r->get_param('name')), 'description' => (string) $r->get_param('description')];
        $existing = (int) apply_filters('wpml_object_id', $src, $tax, false, $lang);
        do_action('wpml_switch_language', $lang);
        if ($existing && $existing !== $src) {
            $res = wp_update_term($existing, $tax, $args + ['name' => (string) $r->get_param('name')]);
        } else {
            $res = wp_insert_term((string) $r->get_param('name'), $tax, $args);
        }
        do_action('wpml_switch_language', null);
        if (is_wp_error($res)) return $res;
        $tt = (int) $res['term_taxonomy_id'];
        $trid = upv_tr_trid((int) $term->term_taxonomy_id, 'tax_' . $tax);
        do_action('wpml_set_element_language_details', ['element_id' => $tt, 'element_type' => 'tax_' . $tax, 'trid' => $trid, 'language_code' => $lang, 'source_language_code' => apply_filters('wpml_default_language', 'sk')]);
        return ['id' => (int) $res['term_id'], 'link' => get_term_link((int) $res['term_id'], $tax)];
    }]);
});

function upv_translate_item(WP_REST_Request $r) {
    @set_time_limit(120);
    $src = (int) $r->get_param('source');
    $lang = upv_wpml_code(sanitize_key($r->get_param('lang') ?: 'en'));
    $sp = get_post($src);
    if (!$sp) return new WP_Error('bad_source', 'Unknown source post', ['status' => 400]);
    $type = $sp->post_type;
    $def = apply_filters('wpml_default_language', 'sk');
    $existing = upv_tr_lookup($src, $type, $lang);
    if ($existing === $src) $existing = 0;

    $parent = 0;
    if ($sp->post_parent) {
        $parent = upv_tr_lookup((int) $sp->post_parent, $type, $lang);
        if (!$parent) return new WP_Error('no_parent', 'Translate the parent page first', ['status' => 400, 'parent' => $sp->post_parent]);
    }
    $arr = [
        'post_type' => $type,
        'post_title' => (string) $r->get_param('title'),
        'post_name' => sanitize_title($r->get_param('slug') ?: $r->get_param('title')),
        'post_status' => $r->get_param('status') ?: $sp->post_status,
        'post_parent' => $parent,
        'menu_order' => $sp->menu_order,
        'post_author' => $sp->post_author,
        'comment_status' => $sp->comment_status,
        'post_date' => $sp->post_date,
        'post_date_gmt' => $sp->post_date_gmt,
    ];
    if ($r->get_param('excerpt') !== null) $arr['post_excerpt'] = (string) $r->get_param('excerpt');
    $content = $r->get_param('content');
    if ($content === null && is_array($r->get_param('blocks'))) $content = upv_blocks_to_html($r->get_param('blocks'), $existing ?: 0);
    if ($content !== null) $arr['post_content'] = upv_tr_local_media((string) $content);
    elseif (!$existing) $arr['post_content'] = $sp->post_content;

    do_action('wpml_switch_language', $lang);
    if ($existing) { $arr['ID'] = $existing; $id = wp_update_post(wp_slash($arr), true); }
    else $id = wp_insert_post(wp_slash($arr), true);
    do_action('wpml_switch_language', null);
    if (is_wp_error($id)) return $id;

    $elType = 'post_' . $type;
    do_action('wpml_set_element_language_details', ['element_id' => $id, 'element_type' => $elType, 'trid' => upv_tr_trid($src, $elType), 'language_code' => $lang, 'source_language_code' => $def]);

    // Copy what makes the page look the same (template, thumbnail, Elementor settings, our own fields), then apply what was sent.
    if (!$existing) {
        foreach (get_post_meta($src) as $k => $vals) {
            if (preg_match('/^(_yoast_wpseo_|_edit_|_wp_old_|_elementor_css|_elementor_element_cache|_elementor_page_assets|_wpml|_icl)/', $k)) continue;
            foreach ($vals as $v) add_post_meta($id, $k, wp_slash(maybe_unserialize($v)));
        }
    }
    $el = $r->get_param('elementor');
    if (is_array($el)) {
        $json = upv_tr_local_media(wp_json_encode($el, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
        update_post_meta($id, '_elementor_data', wp_slash($json));
        update_post_meta($id, '_upv_el_data', wp_slash($json));  // WPML's page builder sync may rewrite _elementor_data from the source; ours wins (see below)
        update_post_meta($id, '_elementor_edit_mode', 'builder');
        if (is_array($r->get_param('page_settings'))) update_post_meta($id, '_elementor_page_settings', $r->get_param('page_settings'));
        delete_post_meta($id, '_elementor_css');
        delete_post_meta($id, '_elementor_element_cache');
    }
    foreach ((array) $r->get_param('meta') as $k => $v) update_post_meta($id, sanitize_key($k), is_string($v) ? wp_slash($v) : $v);
    $seo = (array) $r->get_param('seo');
    if (isset($seo['title'])) update_post_meta($id, '_yoast_wpseo_title', wp_slash($seo['title']));
    if (isset($seo['desc'])) update_post_meta($id, '_yoast_wpseo_metadesc', wp_slash($seo['desc']));
    if (isset($seo['focuskw'])) update_post_meta($id, '_yoast_wpseo_focuskw', wp_slash($seo['focuskw']));
    foreach (get_object_taxonomies($type) as $tax) {  // shared (untranslated) taxonomies such as the reference filters keep the source terms
        if (apply_filters('wpml_is_translated_taxonomy', false, $tax)) continue;
        $t = wp_get_object_terms($src, $tax, ['fields' => 'ids']);
        if (!is_wp_error($t)) wp_set_object_terms($id, $t, $tax);
    }
    foreach ((array) $r->get_param('terms') as $tax => $srcTerms) {
        $ids = array_values(array_filter(array_map(fn($t) => (int) apply_filters('wpml_object_id', (int) $t, $tax, false, $lang), (array) $srcTerms)));
        if ($ids) wp_set_object_terms($id, $ids, $tax);
    }
    if (class_exists('\Elementor\Plugin')) \Elementor\Plugin::$instance->files_manager->clear_cache();
    if (function_exists('upv_cache_purge')) upv_cache_purge();
    clean_post_cache($id);
    return ['id' => $id, 'created' => !$existing, 'link' => get_permalink($id)];
}

/* Language links for the current page: hreflang in <head> and the header switcher (SK/EN; languages without a site yet are hidden). */
function upv_lang_urls(): array {
    $out = [];
    foreach ((array) apply_filters('wpml_active_languages', null, 'skip_missing=1') as $code => $l) {
        $c = strtok((string) $code, '-_');
        if (!empty($l['url']) && (in_array($c, upv_live_langs(), true) || $c === upv_lang())) $out[$c] = $l['url'];
    }
    return $out;
}
add_filter('wpml_hreflangs', '__return_empty_array');
add_action('wp_head', function () {
    if (is_admin() || is_404() || is_search()) return;
    $urls = upv_lang_urls();
    if (count($urls) < 2) return;
    foreach ($urls as $code => $u) echo '<link rel="alternate" hreflang="' . esc_attr(upv_hreflang($code)) . '" href="' . esc_url($u) . '">' . "\n";
    $def = strtok((string) apply_filters('wpml_default_language', 'sk'), '-_');
    if (isset($urls[$def])) echo '<link rel="alternate" hreflang="x-default" href="' . esc_url($urls[$def]) . '">' . "\n";
}, 2);
add_action('wp_footer', function () {
    if (is_admin()) return;
    $all = (array) apply_filters('wpml_active_languages', null, 'skip_missing=0');
    if (!$all) return;
    $urls = [];
    foreach ($all as $code => $l) {
        $c = strtok((string) $code, '-_');
        if (in_array($c, upv_live_langs(), true) || $c === upv_lang()) $urls[upv_lang_label($c)] = $l['url'] ?? '';
    }
    $cur = upv_lang_label(upv_lang());
    ?><script>(function(){var u=<?php echo wp_json_encode($urls, JSON_UNESCAPED_SLASHES); ?>,c=<?php echo wp_json_encode($cur); ?>;
document.querySelectorAll('.upvh [data-lang]').forEach(function(el){var l=el.getAttribute('data-lang');if(!u[l]){(el.tagName==='A'?el:el).style.display='none';return}
 if(el.tagName==='A'){el.setAttribute('href',u[l]);el.setAttribute('hreflang',l.toLowerCase());var ck=el.querySelector('.lucide-check');if(l===c&&!ck){var s=document.querySelector('.upvh-lm .lucide-check');if(s)el.appendChild(s.cloneNode(true))}else if(l!==c&&ck)ck.remove()}
 else{el.setAttribute('aria-pressed',l===c?'true':'false');el.addEventListener('click',function(){if(l!==c)location.href=u[l]})}});
var r=document.querySelector('.upvh-lrow');if(r)r.style.gridTemplateColumns='repeat('+Object.keys(u).length+',1fr)';
document.querySelectorAll('.upvh-lang>button').forEach(function(b){b.firstChild.nodeValue=c;b.setAttribute('aria-label',({SK:'Jazyk: ',CZ:'Jazyk: ',DE:'Sprache: ',UA:'Мова: '}[c]||'Language: ')+c)});})();</script><?php
}, 99);

/* Our translated layouts are kept in _upv_el_data. WPML regenerates _elementor_data of translations from the Slovak
   original whenever it syncs, so Elementor reads ours instead; saving in the Elementor editor updates ours too. */
add_filter('get_post_metadata', function ($v, $id, $key, $single) {
    if ($key !== '_elementor_data' || !$id) return $v;
    $own = get_post_meta($id, '_upv_el_data', true);
    if ($own === '' || $own === null) return $v;
    return $single ? [$own] : [$own];
}, 5, 4);
add_action('elementor/document/after_save', function ($doc) {
    global $wpdb;
    $id = (int) $doc->get_main_id();
    if (!$id || get_post_meta($id, '_upv_el_data', true) === '') return;
    $raw = $wpdb->get_var($wpdb->prepare("SELECT meta_value FROM {$wpdb->postmeta} WHERE post_id = %d AND meta_key = '_elementor_data' ORDER BY meta_id DESC LIMIT 1", $id));
    if ($raw) update_post_meta($id, '_upv_el_data', wp_slash($raw));
});

/* Translated layouts come from our generator, so their gallery items carry image URLs but no attachment ids.
   With no ids, WordPress' gallery falls back to every image attached to the page (that is how the Google Partner
   logo got into the client logo band). Resolve each item to its attachment by URL and drop the ones not found. */
add_action('elementor/frontend/widget/before_render', function ($w) {
    if ($w->get_name() !== 'image-gallery') return;
    $items = $w->get_settings('wp_gallery');
    if (!is_array($items) || !$items) return;
    $out = []; $changed = false;
    foreach ($items as $it) {
        if (!empty($it['id'])) { $out[] = $it; continue; }
        $changed = true;
        $url = (string) ($it['url'] ?? '');
        if ($url === '') continue;
        $id = attachment_url_to_postid($url);
        if (!$id) {
            $ids = get_posts(['post_type' => 'attachment', 'post_status' => 'any', 'fields' => 'ids', 'numberposts' => 1, 'meta_key' => '_upv_source', 'meta_value' => $url]);
            $id = $ids ? (int) $ids[0] : 0;
        }
        if (!$id) {  // same file name as an image already in the media library (Elementor import suffixes like -19)
            global $wpdb;
            $base = pathinfo(wp_parse_url($url, PHP_URL_PATH), PATHINFO_FILENAME);
            $id = (int) $wpdb->get_var($wpdb->prepare("SELECT ID FROM {$wpdb->posts} WHERE post_type='attachment' AND (post_name=%s OR post_name LIKE %s) ORDER BY ID ASC LIMIT 1", $base, $wpdb->esc_like($base) . '-%'));
        }
        if ($id) $out[] = ['id' => $id, 'url' => wp_get_attachment_url($id)];
    }
    if ($changed) $w->set_settings('wp_gallery', $out);
});

/* Read or replace one page's Elementor layout without opening the editor (small content fixes across languages).
   The previous layout is kept in _upv_el_backup so a change can be taken back. */
add_action('rest_api_init', function () {
    $perm = fn() => current_user_can('manage_options');
    register_rest_route('upv/v1', '/layout', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $id = (int) $r->get_param('id');
        if (!$id || !get_post($id)) return new WP_Error('upv_no_post', 'No such post', ['status' => 404]);
        $raw = get_post_meta($id, '_elementor_data', true);
        return ['id' => $id, 'own' => get_post_meta($id, '_upv_el_data', true) !== '', 'elementor' => is_array($raw) ? $raw : json_decode((string) $raw, true)];
    }]);
    register_rest_route('upv/v1', '/layout', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $id = (int) $r->get_param('id');
        $el = $r->get_param('elementor');
        if (!$id || !get_post($id) || !is_array($el) || !$el) return new WP_Error('upv_bad', 'id and elementor are required', ['status' => 400]);
        $own = get_post_meta($id, '_upv_el_data', true) !== '';
        $old = get_post_meta($id, '_elementor_data', true);
        if (is_string($old) && $old !== '') update_post_meta($id, '_upv_el_backup', wp_slash($old));
        $json = wp_json_encode($el, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        update_post_meta($id, '_elementor_data', wp_slash($json));
        if ($own) update_post_meta($id, '_upv_el_data', wp_slash($json));
        if (get_post_meta($id, '_elementor_edit_mode', true) !== 'builder') { // a page created through REST becomes an Elementor page
            update_post_meta($id, '_elementor_edit_mode', 'builder');
            update_post_meta($id, '_elementor_template_type', 'wp-page');
            update_post_meta($id, '_wp_page_template', 'elementor_header_footer');
            update_post_meta($id, '_elementor_page_settings', ['hide_title' => 'yes', 'background_background' => 'classic', 'background_color' => '#F9F9F9']);
            if (defined('ELEMENTOR_VERSION')) update_post_meta($id, '_elementor_version', ELEMENTOR_VERSION);
        }
        delete_post_meta($id, '_elementor_css');
        delete_post_meta($id, '_elementor_element_cache');
        if (class_exists('\Elementor\Plugin')) \Elementor\Plugin::$instance->files_manager->clear_cache();
        if (function_exists('upv_cache_purge')) upv_cache_purge();
        return ['id' => $id, 'own' => $own, 'bytes' => strlen($json)];
    }]);
});
