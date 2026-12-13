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
    $data['description'] = UPV_ORG_DESC;
    $data['foundingDate'] = '2015';
    $data['telephone'] = '+421918995516';
    $data['email'] = 'jan.majek@upvision.sk';
    $data['taxID'] = '2120042111';
    $data['vatID'] = 'SK2120042111';
    $data['founder'] = ['@type' => 'Person', 'name' => 'Ján Májek', 'sameAs' => ['https://www.linkedin.com/in/majekjan/']];
    $data['address'] = ['@type' => 'PostalAddress', 'streetAddress' => 'Hurbanova 40/2941', 'postalCode' => '905 01', 'addressLocality' => 'Senica', 'addressCountry' => 'SK'];
    $data['areaServed'] = [['@type' => 'Country', 'name' => 'Slovensko'], ['@type' => 'Country', 'name' => 'Česko'], ['@type' => 'Country', 'name' => 'Chorvátsko']];
    $data['knowsAbout'] = ['Google Ads', 'Meta Ads', 'PPC reklama', 'SEO', 'sociálne siete', 'tvorba webov a e‑shopov', 'video reklamy', 'AI riešenia', 'webová analytika'];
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
    $out = ["# UPVISION", '', '> ' . UPV_ORG_DESC, '',
        'Obchodné meno: upvision.s.r.o. Kancelária: Hurbanova 40/2941, 905 01 Senica. Telefón: +421 918 995 516. E-mail: jan.majek@upvision.sk. Zakladateľ: Ján Májek. Google Partner, hodnotenie 4,8 z 5 na Clutch.', ''];
    $groups = ['Služby' => 'sluzby', 'Riešenia' => 'riesenia'];
    foreach ($groups as $label => $slug) {
        $parent = get_page_by_path($slug);
        if (!$parent) continue;
        $out[] = "## $label"; $out[] = ''; $out[] = $line($parent->ID);
        foreach (get_pages(['parent' => $parent->ID, 'sort_column' => 'menu_order,post_title']) as $p) $out[] = $line($p->ID);
        $out[] = '';
    }
    $out[] = '## Agentúra'; $out[] = '';
    foreach (['o-nas', 'referencie', 'kontakt', 'tipy', 'tipy/caste-otazky', 'reklamy', 'pre-marketingovych-riaditelov'] as $slug) { $p = get_page_by_path($slug); if ($p) $out[] = $line($p->ID); }
    $out[] = ''; $out[] = '## Referencie'; $out[] = '';
    foreach (get_posts(['post_type' => 'upv_referencia', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids']) as $id) $out[] = $line($id);
    $out[] = ''; $out[] = '## Najnovšie články'; $out[] = '';
    foreach (get_posts(['numberposts' => 30, 'fields' => 'ids']) as $id) $out[] = $line($id);
    $out[] = ''; $out[] = '## Voliteľné'; $out[] = '';
    foreach (['informacna-povinnost-gdpr', 'cookies'] as $slug) { $p = get_page_by_path($slug); if ($p) $out[] = $line($p->ID); }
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
