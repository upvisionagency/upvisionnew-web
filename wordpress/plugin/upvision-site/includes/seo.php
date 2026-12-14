<?php
/** SEO helpers working alongside Yoast SEO (free): page titles/descriptions, organization schema, author, llms.txt. */
if (!defined('ABSPATH')) exit;

const UPV_ORG_DESC = 'UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e‑shopy, robíme SEO a nasadzujeme AI riešenia. Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém.';
const UPV_SAME_AS = [
    'https://www.facebook.com/upvision.sk.digital.Agency',
    'https://www.instagram.com/upvision.sk/',
    'https://www.linkedin.com/in/majekjan/',
    'https://clutch.co/profile/upvision',
];

/** Finds a page, article, reference or job ad by its address on the site. */
function upv_post_by_path(string $path): ?WP_Post {
    $path = trim($path, '/');
    if ($path === '') return get_post((int) get_option('page_on_front')) ?: null;
    foreach (['referencia/' => 'upv_referencia', 'pracovna-pozicia/' => 'upv_kariera'] as $prefix => $type) {
        if (str_starts_with($path, $prefix)) return get_page_by_path(substr($path, strlen($prefix)), OBJECT, $type) ?: null;
    }
    $page = get_page_by_path($path);
    if ($page) return $page;
    if (!str_contains($path, '/')) return get_page_by_path($path, OBJECT, 'post') ?: null;
    return null;
}
add_action('rest_api_init', function () {
    $admin = fn() => current_user_can('manage_options');
    /* POST /upv/v1/seo {items:[{path,title,desc}], overwrite?}: fills the Yoast fields of pages, which stay editable in wp-admin. */
    register_rest_route('upv/v1', '/seo', ['methods' => 'POST', 'permission_callback' => $admin, 'callback' => function (WP_REST_Request $r) {
        $done = [];
        foreach ((array) $r->get_param('items') as $it) {
            $path = trim((string) ($it['path'] ?? ''), '/');
            $post = upv_post_by_path($path);
            if (!$post) { $done[] = ['path' => $path, 'error' => 'not found']; continue; }
            foreach (['_yoast_wpseo_title' => 'title', '_yoast_wpseo_metadesc' => 'desc', '_yoast_wpseo_focuskw' => 'kw'] as $key => $field) {
                if (empty($it[$field])) continue;
                if (!$r->get_param('overwrite') && get_post_meta($post->ID, $key, true) !== '') continue;
                update_post_meta($post->ID, $key, wp_slash(sanitize_text_field($it[$field])));
            }
            clean_post_cache($post->ID);
            do_action('wp_insert_post', $post->ID, get_post($post->ID), true); // Yoast rebuilds its stored copy (indexable) on this hook
            $done[] = ['path' => $path, 'id' => $post->ID];
        }
        return $done;
    }]);
    /* POST /upv/v1/seo-setup {logo_id?, og_image_id?}: site-wide Yoast settings. */
    register_rest_route('upv/v1', '/seo-setup', ['methods' => 'POST', 'permission_callback' => $admin, 'callback' => function (WP_REST_Request $r) {
        if (!defined('WPSEO_VERSION')) return new WP_Error('upv_yoast', 'Yoast SEO is not active', ['status' => 400]);
        $t = (array) get_option('wpseo_titles', []);
        $t = array_merge($t, [
            'separator' => 'sc-pipe', 'website_name' => 'UPVISION', 'company_or_person' => 'company', 'company_name' => 'UPVISION',
            'title-post' => '%%title%% %%sep%% %%sitename%%', 'metadesc-post' => '%%excerpt%%',
            'title-page' => '%%title%% %%sep%% %%sitename%%',
            'title-upv_referencia' => '%%title%% %%sep%% %%sitename%%', 'metadesc-upv_referencia' => '%%excerpt%%',
            'title-upv_kariera' => '%%title%% %%sep%% %%sitename%%', 'metadesc-upv_kariera' => '%%excerpt%%',
            'disable-author' => true, 'disable-date' => true, 'disable-attachment' => true,
            'noindex-tax-post_tag' => true, 'noindex-tax-post_format' => true, 'breadcrumbs-enable' => false,
        ]);
        $logo = (int) $r->get_param('logo_id');
        if ($logo && wp_attachment_is_image($logo)) { $t['company_logo'] = wp_get_attachment_url($logo); $t['company_logo_id'] = $logo; }
        update_option('wpseo_titles', $t);
        $s = (array) get_option('wpseo_social', []);
        $s = array_merge($s, ['opengraph' => true, 'twitter' => true, 'twitter_card_type' => 'summary_large_image',
            'facebook_site' => UPV_SAME_AS[0], 'other_social_urls' => array_slice(UPV_SAME_AS, 1)]);
        $og = (int) $r->get_param('og_image_id');
        if ($og && wp_attachment_is_image($og)) { $s['og_default_image'] = wp_get_attachment_url($og); $s['og_default_image_id'] = $og; }
        update_option('wpseo_social', $s);
        return ['titles' => array_intersect_key((array) get_option('wpseo_titles'), array_flip(['separator', 'company_name', 'company_logo', 'title-post', 'metadesc-post', 'metadesc-upv_referencia', 'disable-author'])),
                'social' => array_intersect_key((array) get_option('wpseo_social'), array_flip(['og_default_image', 'other_social_urls', 'facebook_site']))];
    }]);
});

