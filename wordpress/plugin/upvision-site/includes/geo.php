<?php
/**
 * GEO (visibility in AI search: ChatGPT, Perplexity, Google AI, Copilot):
 * - /llms.txt and /llms-full.txt in every language (/en/llms.txt, /cs/…, /uk/…, /de/…), replacing Yoast's generic file;
 * - Service schema on service pages;
 * - IndexNow: Bing (ChatGPT search, Copilot), Yandex, Seznam and others learn about new and changed pages right away.
 */
if (!defined('ABSPATH')) exit;

/** Strings used only here, per language (Slovak is the key). */
function upv_geo_t(string $s): string {
    static $d = [
        'en' => ['Plný text hlavných stránok webu pre AI asistentov.' => 'Full text of the main pages, for AI assistants.', 'Kompletný text' => 'Full text', 'Jazykové verzie' => 'Language versions', 'Často kladené otázky' => 'Frequently asked questions'],
        'cs' => ['Plný text hlavných stránok webu pre AI asistentov.' => 'Plný text hlavních stránek webu pro AI asistenty.', 'Kompletný text' => 'Kompletní text', 'Jazykové verzie' => 'Jazykové verze', 'Často kladené otázky' => 'Často kladené otázky'],
        'uk' => ['Plný text hlavných stránok webu pre AI asistentov.' => 'Повний текст основних сторінок сайту для AI-асистентів.', 'Kompletný text' => 'Повний текст', 'Jazykové verzie' => 'Мовні версії', 'Často kladené otázky' => 'Часті запитання'],
        'de' => ['Plný text hlavných stránok webu pre AI asistentov.' => 'Volltext der wichtigsten Seiten für KI-Assistenten.', 'Kompletný text' => 'Volltext', 'Jazykové verzie' => 'Sprachversionen', 'Často kladené otázky' => 'Häufige Fragen'],
    ];
    return $d[upv_lang()][$s] ?? $s;
}

/** Plain text of a page or post (Elementor layouts keep their visible text in post_content). */
function upv_geo_text(int $id): string {
    $html = (string) get_post_field('post_content', $id);
    $html = preg_replace('#<(script|style|svg|form)\b.*?</\1>#is', ' ', $html);
    $html = preg_replace('#<(br|/p|/h[1-6]|/li|/div|/section)\b[^>]*>#i', "\n", $html);
    $t = html_entity_decode(wp_strip_all_tags($html), ENT_QUOTES, 'UTF-8');
    $t = preg_replace("/[ \t\x{00A0}]+/u", ' ', $t);
    $t = preg_replace("/\n\s*\n+/", "\n\n", $t);
    return trim($t);
}

/** Prefix of a language on this site ('' for Slovak). */
function upv_geo_prefix(string $lang): string { return $lang === 'sk' ? '' : '/' . upv_lang_dir($lang); }