/* Organization: legal name, address and the profiles AI assistants and Google use to recognise the company. */
add_filter('wpseo_schema_organization', function ($data) {
    $data['name'] = 'UPVISION';
    $data['legalName'] = 'upvision.s.r.o.';
    $data['description'] = upv_t(UPV_ORG_DESC);
    $data['foundingDate'] = '2015';
    $data['telephone'] = '+421918995516';
    $data['email'] = 'jan.majek@upvision.sk';
    $data['taxID'] = '2120042111';
    $data['vatID'] = 'SK2120042111';
    $data['founder'] = ['@type' => 'Person', 'name' => 'Ján Májek', 'sameAs' => ['https://www.linkedin.com/in/majekjan/']];
    $data['address'] = ['@type' => 'PostalAddress', 'streetAddress' => 'Hurbanova 40/2941', 'postalCode' => '905 01', 'addressLocality' => 'Senica', 'addressCountry' => 'SK'];
    $data['areaServed'] = array_map(fn($n) => ['@type' => 'Country', 'name' => upv_t($n)], ['Slovensko', 'Česko', 'Chorvátsko']);
    $data['knowsAbout'] = array_map('upv_t', ['Google Ads', 'Meta Ads', 'PPC reklama', 'SEO', 'sociálne siete', 'tvorba webov a e‑shopov', 'video reklamy', 'AI riešenia', 'webová analytika']);
    $data['sameAs'] = array_values(array_unique(array_merge((array) ($data['sameAs'] ?? []), UPV_SAME_AS)));
    return $data;
});

/* Articles are signed by the agency's author, not by the WordPress account that imported them. */
add_filter('wpseo_schema_person', function ($data) {
    if (!is_singular('post')) return $data;
    $data['name'] = UPV_AUTHOR;
    unset($data['image'], $data['sameAs'], $data['url'], $data['description']);
    return $data;
});
add_filter('wpseo_meta_author', fn($a) => is_singular('post') ? UPV_AUTHOR : $a);
add_filter('wpseo_enhanced_slack_data', function ($d) { if (is_singular('post')) $d[__('Written by', 'wordpress-seo')] = UPV_AUTHOR; return $d; });
add_filter('wpseo_opengraph_type', fn($t) => is_singular('upv_referencia') ? 'article' : $t);