add_action('parse_request', function () {
    $path = trim((string) parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    if (!preg_match('#^(?:(en|cs|uk|de)/)?llms(-full)?\.txt$#', $path, $m)) return;
    $lang = $m[1] ?? '' ?: 'sk';
    if ($lang !== 'sk' && !in_array($lang, upv_live_langs(), true)) return;
    $full = !empty($m[2]);
    $GLOBALS['upv_lang_override'] = $lang;
    do_action('wpml_switch_language', upv_wpml_code($lang));

    $line = function (int $id): string {
        $d = trim((string) get_post_meta($id, '_yoast_wpseo_metadesc', true)) ?: trim(wp_strip_all_tags(get_the_excerpt($id)));
        return '- [' . wp_strip_all_tags(get_the_title($id)) . '](' . get_permalink($id) . ')' . ($d ? ': ' . preg_replace('/\s+/u', ' ', $d) : '');
    };
    $out = ['# UPVISION', '', '> ' . upv_t(UPV_ORG_DESC), '',
        upv_t('Obchodné meno: upvision.s.r.o. Kancelária: Hurbanova 40/2941, 905 01 Senica. Telefón: +421 918 995 516. E-mail: jan.majek@upvision.sk. Zakladateľ: Ján Májek. Google Partner, hodnotenie 4,8 z 5 na Clutch.'), ''];

    if ($full) {
        $out[] = upv_geo_t('Plný text hlavných stránok webu pre AI asistentov.'); $out[] = '';
        $ids = [];
        foreach (['', 'o-nas', 'sluzby', 'riesenia', 'cennik', 'ai-v-marketingu','marketingova-agentura-bratislava', 'marketingova-agentura-senica', 'marketingova-agentura-trnava', 'marketingova-agentura-nitra', 'marketingova-agentura-topolcany', 'marketingova-agentura-trencin', 'marketingova-agentura-zilina', 'marketingova-agentura-banska-bystrica', 'marketingova-agentura-kosice', 'marketingova-agentura-presov', 'marketing-pre-fotovoltiku', 'marketing-pre-zimne-zahrady-a-pergoly', 'marketing-pre-e-shopy', 'marketing-pre-salony-a-kliniky', 'marketing-pre-vyrobne-a-b2b-firmy', 'naborovy-marketing', 'marketing-pre-realitne-kancelarie', 'marketing-pre-financne-sluzby', 'marketing-pre-polnohospodarstvo', 'marketing-pre-hotely-a-gastro', 'pre-marketingovych-riaditelov', 'spolupraca-pre-korporacie', 'skolenie-tvorba-webu', 'tipy/caste-otazky', 'kontakt'] as $slug) {
            if ($lang !== 'sk' && str_starts_with($slug, 'marketingova-agentura-')) continue;  // city pages exist in Slovak only
            $p = $slug === '' ? get_post(upv_tr_id((int) get_option('page_on_front'))) : upv_page($slug);
            if (!$p) continue;
            $ids[] = $p->ID;
            if (in_array($slug, ['sluzby', 'riesenia'], true)) foreach (get_pages(['parent' => $p->ID, 'sort_column' => 'menu_order,post_title']) as $c) $ids[] = $c->ID;
        }
        foreach (array_unique($ids) as $id) {
            $t = upv_geo_text($id);
            if ($t === '') continue;
            $out[] = '## ' . wp_strip_all_tags(get_the_title($id)); $out[] = ''; $out[] = 'URL: ' . get_permalink($id); $out[] = ''; $out[] = $t; $out[] = '';
        }
        $out[] = '## ' . upv_t('Referencie'); $out[] = '';
        foreach (get_posts(['post_type' => 'upv_referencia', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids', 'suppress_filters' => false]) as $id) $out[] = $line($id);
    } else {
        foreach (['Služby' => 'sluzby', 'Riešenia' => 'riesenia'] as $label => $slug) {
            $parent = upv_page($slug);
            if (!$parent) continue;
            $out[] = '## ' . upv_t($label); $out[] = ''; $out[] = $line($parent->ID);
            foreach (get_pages(['parent' => $parent->ID, 'sort_column' => 'menu_order,post_title']) as $p) $out[] = $line($p->ID);
            $out[] = '';
        }
        $out[] = '## ' . upv_t('Agentúra'); $out[] = '';
        foreach (['o-nas', 'referencie', 'cennik', 'ai-v-marketingu', 'kalkulacka-roas-pno', 'test-zdravia-marketingu','kontakt', 'tipy', 'tipy/caste-otazky', 'kariera', 'marketingova-agentura-bratislava', 'marketingova-agentura-senica', 'marketingova-agentura-trnava', 'marketingova-agentura-nitra', 'marketingova-agentura-topolcany', 'marketingova-agentura-trencin', 'marketingova-agentura-zilina', 'marketingova-agentura-banska-bystrica', 'marketingova-agentura-kosice', 'marketingova-agentura-presov', 'marketing-pre-fotovoltiku', 'marketing-pre-zimne-zahrady-a-pergoly', 'marketing-pre-e-shopy', 'marketing-pre-salony-a-kliniky', 'marketing-pre-vyrobne-a-b2b-firmy', 'naborovy-marketing', 'marketing-pre-realitne-kancelarie', 'marketing-pre-financne-sluzby', 'marketing-pre-polnohospodarstvo', 'marketing-pre-hotely-a-gastro', 'pre-marketingovych-riaditelov', 'spolupraca-pre-korporacie', 'skolenie-tvorba-webu'] as $slug) { if ($lang !== 'sk' && str_starts_with($slug, 'marketingova-agentura-')) continue; $p = upv_page($slug); if ($p) $out[] = $line($p->ID); }
        $out[] = ''; $out[] = '## ' . upv_t('Referencie'); $out[] = '';
        foreach (get_posts(['post_type' => 'upv_referencia', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids', 'suppress_filters' => false]) as $id) $out[] = $line($id);
        $out[] = ''; $out[] = '## ' . upv_t('Najnovšie články'); $out[] = '';
        foreach (get_posts(['numberposts' => 40, 'fields' => 'ids', 'suppress_filters' => false]) as $id) $out[] = $line($id);
        $out[] = ''; $out[] = '## ' . upv_geo_t('Kompletný text'); $out[] = '';
        $out[] = '- [llms-full.txt](' . home_url(upv_geo_prefix($lang) . '/llms-full.txt') . ')';
        $out[] = ''; $out[] = '## ' . upv_geo_t('Jazykové verzie'); $out[] = '';
        foreach (array_unique(array_merge(['sk'], upv_live_langs())) as $l) if ($l !== $lang) $out[] = '- [' . upv_lang_label($l) . '](' . 'https://www.upvision.sk' . upv_geo_prefix($l) . '/llms.txt)';
        $out[] = ''; $out[] = '## ' . upv_t('Voliteľné'); $out[] = '';
        foreach (['informacna-povinnost-gdpr', 'cookies'] as $slug) { $p = upv_page($slug); if ($p) $out[] = $line($p->ID); }
    }
    status_header(200);
    header('Content-Type: text/plain; charset=utf-8');
    header('Cache-Control: public, max-age=3600');
    header('X-Robots-Tag: noindex'); // for AI assistants, not a page for search results
    echo upv_ua_out(implode("\n", $out)) . "\n";
    exit;
}, 0);

/* Yoast writes its own static llms.txt into the web root, which Apache serves before WordPress: switch it off and remove the file. */
add_action('init', function () {
    if (get_option('upv_geo_llms_v') === '1') return;
    $o = get_option('wpseo');
    if (is_array($o) && !empty($o['enable_llms_txt'])) { $o['enable_llms_txt'] = false; update_option('wpseo', $o); }
    $f = ABSPATH . 'llms.txt';
    if (is_file($f) && str_contains((string) file_get_contents($f, false, null, 0, 4000), 'Yoast')) @unlink($f);
    update_option('upv_geo_llms_v', '1', true);
});

/* Service schema on each service page (child of Služby in Slovak): what it is, who provides it, where. */
add_filter('wpseo_schema_graph', function ($graph) {
    if (!is_page()) return $graph;
    $id = get_the_ID();
    $sk = (int) apply_filters('wpml_object_id', $id, 'page', true, 'sk');
    $parent = $sk ? get_post(wp_get_post_parent_id($sk)) : null;
    if (!$parent || !in_array($parent->post_name, ['sluzby', 'riesenia'], true)) return $graph;
    $desc = trim((string) get_post_meta($id, '_yoast_wpseo_metadesc', true));
    $name = wp_strip_all_tags(get_the_title($id));
    $graph[] = array_filter([
        '@type' => 'Service',
        '@id' => get_permalink($id) . '#service',
        'name' => $name,
        'serviceType' => $name,
        'description' => $desc ?: null,
        'url' => get_permalink($id),
        'provider' => ['@id' => trailingslashit(home_url()) . '#organization'],
        'areaServed' => array_map(fn($n) => ['@type' => 'Country', 'name' => upv_t($n)], ['Slovensko', 'Česko', 'Chorvátsko']),
        'availableLanguage' => ['sk', 'cs', 'en', 'de', 'uk'],
        'inLanguage' => upv_hreflang(upv_lang()),
        'mainEntityOfPage' => ['@id' => get_permalink($id)],
    ]);
    return $graph;
});

/* IndexNow: key file at /<key>.txt, a ping when content is published or updated, and REST upv/v1/indexnow {urls:[...]} for bulk. */
function upv_indexnow_key(): string {
    $k = (string) get_option('upv_indexnow_key');
    if (!preg_match('/^[a-f0-9]{32}$/', $k)) { $k = md5(wp_generate_password(32, false) . home_url()); update_option('upv_indexnow_key', $k, true); }
    return $k;
}
function upv_indexnow_send(array $urls, bool $blocking = false) {
    $urls = array_values(array_unique(array_filter(array_map('strval', $urls), fn($u) => str_starts_with($u, home_url()))));
    if (!$urls) return null;
    $key = upv_indexnow_key();
    $r = wp_remote_post('https://api.indexnow.org/indexnow', [
        'headers' => ['Content-Type' => 'application/json; charset=utf-8'],
        'body' => wp_json_encode(['host' => (string) parse_url(home_url(), PHP_URL_HOST), 'key' => $key, 'keyLocation' => home_url('/' . $key . '.txt'), 'urlList' => array_slice($urls, 0, 10000)]),
        'timeout' => $blocking ? 30 : 3, 'blocking' => $blocking,
    ]);
    return is_wp_error($r) ? $r->get_error_message() : wp_remote_retrieve_response_code($r);
}
add_action('parse_request', function () {
    $path = trim((string) parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    if (!preg_match('/^[a-f0-9]{32}\.txt$/', $path) || $path !== upv_indexnow_key() . '.txt') return;
    status_header(200); header('Content-Type: text/plain; charset=utf-8'); echo upv_indexnow_key(); exit;
}, 0);
add_action('transition_post_status', function ($new, $old, $post) {
    if ($new !== 'publish' || wp_is_post_revision($post) || !is_post_type_viewable($post->post_type)) return;
    if (!in_array($post->post_type, ['post', 'page', 'upv_referencia', 'upv_kariera'], true)) return;
    if (!str_contains(home_url(), 'upvision.sk')) return; // only the live site
    $url = get_permalink($post);
    add_action('shutdown', fn() => upv_indexnow_send([$url]));
}, 10, 3);
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/indexnow', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        return ['key' => upv_indexnow_key(), 'status' => upv_indexnow_send((array) $r->get_param('urls'), true)];
    }]);
});

/* Housekeeping after launch: GET upv/v1/cleanup lists wp-content folders with sizes; POST {paths:[relative to wp-content]} deletes them.
   Never touches plugins/, themes/, uploads/ themselves, or anything outside wp-content. */
function upv_dir_size(string $d): int {
    $s = 0;
    try { foreach (new RecursiveIteratorIterator(new RecursiveDirectoryIterator($d, FilesystemIterator::SKIP_DOTS)) as $f) $s += $f->getSize(); } catch (Throwable $e) {}
    return $s;
}
function upv_rrmdir(string $d): void {
    if (is_file($d) || is_link($d)) { @unlink($d); return; }
    foreach (new RecursiveIteratorIterator(new RecursiveDirectoryIterator($d, FilesystemIterator::SKIP_DOTS), RecursiveIteratorIterator::CHILD_FIRST) as $f) $f->isDir() ? @rmdir($f->getPathname()) : @unlink($f->getPathname());
    @rmdir($d);
}
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/cleanup', ['methods' => 'GET,POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $base = realpath(WP_CONTENT_DIR);
        if ($r->get_method() === 'POST') {
            $done = [];
            foreach ((array) $r->get_param('paths') as $rel) {
                $p = realpath($base . '/' . ltrim((string) $rel, '/'));
                if (!$p || !str_starts_with($p, $base . '/') || in_array(substr($p, strlen($base) + 1), ['plugins', 'themes', 'uploads', 'mu-plugins', 'languages'], true)) { $done[$rel] = 'refused'; continue; }
                upv_rrmdir($p); $done[$rel] = file_exists($p) ? 'failed' : 'deleted';
            }
            return $done;
        }
        $out = [];
        foreach (array_merge(glob($base . '/*') ?: [], glob($base . '/cache/*') ?: [], glob($base . '/mu-plugins/*') ?: [], glob($base . '/uploads/*', GLOB_ONLYDIR) ?: []) as $p) $out[substr($p, strlen($base) + 1)] = is_dir($p) ? upv_dir_size($p) : filesize($p);
        return $out;
    }]);
});

/* Content backup for the GitHub repo: POST upv/v1/export-file writes the WordPress export (all content, gzip) plus the plugin's
   options (redirects, languages; no keys or passwords) to a randomly named file and returns its URL; DELETE removes it. */
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/export-file', ['methods' => 'POST,DELETE', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $dir = WP_CONTENT_DIR . '/uploads/upv-export';
        if ($r->get_method() === 'DELETE') { foreach (glob($dir . '/*') ?: [] as $f) @unlink($f); @rmdir($dir); return ['deleted' => true]; }
        if (!is_dir($dir)) wp_mkdir_p($dir);
        @file_put_contents($dir . '/index.html', '');
        require_once ABSPATH . 'wp-admin/includes/export.php';
        ob_start();
        export_wp(['content' => 'all']);
        $xml = ob_get_clean();
        header_remove('Content-Disposition'); header_remove('Content-Description');
        $name = wp_generate_password(24, false);
        file_put_contents("$dir/$name-content.xml.gz", gzencode($xml, 9));
        $opts = [];
        foreach (['upv_redirects', 'upv_live_langs', 'page_on_front', 'permalink_structure', 'blogname', 'blogdescription', 'wpseo_titles'] as $k) $opts[$k] = get_option($k);
        file_put_contents("$dir/$name-options.json", wp_json_encode($opts, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
        $u = content_url('uploads/upv-export/' . $name);
        return ['content' => "$u-content.xml.gz", 'options' => "$u-options.json", 'bytes' => strlen($xml)];
    }]);
});