/* /llms.txt: a plain map of the site for AI assistants (llmstxt.org). */
add_action('parse_request', function ($wp) {
    $path = trim((string) parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    if ($path !== 'llms.txt') return;
    $line = function (int $id): string {
        $d = trim((string) get_post_meta($id, '_yoast_wpseo_metadesc', true)) ?: trim(wp_strip_all_tags(get_the_excerpt($id)));
        return '- [' . wp_strip_all_tags(get_the_title($id)) . '](' . get_permalink($id) . ')' . ($d ? ': ' . preg_replace('/\s+/u', ' ', $d) : '');
    };
    $out = ["# UPVISION", '', '> ' . upv_t(UPV_ORG_DESC), '',
        upv_t('Obchodné meno: upvision.s.r.o. Kancelária: Hurbanova 40/2941, 905 01 Senica. Telefón: +421 918 995 516. E-mail: jan.majek@upvision.sk. Zakladateľ: Ján Májek. Google Partner, hodnotenie 4,8 z 5 na Clutch.'), ''];
    $groups = ['Služby' => 'sluzby', 'Riešenia' => 'riesenia'];
    foreach ($groups as $label => $slug) {
        $parent = upv_page($slug);
        if (!$parent) continue;
        $out[] = '## ' . upv_t($label); $out[] = ''; $out[] = $line($parent->ID);
        foreach (get_pages(['parent' => $parent->ID, 'sort_column' => 'menu_order,post_title']) as $p) $out[] = $line($p->ID);
        $out[] = '';
    }
    $out[] = '## ' . upv_t('Agentúra'); $out[] = '';
    foreach (['o-nas', 'referencie', 'kontakt', 'tipy', 'tipy/caste-otazky', 'reklamy', 'pre-marketingovych-riaditelov'] as $slug) { $p = upv_page($slug); if ($p) $out[] = $line($p->ID); }
    $out[] = ''; $out[] = '## ' . upv_t('Referencie'); $out[] = '';
    foreach (get_posts(['post_type' => 'upv_referencia', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids']) as $id) $out[] = $line($id);
    $out[] = ''; $out[] = '## ' . upv_t('Najnovšie články'); $out[] = '';
    foreach (get_posts(['numberposts' => 30, 'fields' => 'ids']) as $id) $out[] = $line($id);
    $out[] = ''; $out[] = '## ' . upv_t('Voliteľné'); $out[] = '';
    foreach (['informacna-povinnost-gdpr', 'cookies'] as $slug) { $p = upv_page($slug); if ($p) $out[] = $line($p->ID); }
    status_header(200);
    header('Content-Type: text/plain; charset=utf-8');
    header('Cache-Control: public, max-age=3600');
    echo implode("\n", $out) . "\n";
    exit;
});

/* Pages without a featured image share the default social image instead of the first image found in the layout (a partner logo). */
add_filter('wpseo_frontend_presentation', function ($p) {
    if (!is_page() || has_post_thumbnail()) return $p;
    $s = (array) get_option('wpseo_social', []);
    $id = (int) ($s['og_default_image_id'] ?? 0);
    if (!$id) return $p;
    $src = wp_get_attachment_image_src($id, 'full');
    if (!$src) return $p;
    $p->open_graph_images = [['url' => $src[0], 'width' => $src[1], 'height' => $src[2], 'type' => get_post_mime_type($id), 'id' => $id, 'alt' => 'UPVISION – online marketingová agentúra']];
    $p->twitter_image = $src[0];
    return $p;
});

/* Images without a description get one from their context, so search engines and screen readers know what they show. */
function upv_alt_for(int $post_id): string {
    if (!$post_id) return '';
    $p = get_post($post_id);
    if (!$p) return '';
    if ($p->post_type === 'upv_referencia') return upv_t('Referencia') . ' ' . ((string) get_post_meta($post_id, 'upv_client', true) ?: get_the_title($post_id)) . ' – UPVISION';
    if ($p->post_type === 'post') return wp_strip_all_tags(get_the_title($post_id));
    return ''; // a page title ("Domov") says nothing about the picture
}
/** Description from the file name, for site graphics (client logos, reference photos, badges). */
function upv_alt_from_file(int $att_id): string {
    static $map = null;
    if ($map === null) $map = (array) json_decode((string) file_get_contents(UPV_DIR . 'assets/alt-map.json'), true);
    $stem = pathinfo((string) get_attached_file($att_id), PATHINFO_FILENAME);
    // exact name, then without the "-2" style suffix WordPress adds to repeated uploads
    foreach ([$stem, preg_replace('/-\d+$/', '', $stem)] as $k) if (isset($map[$k])) return (string) $map[$k];
    return '';
}
add_filter('wp_get_attachment_image_attributes', function ($attr, $attachment) {
    if (isset($attr['alt']) && trim($attr['alt']) !== '') return $attr;
    $stored = trim((string) get_post_meta($attachment->ID, '_wp_attachment_image_alt', true));
    $attr['alt'] = $stored !== '' ? $stored : (upv_alt_from_file($attachment->ID) ?: upv_alt_for((int) ($attachment->post_parent ?: get_the_ID())));
    return $attr;
}, 20, 2);
add_filter('the_content', function ($html) {
    if (!is_singular(['post', 'upv_referencia']) || !str_contains($html, '<img')) return $html;
    $alt = esc_attr(upv_alt_for(get_the_ID()));
    return preg_replace_callback('/<img\b[^>]*>/i', function ($m) use ($alt) {
        $tag = $m[0];
        if (preg_match('/\salt="[^"]+"/i', $tag)) return $tag;
        $tag = preg_replace('/\salt=""/i', '', $tag);
        return preg_replace('/^<img\b/i', '<img alt="' . $alt . '"', $tag);
    }, $html);
}, 30);

/* POST /upv/v1/img-alt: stores a description on every image in the media library that has none (editable later in Média). */
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/img-alt', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function () {
        $ids = get_posts(['post_type' => 'attachment', 'post_mime_type' => 'image', 'post_status' => 'inherit', 'numberposts' => -1, 'fields' => 'ids']);
        $set = 0; $cleared = 0;
        $page_titles = array_map('wp_strip_all_tags', wp_list_pluck(get_posts(['post_type' => 'page', 'numberposts' => -1, 'post_status' => 'any']), 'post_title'));
        foreach ($ids as $id) {
            $cur = trim((string) get_post_meta($id, '_wp_attachment_image_alt', true));
            if ($cur !== '' && in_array($cur, $page_titles, true)) { delete_post_meta($id, '_wp_attachment_image_alt'); $cur = ''; $cleared++; }
            $file_alt = upv_alt_from_file($id);
            if ($file_alt !== '' && $cur !== $file_alt) { update_post_meta($id, '_wp_attachment_image_alt', $file_alt); $set++; continue; }
            if ($cur !== '') continue;
            $parent = (int) wp_get_post_parent_id($id);
            if (!$parent) {
                // featured image of some post?
                global $wpdb;
                $parent = (int) $wpdb->get_var($wpdb->prepare("SELECT post_id FROM {$wpdb->postmeta} WHERE meta_key='_thumbnail_id' AND meta_value=%d LIMIT 1", $id));
            }
            $alt = upv_alt_for($parent);
            if ($alt === '') continue;
            update_post_meta($id, '_wp_attachment_image_alt', $alt);
            $set++;
        }
        return ['images' => count($ids), 'alt_set' => $set, 'cleared' => $cleared];
    }]);
});