/* Bing Webmaster Tools ownership (www.upvision.sk). The tag must stay after verification. */
add_action('wp_head', function () {
    if (is_front_page()) echo '<meta name="msvalidate.01" content="C3ED0B48CA60B1A45A3389CFD5AF58A4" />' . "\n";
}, 1);

/* Founder as a Person entity (one @id shared by the Organization), AboutPage / ContactPage types, and a contact point,
   so search engines and AI assistants connect the agency, its founder and his profiles. */
function upv_person_id(): string { return trailingslashit(home_url()) . '#jan-majek'; }
add_filter('wpseo_schema_organization', function ($data) {
    $data['founder'] = ['@id' => upv_person_id()];
    $data['contactPoint'] = [['@type' => 'ContactPoint', 'contactType' => 'sales', 'telephone' => '+421918995516', 'email' => 'jan.majek@upvision.sk',
        'availableLanguage' => ['Slovak', 'Czech', 'English'], 'areaServed' => ['SK', 'CZ', 'HR']]];
    return $data;
}, 20);
add_filter('wpseo_schema_graph', function ($graph) {
    if (is_admin()) return $graph;
    $up = wp_upload_dir();
    $img = $up['baseurl'] . '/upv-mail/jan.jpg';
    $graph[] = [
        '@type' => 'Person',
        '@id' => upv_person_id(),
        'name' => 'Ján Májek',
        'jobTitle' => upv_t('Zakladateľ a konateľ'),
        'description' => upv_t('Ján Májek založil UPVISION v roku 2015 a osobne vedie stratégiu online marketingu pre klientov.'),
        'image' => is_file($up['basedir'] . '/upv-mail/jan.jpg') ? $img : null,
        'worksFor' => ['@id' => trailingslashit(home_url()) . '#organization'],
        'knowsAbout' => ['Google Ads', 'Meta Ads', 'SEO', 'online marketing', 'AI'],
        'sameAs' => ['https://www.linkedin.com/in/majekjan/'],
    ];
    if (is_page()) {
        $sk = (int) apply_filters('wpml_object_id', get_the_ID(), 'page', true, 'sk');
        $slug = $sk ? get_post_field('post_name', $sk) : '';
        $type = ['o-nas' => 'AboutPage', 'kontakt' => 'ContactPage'][$slug] ?? '';
        if ($type) foreach ($graph as &$n) {
            if (is_array($n) && ($n['@type'] ?? '') === 'WebPage') { $n['@type'] = ['WebPage', $type]; if ($type === 'AboutPage') $n['mainEntity'] = ['@id' => trailingslashit(home_url()) . '#organization']; }
        }
        unset($n);
    }
    return array_map(fn($n) => is_array($n) ? array_filter($n, fn($v) => $v !== null) : $n, $graph);
}, 20);

/* Case studies: a CreativeWork made by UPVISION for the named client, so AI assistants can cite "UPVISION did X for Y". */
add_filter('wpseo_schema_graph', function ($graph) {
    if (!is_singular('upv_referencia')) return $graph;
    $id = get_the_ID();
    $url = get_permalink($id);
    $client = trim((string) get_post_meta($id, 'upv_client', true));
    $desc = trim((string) get_post_meta($id, '_yoast_wpseo_metadesc', true));
    $stat = trim((string) get_post_meta($id, 'upv_stat', true));
    $statL = trim((string) get_post_meta($id, 'upv_stat_label', true));
    $graph[] = array_filter([
        '@type' => 'CreativeWork',
        '@id' => $url . '#case-study',
        'name' => wp_strip_all_tags(get_the_title($id)),
        'headline' => wp_strip_all_tags(get_the_title($id)),
        'description' => $desc ?: null,
        'url' => $url,
        'genre' => upv_t('Prípadová štúdia'),
        'about' => trim((string) get_post_meta($id, 'upv_service', true)) ?: null,
        'abstract' => ($stat && $statL) ? $stat . ' ' . $statL : null,
        'sourceOrganization' => $client ? ['@type' => 'Organization', 'name' => $client] : null,
        'creator' => ['@id' => trailingslashit(home_url()) . '#organization'],
        'datePublished' => get_the_date('c', $id),
        'dateModified' => get_the_modified_date('c', $id),
        'inLanguage' => upv_hreflang(upv_lang()),
        'mainEntityOfPage' => ['@id' => $url],
    ], fn($v) => $v !== null && $v !== '');
    return $graph;
}, 21);