/* Header/footer templates are not pages: keep them out of the sitemap and out of Google. */
add_filter('wpseo_sitemap_exclude_post_type', fn($ex, $type) => in_array($type, ['elementor-hf', 'elementor_library'], true) ? true : $ex, 10, 2);
add_filter('wpseo_robots', fn($r) => is_singular(['elementor-hf', 'elementor_library']) ? 'noindex, nofollow' : $r);

/* Category archives: a real description instead of none. */
add_filter('wpseo_metadesc', function ($d) {
    if ($d || !is_category()) return $d;
    $c = single_cat_title('', false);
    $byLang = ['en' => 'Articles on %s: tips, guides and hands-on experience in online marketing from the UPVISION agency.',
        'cs' => 'Články na téma %s: tipy, návody a zkušenosti z online marketingu od agentury UPVISION.',
        'uk' => 'Статті на тему %s: поради, інструкції та практичний досвід в онлайн-маркетингу від агенції UPVISION.',
        'de' => 'Artikel zum Thema %s: Tipps, Anleitungen und Praxiswissen aus dem Online-Marketing von der Agentur UPVISION.'];
    if (isset($byLang[upv_lang()])) return sprintf($byLang[upv_lang()], $c);
    return 'Články o téme ' . $c . ': tipy, návody a skúsenosti z online marketingu od agentúry UPVISION.';
});

/* Posts without their own meta description: a clean summary of at most 155 characters that ends on a sentence or a word, not a cut "...". */
function upv_auto_desc(int $id): string {
    $t = (string) get_post_field('post_excerpt', $id);
    if (trim($t) === '') $t = (string) get_post_field('post_content', $id);
    $t = trim(preg_replace('/\s+/u', ' ', html_entity_decode(wp_strip_all_tags(strip_shortcodes($t)), ENT_QUOTES, 'UTF-8')));
    if (mb_strlen($t) <= 155) return $t;
    $cut = mb_substr($t, 0, 155);
    if (preg_match('/^(.{70,155}[.!?])(\s|$)/us', $cut . ' ', $m)) return trim($m[1]);
    $cut = mb_substr($cut, 0, (int) mb_strrpos($cut, ' '));
    return rtrim($cut, " ,;:–-") . '…';
}
$upv_desc_filter = function ($d) {
    if (!is_singular() || is_front_page()) return $d;
    $id = get_queried_object_id();
    if (trim((string) get_post_meta($id, '_yoast_wpseo_metadesc', true)) !== '') return $d;
    return upv_auto_desc($id) ?: $d;
};
add_filter('wpseo_metadesc', $upv_desc_filter, 20);
add_filter('wpseo_opengraph_desc', $upv_desc_filter, 20);
add_filter('wpseo_twitter_description', $upv_desc_filter, 20);

/* Article text from the old site jumps heading levels (H1 > H3, H1 inside the text). Shown in order, starting at H2, with no level skipped. */
add_filter('the_content', function ($html) {
    if (!is_singular(['post', 'upv_referencia', 'upv_kariera']) || is_admin() || stripos($html, '<h') === false) return $html;
    $prev = 1;
    return preg_replace_callback('#<(/?)h([1-6])(\b[^>]*)>#i', function ($m) use (&$prev) {
        static $open = [];
        if ($m[1] === '/') { $lvl = array_pop($open) ?: (int) $m[2]; return '</h' . $lvl . '>'; }
        $lvl = max(2, min((int) $m[2], $prev + 1));
        $prev = $lvl; $open[] = $lvl;
        return '<h' . $lvl . $m[3] . '>';
    }, $html);
}, 30);

/* Small 301 list kept in the database (old or duplicate addresses -> the right page). Set with POST /upv/v1/redirects {"map":{"/old/":"/new/"}}. */
add_action('template_redirect', function () {
    $map = (array) get_option('upv_redirects', []);
    $path = '/' . trim((string) parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/') . '/';
    if (isset($map[$path])) { wp_safe_redirect(home_url($map[$path]), 301, 'UPVISION'); exit; }
    if (strpos($path, '/kategoria/') === 0 && is_404()) { wp_safe_redirect(home_url('/tipy/'), 301, 'UPVISION'); exit; } // old blog category pages
}, 1);
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/redirects', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $map = (array) get_option('upv_redirects', []);
        foreach ((array) $r->get_param('map') as $from => $to) {
            $from = '/' . trim((string) $from, '/') . '/';
            if ($to === null || $to === '') unset($map[$from]); else $map[$from] = '/' . ltrim((string) $to, '/');
        }
        update_option('upv_redirects', $map, true);
        return $map;
    }]);
});

/* Social share images must be absolute https URLs (a scheme-less "//host/..." value shows no picture on Facebook/LinkedIn). */
$upv_abs = fn($u) => (is_string($u) && strpos($u, '//') === 0) ? 'https:' . $u : $u;
foreach (['wpseo_opengraph_image', 'wpseo_twitter_image', 'wpseo_opengraph_url', 'wpseo_canonical'] as $f) add_filter($f, $upv_abs, 99);
add_filter('wpseo_frontend_presentation', function ($p) use ($upv_abs) {
    if (!empty($p->open_graph_images) && is_array($p->open_graph_images)) foreach ($p->open_graph_images as $k => $img) { if (isset($img['url'])) $p->open_graph_images[$k]['url'] = $upv_abs($img['url']); }
    return $p;
}, 99);