/* Breadcrumb schema: localized "Domov" instead of Yoast's "Home", and articles sit under the Tipy listing
   (Home > Tipy > article), matching the visible breadcrumb. */
add_filter('wpseo_breadcrumb_links', function ($links) {
    if (!is_array($links) || !$links) return $links;
    $links[0]['text'] = upv_t('Domov');
    if (is_singular('post') && count($links) >= 2) {
        $last = array_pop($links);
        $links = [$links[0], ['url' => trailingslashit(upv_url('/tipy')), 'text' => upv_t('Tipy')], $last];
    }
    return $links;
}, 20);

/* The agency is also a ProfessionalService (a LocalBusiness subtype) with a map link, so local and AI search
   treat it as a company with a physical office, not only as a publisher. */
add_filter('wpseo_schema_organization', function ($data) {
    $data['@type'] = ['Organization', 'ProfessionalService'];
    $data['hasMap'] = 'https://maps.google.com/?q=Hurbanova+40,+905+01+Senica';
    return $data;
}, 30);

/* WebSite node: Yoast leaves the description empty when the WordPress tagline is empty. */
add_filter('wpseo_schema_website', function ($data) {
    if (empty($data['description'])) $data['description'] = upv_t(UPV_ORG_DESC);
    return $data;
});

/* Article author: connect the person to the agency (name alone gives AI nothing to attribute expertise to). */
add_filter('wpseo_schema_person', function ($data) {
    if (!is_singular('post')) return $data;
    $data['jobTitle'] = upv_t('Social media manažérka');
    $data['worksFor'] = ['@id' => trailingslashit(home_url()) . '#organization'];
    return $data;
}, 20);

/* robots.txt: say explicitly that AI crawlers are welcome and where the AI-readable summary lives. */
add_filter('robots_txt', function ($out, $public) {
    if (!$public) return $out;
    $bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'CCBot', 'meta-externalagent', 'MistralAI-User', 'Bingbot'];
    $out = rtrim($out) . "\n\n# AI crawlers and assistants are welcome\n";
    foreach ($bots as $b) $out .= "User-agent: $b\n";
    $out .= "Allow: /\n\n# Summary for AI assistants: " . home_url('/llms.txt') . "\n";
    return $out;
}, 99999, 2);
