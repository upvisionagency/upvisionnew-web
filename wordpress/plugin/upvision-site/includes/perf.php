<?php
/**
 * Speed: self-hosted Poppins, no Google Fonts request, fewer render-blocking files, deferred scripts,
 * WebP for new uploads and a one-time Elementor setup (POST /wp-json/upv/v1/perf-setup).
 */
if (!defined('ABSPATH')) exit;

function upv_is_editor(): bool {
    return is_admin() || isset($_GET['elementor-preview']) || (class_exists('\Elementor\Plugin') && \Elementor\Plugin::$instance->preview && \Elementor\Plugin::$instance->preview->is_preview_mode());
}

/* Fonts: our own files, preloaded, nothing from fonts.googleapis.com. */
add_filter('elementor/frontend/print_google_fonts', '__return_false');
add_action('wp_enqueue_scripts', function () {
    wp_dequeue_style('upv-fonts');
    wp_deregister_style('upv-fonts');
}, 1000);
add_action('wp_head', function () {
    foreach (['400-latin', '600-latin', '400-latin-ext', '600-latin-ext'] as $f) {
        echo '<link rel="preload" href="' . esc_url(UPV_URL . 'assets/fonts/poppins-' . $f . '.woff2') . '" as="font" type="font/woff2" crossorigin>' . "\n";
    }
    $css = (string) file_get_contents(UPV_DIR . 'assets/fonts.css');
    echo '<style id="upv-fonts">' . str_replace('url(fonts/', 'url(' . UPV_URL . 'assets/fonts/', $css) . '</style>' . "\n";
}, 2);

/* Files the visitor's page does not use. */
add_action('wp_enqueue_scripts', function () {
    if (upv_is_editor()) return;
    // Icons are inline SVG (Elementor "Inline Font Icons"); the icon fonts and the header plugin's widget styles are unused.
    foreach (['elementor-icons', 'elementor-icons-shared-0', 'elementor-icons-fa-solid', 'elementor-icons-fa-regular', 'elementor-icons-fa-brands', 'font-awesome-5-all', 'font-awesome-4-shim',
              'hfe-widgets-style', 'hfe-elementor-icons', 'hfe-icons-list', 'hfe-social-icons', 'hfe-social-share-icons-brands', 'hfe-social-share-icons-fontawesome', 'hfe-nav-menu-icons'] as $h) {
        wp_dequeue_style($h);
    }
}, 1002);
add_action('wp_enqueue_scripts', function () {
    if (upv_is_editor() || is_user_logged_in()) return;
    foreach (['wp-block-library', 'wp-block-library-theme', 'classic-theme-styles', 'global-styles', 'dashicons'] as $h) wp_dequeue_style($h);
}, 1001);
remove_action('wp_head', 'print_emoji_detection_script', 7);
remove_action('wp_print_styles', 'print_emoji_styles');
remove_action('wp_head', 'rsd_link');
remove_action('wp_head', 'wlwmanifest_link');
remove_action('wp_head', 'wp_shortlink_wp_head');
remove_action('wp_head', 'wp_oembed_add_discovery_links');
remove_action('wp_head', 'wp_generator');
add_filter('emoji_svg_url', '__return_false');
add_action('wp_default_scripts', function ($scripts) {
    if (is_admin() || empty($scripts->registered['jquery'])) return;
    $scripts->registered['jquery']->deps = array_diff($scripts->registered['jquery']->deps, ['jquery-migrate']);
});

/* Scripts: run after the page is parsed instead of blocking it. WordPress keeps their order. */
add_action('wp_enqueue_scripts', function () {
    if (upv_is_editor()) return;
    foreach (wp_scripts()->queue as $h) {
        $deps = upv_script_tree($h);
        foreach ($deps as $d) {
            if (wp_scripts()->get_data($d, 'after')) continue; // WordPress would ignore it anyway
            wp_script_add_data($d, 'strategy', 'defer');
        }
    }
}, 2000);
function upv_script_tree(string $h, array &$seen = []): array {
    if (isset($seen[$h]) || empty(wp_scripts()->registered[$h])) return [];
    $seen[$h] = true;
    $out = [$h];
    foreach (wp_scripts()->registered[$h]->deps as $d) $out = array_merge($out, upv_script_tree($d, $seen));
    return $out;
}

/* Images: WebP for new uploads; the first content image of a page loads with high priority. */
add_filter('image_editor_output_format', fn($f) => array_merge($f, ['image/jpeg' => 'image/webp', 'image/png' => 'image/webp']));
add_filter('wp_editor_set_quality', fn($q, $mime) => $mime === 'image/webp' ? 80 : $q, 10, 2);

/* Browser cache for static files (written once into .htaccess when the plugin is updated). */
function upv_write_htaccess(): bool {
    if (!function_exists('insert_with_markers')) require_once ABSPATH . 'wp-admin/includes/misc.php';
    $rules = [
        '<IfModule mod_expires.c>',
        'ExpiresActive On',
        'ExpiresByType image/webp "access plus 1 year"', 'ExpiresByType image/jpeg "access plus 1 year"', 'ExpiresByType image/png "access plus 1 year"',
        'ExpiresByType image/svg+xml "access plus 1 year"', 'ExpiresByType font/woff2 "access plus 1 year"', 'ExpiresByType video/mp4 "access plus 1 year"',
        'ExpiresByType text/css "access plus 1 year"', 'ExpiresByType application/javascript "access plus 1 year"', 'ExpiresByType text/javascript "access plus 1 year"',
        '</IfModule>',
        '<IfModule mod_headers.c>',
        '<FilesMatch "\.(webp|jpe?g|png|svg|woff2|mp4|css|js)$">', 'Header set Cache-Control "public, max-age=31536000, immutable"', '</FilesMatch>',
        '</IfModule>',
        '<IfModule mod_deflate.c>',
        'AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript application/json image/svg+xml application/xml',
        '</IfModule>',
    ];
    return insert_with_markers(ABSPATH . '.htaccess', 'UPVISION cache', $rules);
}

add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/perf-setup', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function () {
        $set = [
            'elementor_font_display' => 'swap',
            'elementor_google_font' => '0',
            'elementor_load_fa4_shim' => '',
            'elementor_css_print_method' => 'external',
            'elementor_experiment-e_font_icon_svg' => 'active',
            'elementor_experiment-e_optimized_markup' => 'active',
            'elementor_experiment-e_local_google_fonts' => 'inactive',
            'elementor_experiment-e_element_cache' => 'active',
            'elementor_experiment-e_lazyload' => 'active',
            'elementor_experiment-e_dom_optimization' => 'active',
            'elementor_experiment-e_optimized_css_loading' => 'active',
            'elementor_experiment-additional_custom_breakpoints' => 'active',
        ];
        foreach ($set as $k => $v) update_option($k, $v);
        if (class_exists('\Elementor\Plugin')) \Elementor\Plugin::$instance->files_manager->clear_cache();
        return ['options' => $set, 'htaccess' => upv_write_htaccess(), 'server' => $_SERVER['SERVER_SOFTWARE'] ?? ''];
    }]);
});

/* Images: the first two content images load at once, the rest lazily; very large images get a realistic "sizes". */
add_filter('wp_get_attachment_image_attributes', function ($attr, $att, $size) {
    static $n = 0;
    if (is_admin() || upv_is_editor()) return $attr;
    $n++;
    if ($n <= 2) {
        unset($attr['loading']);
    } else {
        $attr['loading'] = 'lazy';
        unset($attr['fetchpriority']);
    }
    $attr['decoding'] = 'async';
    if (!empty($attr['sizes']) && preg_match('/^\(max-width: (\d+)px\) 100vw, \d+px$/', $attr['sizes'], $m) && (int) $m[1] >= 1600) {
        $attr['sizes'] = '(max-width: 1023px) 100vw, 50vw';
    }
    return $attr;
}, 20, 3);

/* The first section's background (hero poster) is the largest thing on screen: fetch it first. */
add_action('wp_head', function () {
    if (!is_singular() || upv_is_editor()) return;
    $raw = get_post_meta(get_queried_object_id(), '_elementor_data', true);
    if (!$raw) return;
    $data = is_array($raw) ? $raw : json_decode((string) $raw, true);
    $s = $data[0]['settings'] ?? [];
    $url = $s['background_video_fallback']['url'] ?? ($s['background_image']['url'] ?? '');
    if ($url) echo '<link rel="preload" as="image" href="' . esc_url($url) . '" fetchpriority="high">' . "\n";
}, 1);

/* Read-only server facts for tuning (admins only). */
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/diag', ['methods' => 'GET', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function () {
        $ht = @file_get_contents(ABSPATH . '.htaccess');
        $up = @file_get_contents(dirname(ABSPATH) . '/.htaccess');
        $ui = @file_get_contents(ABSPATH . '.user.ini');
        return ['php' => PHP_VERSION, 'sapi' => PHP_SAPI, 'prepend' => ini_get('auto_prepend_file'), 'opcache' => function_exists('opcache_get_status') ? (bool) (@opcache_get_status(false)['opcache_enabled'] ?? false) : null,
            'wp_cache' => defined('WP_CACHE') && WP_CACHE, 'adv_cache' => file_exists(WP_CONTENT_DIR . '/advanced-cache.php'), 'obj_cache' => wp_using_ext_object_cache(),
            'abspath' => ABSPATH, 'htaccess' => $ht, 'parent_htaccess' => $up, 'user_ini' => $ui, 'wpconfig_writable' => is_writable(ABSPATH . 'wp-config.php'),
            'server' => $_SERVER['SERVER_SOFTWARE'] ?? '', 'redis' => class_exists('Redis'), 'memcached' => class_exists('Memcached'), 'apcu' => function_exists('apcu_fetch'), 'cpu_load' => function_exists('sys_getloadavg') ? sys_getloadavg() : null];
    }]);
});

/* Page cache: install/remove the drop-in, and mark every stored copy as outdated whenever content changes.
   Copies are not deleted: the drop-in keeps handing the outdated one to crawlers (people get a fresh page) until the
   warmer below has rebuilt it, so Google never has to wait for WordPress to build a page. */
function upv_cache_purge(bool $hard = false): int {
    $dir = WP_CONTENT_DIR . '/cache/upv-pages';
    $files = array_filter((array) glob($dir . '/*.{html,xml,txt,feed}', GLOB_BRACE));
    if ($hard) { $n = 0; foreach ($files as $f) { if (@unlink($f)) $n++; } return $n; }
    if (!is_dir($dir)) @mkdir($dir, 0755, true);
    @touch($dir . '/.purged');
    clearstatcache();
    if (!wp_next_scheduled('upv_cache_warm')) wp_schedule_single_event(time() + 20, 'upv_cache_warm');
    return count($files);
}
foreach (['deleted_post', 'trashed_post', 'edited_term', 'switch_theme', 'customize_save_after', 'upgrader_process_complete', 'activated_plugin', 'deactivated_plugin', 'update_option_upv_settings', 'elementor/core/files/clear_cache', 'wp_update_nav_menu'] as $hook) {
    add_action($hook, function () { upv_cache_purge(); });
}
/* Saving a revision, an autosave or an enquiry from a form changes nothing a visitor sees. */
add_action('save_post', function ($id, $post) {
    if (wp_is_post_revision($id) || wp_is_post_autosave($id) || ($post && in_array($post->post_type, ['upv_dopyt', 'revision'], true))) return;
    upv_cache_purge();
}, 10, 2);
add_action('init', function () {
    if (get_option('upv_cache_ver') !== UPV_VER) {
        update_option('upv_cache_ver', UPV_VER, true);
        // The drop-in must be the one this version ships before copies are only marked as outdated; otherwise empty the cache.
        $drop = WP_CONTENT_DIR . '/advanced-cache.php';
        $src = UPV_DIR . 'dropins/advanced-cache.php';
        $ours = is_file($drop) && strpos((string) file_get_contents($drop), 'UPVISION page cache') !== false;
        if ($ours && md5_file($drop) !== md5_file($src)) { @copy($src, $drop); if (function_exists('opcache_invalidate')) @opcache_invalidate($drop, true); }
        upv_cache_purge(!($ours && md5_file($drop) === md5_file($src)));
        if (!wp_next_scheduled('upv_cache_warm')) wp_schedule_single_event(time() + 20, 'upv_cache_warm');
    }
    if (!wp_next_scheduled('upv_cache_warm_daily')) wp_schedule_event(time() + 600, 'daily', 'upv_cache_warm_daily');
});
add_action('upv_cache_warm_daily', function () { if (!wp_next_scheduled('upv_cache_warm')) wp_schedule_single_event(time() + 5, 'upv_cache_warm'); });

/* Warmer: rebuilds outdated or missing copies one page at a time (never in parallel, a few seconds per run), so the
   whole site, all languages, sitemaps and llms.txt, is always ready. The list of addresses comes from the sitemap. */
function upv_cache_file(string $url): string {
    $host = strtolower((string) parse_url($url, PHP_URL_HOST));
    $path = (string) parse_url($url, PHP_URL_PATH);
    $kind = preg_match('#sitemap[^/]*\.xml$#', $path) ? 'xml' : (preg_match('#/llms(-full)?\.txt$#', $path) ? 'txt' : (preg_match('#/feed/?$#', $path) ? 'feed' : 'html'));
    return WP_CONTENT_DIR . '/cache/upv-pages/' . md5($host . $path) . '.' . $kind;
}
function upv_cache_is_fresh(string $url, int $min_left = 86400): bool {
    $f = upv_cache_file($url);
    if (!is_file($f)) return false;
    $m = (int) filemtime($f);
    $p = WP_CONTENT_DIR . '/cache/upv-pages/.purged';
    return $m > (is_file($p) ? (int) filemtime($p) : 0) && (time() - $m) < (7 * 86400 - $min_left);
}
function upv_warm_get(string $url) {
    return wp_remote_get($url, ['timeout' => 20, 'redirection' => 0, 'headers' => ['X-Upv-Warm' => '1'], 'user-agent' => 'Mozilla/5.0 (compatible; UPVISION cache warmer)']);
}
function upv_cache_warm_urls(): array {
    $home = home_url('/');
    $urls = [$home, home_url('/llms.txt'), home_url('/llms-full.txt'), home_url('/sitemap_index.xml')];
    $r = upv_warm_get(home_url('/sitemap_index.xml'));
    if (is_wp_error($r) || wp_remote_retrieve_response_code($r) !== 200) return [];
    preg_match_all('#<loc>\s*([^<\s]+)\s*</loc>#', (string) wp_remote_retrieve_body($r), $m);
    $host = parse_url($home, PHP_URL_HOST);
    foreach (array_slice($m[1], 0, 60) as $sm) {
        $sm = html_entity_decode($sm);
        if (parse_url($sm, PHP_URL_HOST) !== $host) continue;
        $urls[] = $sm;
        $r = upv_warm_get($sm);
        if (is_wp_error($r) || wp_remote_retrieve_response_code($r) !== 200) continue;
        preg_match_all('#<loc>\s*([^<\s]+)\s*</loc>#', (string) wp_remote_retrieve_body($r), $mm);
        foreach ($mm[1] as $u) {
            $u = html_entity_decode($u);
            if (parse_url($u, PHP_URL_HOST) === $host && !parse_url($u, PHP_URL_QUERY) && !preg_match('#\.(jpe?g|png|webp|gif|svg|mp4|pdf)$#i', (string) parse_url($u, PHP_URL_PATH))) $urls[] = $u;
        }
    }
    return array_values(array_unique($urls));
}
add_action('upv_cache_warm', function () {
    if (!file_exists(WP_CONTENT_DIR . '/advanced-cache.php') || get_transient('upv_warm_lock')) return;
    set_transient('upv_warm_lock', 1, 120);
    @set_time_limit(120);
    $start = time();
    $st = get_option('upv_warm_state');
    $marker = WP_CONTENT_DIR . '/cache/upv-pages/.purged';
    $purged = is_file($marker) ? (int) filemtime($marker) : 0;
    if (!is_array($st) || empty($st['queue']) || (int) ($st['purged'] ?? 0) !== $purged) {
        $st = ['queue' => upv_cache_warm_urls(), 'purged' => $purged, 'started' => $start, 'built' => 0, 'failed' => 0, 'total' => 0];
        $st['total'] = count($st['queue']);
    }
    $fails = 0;
    while ($st['queue'] && (time() - $start) < 20 && $fails < 3) {
        $u = array_shift($st['queue']);
        if (upv_cache_is_fresh($u)) continue;
        $r = upv_warm_get($u);
        $code = is_wp_error($r) ? 0 : (int) wp_remote_retrieve_response_code($r);
        if ($code === 200) { $st['built']++; $fails = 0; }
        else { $st['failed']++; $st['last_error'] = $u . ' ' . (is_wp_error($r) ? $r->get_error_message() : $code); if ($code === 0 || $code === 429 || $code >= 500) { $fails++; sleep(2); } }
    }
    $st['updated'] = time();
    // Three failures in a row (server busy or refusing): stop for now and try again in ten minutes.
    update_option('upv_warm_state', $st, false);
    delete_transient('upv_warm_lock');
    if ($st['queue'] && !wp_next_scheduled('upv_cache_warm')) wp_schedule_single_event(time() + ($fails >= 3 ? 600 : 30), 'upv_cache_warm');
});
function upv_wpconfig_cache(bool $on): bool {
    $p = ABSPATH . 'wp-config.php';
    $c = (string) file_get_contents($p);
    $c = preg_replace("/^define\(\s*'WP_CACHE'.*\n/m", '', $c);
    if ($on) $c = preg_replace('/<\?php\s*\n/', "<?php\ndefine('WP_CACHE', true); // UPVISION page cache\n", $c, 1);
    return (bool) file_put_contents($p, $c);
}
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/cache-setup', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $on = (bool) ($r->get_param('enable') ?? true);
        $drop = WP_CONTENT_DIR . '/advanced-cache.php';
        if ($on) { $ok = copy(UPV_DIR . 'dropins/advanced-cache.php', $drop); }
        else { $ok = !file_exists($drop) || unlink($drop); }
        $cfg = upv_wpconfig_cache($on);
        $ini = ABSPATH . '.user.ini';
        if ($r->get_param('opcache') && is_file($ini) && strpos((string) file_get_contents($ini), 'opcache.enable') === false) {
            file_put_contents($ini, rtrim((string) file_get_contents($ini)) . "\nopcache.enable = 1\nopcache.memory_consumption = 128\nopcache.max_accelerated_files = 10000\nopcache.validate_timestamps = 1\nopcache.revalidate_freq = 60\n");
        }
        return ['enabled' => $on, 'dropin' => $ok, 'wpconfig' => $cfg, 'purged' => upv_cache_purge(true)];
    }]);
    register_rest_route('upv/v1', '/cache-purge', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => fn(WP_REST_Request $r) => ['purged' => upv_cache_purge((bool) $r->get_param('hard'))]]);
    register_rest_route('upv/v1', '/cache-warm', ['methods' => ['GET', 'POST'], 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        if ($r->get_method() === 'POST') do_action('upv_cache_warm');
        $st = (array) get_option('upv_warm_state', []);
        $st['left'] = count($st['queue'] ?? []); unset($st['queue']);
        $st['next'] = wp_next_scheduled('upv_cache_warm');
        return $st;
    }]);
});
/* Keep the drop-in in step with the plugin version. */
add_action('admin_init', function () {
    $drop = WP_CONTENT_DIR . '/advanced-cache.php';
    if (is_file($drop) && strpos((string) file_get_contents($drop), 'UPVISION page cache') !== false && md5_file($drop) !== md5_file(UPV_DIR . 'dropins/advanced-cache.php')) @copy(UPV_DIR . 'dropins/advanced-cache.php', $drop);
});
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/gate-info', ['methods' => 'GET', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function () {
        $f = (string) ini_get('auto_prepend_file');
        $src = is_file($f) ? (string) file_get_contents($f) : '';
        // Structure only: string literals are masked so no password, hash or key leaves the server.
        $masked = preg_replace(["/'(?:[^'\\\\]|\\\\.)*'/", '/"(?:[^"\\\\]|\\\\.)*"/'], ["'…'", '"…"'], $src);
        $keys = [];
        preg_match_all('/\$_(SERVER|GET|COOKIE|POST|REQUEST)\[\s*[\'"]([A-Za-z0-9_\-]+)[\'"]\s*\]/', $src, $m, PREG_SET_ORDER);
        foreach ($m as $x) $keys[] = $x[1] . ':' . $x[2];
        return ['bytes' => strlen($src), 'keys' => array_values(array_unique($keys)), 'masked' => substr($masked, 0, 6000)];
    }]);
    /* Gate session length (Jan 13 Dec: 24 h). Changes only the timeout constant in the gate file (backup kept next to it)
       and reports, masked, where the login page sets its cookie lifetime. */
    register_rest_route('upv/v1', '/gate-ttl', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $h = max(1, min(72, (int) $r->get_param('hours')));
        $f = (string) ini_get('auto_prepend_file');
        $out = ['hours' => $h];
        if ($r->get_param('apply') && is_file($f)) {
            $src = (string) file_get_contents($f);
            $new = preg_replace('/(define\(\s*\'UV_TIMEOUT\'\s*,\s*)[^)]*\)/', '${1}' . $h . ' * 3600)', $src, 1, $n);
            if ($n && $new !== $src) {
                @copy($f, $f . '.bak-' . gmdate('YmdHis'));
                $out['written'] = file_put_contents($f, $new) !== false;
                if (function_exists('opcache_invalidate')) @opcache_invalidate($f, true);
            } else $out['written'] = false;
        }
        $mask = fn($x) => preg_replace(["/'(?:[^'\\\\]|\\\\.)*'/", '/"(?:[^"\\\\]|\\\\.)*"/'], ["'…'", '"…"'], $x);
        foreach (array_unique([dirname($f), dirname($f, 2)]) as $dir) foreach ((array) glob($dir . '/*.php') as $p) {
            $c = (string) @file_get_contents($p);
            if (stripos($c, 'setcookie') === false && stripos($c, 'UV_TIMEOUT') === false) continue;
            preg_match_all('/^.*(setcookie|UV_TIMEOUT|expires|time\(\)\s*\+).*$/mi', $c, $m);
            $out['files'][basename($p)] = array_map($mask, array_slice($m[0], 0, 12));
        }
        return $out;
    }]);
});

/* Visitors' HTML: one combined stylesheet instead of ~20, and theme/Elementor/jQuery scripts start on the first interaction
   (scroll, touch, mouse, key). Our own small scripts (upv.js, cookie.js) still run right away. */
/* The site runs on https. When the server hands PHP a request without the HTTPS flag, WordPress prints its own addresses
   with http:// and phones then block every stylesheet (mixed content). Always send our own addresses as https. */
function upv_force_https(string $html): string {
    $home = (string) get_option('home');
    if (stripos($home, 'https://') !== 0) return $html;
    $host = (string) parse_url($home, PHP_URL_HOST);
    if ($host === '') return $html;
    return str_replace(['http://' . $host . '/', 'http:\\/\\/' . $host . '\\/'], ['https://' . $host . '/', 'https:\\/\\/' . $host . '\\/'], $html);
}
function upv_optimize_html(string $html): string {
    if (strlen($html) < 2000 || stripos($html, '</head>') === false) return $html;
    if (function_exists('upv_boost_fallback')) $html = upv_boost_fallback($html);
    $html = upv_force_https($html);
    $html = upv_combine_css($html);
    $html = upv_delay_js($html);
    $html = upv_img_tune($html);
    // WPML's own footer language list: the site has its switcher in the header.
    $html = preg_replace('#<div[^>]*class="[^"]*wpml-ls-statics-footer[^"]*"[^>]*>.*?</ul>\s*</div>#is', '', $html);
    // Videos with a cover image download nothing until someone presses play.
    $html = preg_replace('#(<video class="elementor-video"[^>]*?)preload="metadata"#', '$1preload="none"', $html);
    // Older saved layouts have the spam-trap field without a name for screen readers (accessibility audit).
    $hp = esc_attr(function_exists('upv_t') ? upv_t('Toto pole nevypĺňajte') : 'Toto pole nevypĺňajte');
    $html = preg_replace('#<input(?![^>]*aria-label)([^>]*name="fax"[^>]*?)(/?)>#', '<input aria-label="' . $hp . '"$1$2>', $html);
    return $html;
}
/* Images in visitors' HTML: older PNG/JPG uploads point at their WebP copy (made by POST upv/v1/webp-copies), and small
   badges get a realistic "sizes" so phones don't download the 900px original for a 128px logo. */
function upv_img_tune(string $html): string {
    static $seen = [];
    $up = wp_get_upload_dir();
    $base = $up['baseurl']; $dir = $up['basedir'];
    $webp = function ($url) use ($base, $dir, &$seen) {
        if (strpos($url, $base . '/') !== 0 || !preg_match('#\.(png|jpe?g)$#i', $url)) return $url;
        if (!isset($seen[$url])) $seen[$url] = is_file($dir . substr($url, strlen($base)) . '.webp');
        return $seen[$url] ? $url . '.webp' : $url;
    };
    return preg_replace_callback('#<img\b[^>]*>#i', function ($m) use ($webp) {
        $tag = $m[0];
        $tag = preg_replace_callback('#\b(src|data-src)="([^"]+)"#', fn($a) => $a[1] . '="' . $webp($a[2]) . '"', $tag);
        $tag = preg_replace_callback('#\bsrcset="([^"]+)"#', function ($a) use ($webp) {
            return 'srcset="' . implode(', ', array_map(function ($part) use ($webp) {
                $bits = preg_split('/\s+/', trim($part), 2);
                return $webp($bits[0]) . (isset($bits[1]) ? ' ' . $bits[1] : '');
            }, explode(',', $a[1]))) . '"';
        }, $tag);
        // Translated layouts carry bare URLs (no attachment id), so WordPress adds no srcset: add it here.
        if (stripos($tag, ' srcset=') === false && preg_match('#\bsrc="([^"]+)"#', $tag, $s) && strpos($s[1], '/wp-content/uploads/') !== false) {
            $url = preg_replace('#\.(png|jpe?g)\.webp$#i', '.$1', $s[1]);
            $id = upv_attachment_id($url);
            $meta = $id ? wp_get_attachment_metadata($id) : null;
            if ($id && !empty($meta['width'])) {
                $set = wp_calculate_image_srcset([(int) $meta['width'], (int) $meta['height']], $url, $meta, $id);
                if ($set) {
                    $w = (int) $meta['width'];
                    $sz = $w >= 1600 ? '(max-width: 1023px) 100vw, 50vw' : '(max-width: ' . $w . 'px) 100vw, ' . $w . 'px';
                    if (preg_match('#\bwidth="(\d+)"#', $tag, $wa) && (int) $wa[1] < $w) $sz = '(max-width: ' . (int) $wa[1] . 'px) 100vw, ' . (int) $wa[1] . 'px';
                    $tag = preg_replace('#<img\b#i', '<img srcset="' . esc_attr($set) . '" sizes="' . $sz . '"', $tag, 1);
                    $tag = preg_replace_callback('#\bsrcset="([^"]+)"#', function ($a) use ($webp) {
                        return 'srcset="' . implode(', ', array_map(function ($part) use ($webp) {
                            $bits = preg_split('/\s+/', trim($part), 2);
                            return $webp($bits[0]) . (isset($bits[1]) ? ' ' . $bits[1] : '');
                        }, explode(',', $a[1]))) . '"';
                    }, $tag, 1);
                }
            }
        }
        foreach (['21a8b6e8364658e249407cd83bd0d521' => '128px', 'google-partner-dark' => '200px'] as $needle => $sz) {
            if (strpos($tag, $needle) !== false) $tag = preg_replace('#\bsizes="[^"]*"#', 'sizes="' . $sz . '"', $tag);
        }
        return $tag;
    }, $html);
}
add_action('rest_api_init', function () {
    // Admin-only: write "<file>.webp" next to each PNG/JPG upload and its sizes (originals stay untouched). Batches by offset.
    register_rest_route('upv/v1', '/webp-copies', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $off = (int) $r->get_param('offset'); $lim = max(1, min(40, (int) ($r->get_param('limit') ?: 20)));
        $ids = get_posts(['post_type' => 'attachment', 'post_status' => 'inherit', 'post_mime_type' => ['image/png', 'image/jpeg'], 'fields' => 'ids', 'numberposts' => $lim, 'offset' => $off, 'orderby' => 'ID', 'order' => 'ASC']);
        $made = 0; $skip = 0; $saved = 0; $err = [];
        foreach ($ids as $id) {
            $file = get_attached_file($id);
            if (!$file || !is_file($file)) { $skip++; continue; }
            $files = [$file];
            $meta = wp_get_attachment_metadata($id);
            foreach ((array) ($meta['sizes'] ?? []) as $sz) if (!empty($sz['file'])) $files[] = dirname($file) . '/' . $sz['file'];
            if (!empty($meta['original_image'])) $files[] = dirname($file) . '/' . $meta['original_image'];
            foreach (array_unique($files) as $f) {
                if (!is_file($f) || !preg_match('#\.(png|jpe?g)$#i', $f) || is_file($f . '.webp')) { $skip++; continue; }
                $ed = wp_get_image_editor($f);
                if (is_wp_error($ed)) { $err[] = basename($f); continue; }
                $ed->set_quality(80);
                $res = $ed->save($f . '.webp', 'image/webp');
                if (is_wp_error($res) || !is_file($f . '.webp')) { $err[] = basename($f); continue; }
                if (filesize($f . '.webp') >= filesize($f)) { @unlink($f . '.webp'); $skip++; continue; } // no gain: keep the original
                $saved += filesize($f) - filesize($f . '.webp'); $made++;
            }
        }
        return ['ids' => count($ids), 'made' => $made, 'skipped' => $skip, 'saved_kb' => (int) round($saved / 1024), 'errors' => array_slice($err, 0, 10), 'next' => count($ids) < $lim ? null : $off + $lim];
    }]);
});
function upv_attachment_id(string $url): int {
    static $map = [];
    if (!isset($map[$url])) {
        $id = (int) attachment_url_to_postid($url);
        if (!$id && preg_match('#^(.+)-\d+x\d+(\.\w+)$#', $url, $m)) $id = (int) attachment_url_to_postid($m[1] . $m[2]);
        $map[$url] = $id;
    }
    return $map[$url];
}
function upv_url_to_path(string $url): string {
    $u = strtok(html_entity_decode($url), '?');
    $base = content_url();
    if (strpos($u, $base) === 0) return WP_CONTENT_DIR . substr($u, strlen($base));
    $inc = includes_url();
    if (strpos($u, $inc) === 0) return ABSPATH . WPINC . '/' . substr($u, strlen($inc));
    return '';
}
function upv_combine_css(string $html): string {
    $head_end = stripos($html, '</head>');
    $head = substr($html, 0, $head_end);
    if (!preg_match_all('#<link\b[^>]*rel=[\'"]stylesheet[\'"][^>]*>#i', $head, $links, PREG_OFFSET_CAPTURE) || count($links[0]) < 2) return $html;
    $first = $links[0][0][1];
    $lastTag = end($links[0]);
    $last = $lastTag[1] + strlen($lastTag[0]);
    $range = substr($head, $first, $last - $first);
    // Everything in the range, in order: stylesheets and inline <style> blocks.
    preg_match_all('#<link\b[^>]*rel=[\'"]stylesheet[\'"][^>]*>|<style\b[^>]*>.*?</style>#is', $range, $parts);
    $chunks = []; $sig = '';
    foreach ($parts[0] as $tag) {
        if (stripos($tag, '<style') === 0) {
            $css = preg_replace('#^<style\b[^>]*>|</style>$#i', '', $tag);
            $chunks[] = ['css', $css]; $sig .= md5($css);
            continue;
        }
        if (!preg_match('#href=[\'"]([^\'"]+)[\'"]#i', $tag, $h)) return $html;
        $path = upv_url_to_path($h[1]);
        if (!$path || !is_file($path)) return $html; // something external: leave the page as it is
        $media = preg_match('#media=[\'"]([^\'"]+)[\'"]#i', $tag, $m) ? $m[1] : 'all';
        $chunks[] = ['file', $path, $h[1], $media]; $sig .= $path . filemtime($path) . $media;
    }
    $name = 'css-' . substr(md5($sig . UPV_VER), 0, 16) . '.css';
    $dir = WP_CONTENT_DIR . '/cache/upv-assets';
    $file = $dir . '/' . $name;
    if (!is_file($file)) {
        $out = '';
        foreach ($chunks as $c) {
            if ($c[0] === 'css') { $out .= $c[1] . "\n"; continue; }
            $css = (string) file_get_contents($c[1]);
            $baseUrl = dirname(strtok(html_entity_decode($c[2]), '?')) . '/';
            $css = preg_replace_callback('#url\(\s*([\'"]?)(?!data:|https?:|//|/|\#)([^\'")]+)\1\s*\)#i', fn($m) => 'url(' . $m[1] . $baseUrl . $m[2] . $m[1] . ')', $css);
            $css = preg_replace('#@charset[^;]+;#i', '', $css);
            if ($c[3] !== 'all' && $c[3] !== '') $css = '@media ' . $c[3] . '{' . $css . '}';
            $out .= $css . "\n";
        }
        $out = preg_replace('#/\*(?!!).*?\*/#s', '', $out);
        $out = preg_replace('/\s*([{};,>])\s*/', '$1', $out);
        $out = preg_replace('/;}/', '}', $out);
        $out = preg_replace('/\s+/', ' ', $out);
        if (!is_dir($dir)) @mkdir($dir, 0755, true);
        @file_put_contents($file, $out);
    }
    $href = content_url('cache/upv-assets/' . $name);
    $tag = '<link rel="stylesheet" id="upv-combined-css" href="' . esc_url($href) . '" media="all">';
    return substr($head, 0, $first) . $tag . substr($head, $last) . substr($html, $head_end);
}
function upv_delay_js(string $html): string {
    $delay = '#/wp-includes/js/|/plugins/elementor/|/themes/hello-elementor/|/plugins/header-footer-elementor/#';
    $count = 0;
    $html = preg_replace_callback('#<script\b([^>]*)>(.*?)</script>#is', function ($m) use ($delay, &$count) {
        $attrs = $m[1];
        if (preg_match('#\btype=[\'"](?!text/javascript|module)[^\'"]*[\'"]#i', $attrs)) return $m[0]; // JSON-LD, speculation rules, templates
        $src = preg_match('#\bsrc=[\'"]([^\'"]+)[\'"]#i', $attrs, $s) ? $s[1] : '';
        $id = preg_match('#\bid=[\'"]([^\'"]+)[\'"]#i', $attrs, $i) ? $i[1] : '';
        $hit = $src ? preg_match($delay, $src) : preg_match('#^(jquery|jquery-ui|elementor|hello|hfe|header-footer)[\w-]*-js-(before|after|extra)$#', $id);
        if (!$hit) return $m[0];
        if (strpos($src, 'hello-frontend') !== false) return ''; // theme header menu script; our header is Elementor, it does nothing here
        $count++;
        $attrs = preg_replace('#\s(type|defer|async)(=[\'"][^\'"]*[\'"])?#i', '', $attrs);
        if ($src) $attrs = str_replace($s[0], 'data-src="' . $src . '"', $attrs);
        return '<script type="upv/delay"' . $attrs . '>' . $m[2] . '</script>';
    }, $html);
    if (!$count) return $html;
    $loader = '<script>(function(w,d){var done=0,ev=["pointerdown","keydown","touchstart","scroll","mousemove","wheel"];'
        . 'function run(){if(done)return;done=1;ev.forEach(function(e){w.removeEventListener(e,run,{passive:true});});'
        . 'var list=[].slice.call(d.querySelectorAll("script[type=\"upv/delay\"]"));(function next(){var o=list.shift();if(!o){'
        . 'return;}'
        . 'var n=d.createElement("script");[].forEach.call(o.attributes,function(a){if(a.name!=="type"&&a.name!=="data-src")n.setAttribute(a.name,a.value);});'
        . 'if(o.dataset.src){n.src=o.dataset.src;n.onload=n.onerror=next;o.parentNode.replaceChild(n,o);}else{n.text=o.textContent;o.parentNode.replaceChild(n,o);next();}})();}'
        . 'ev.forEach(function(e){w.addEventListener(e,run,{passive:true});});w.upvRunDelayed=run;})(window,document);</script>';
    return str_replace('</body>', $loader . '</body>', $html);
}
add_action('template_redirect', function () {
    if (is_admin() || upv_is_editor() || is_user_logged_in() || is_feed() || (defined('REST_REQUEST') && REST_REQUEST) || is_customize_preview()) return;
    if (isset($_GET['upv_raw'])) return;
    ob_start('upv_optimize_html');
}, 0);

// Admin-only: install (and optionally activate) a plugin zip from an allowlisted vendor URL (WPML downloads).
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/plugin-install', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('install_plugins') && current_user_can('activate_plugins'), 'callback' => function (WP_REST_Request $r) {
        $url = (string) $r->get_param('url');
        $host = strtolower((string) wp_parse_url($url, PHP_URL_HOST));
        if (!preg_match('/(^|\.)wpml\.org$/', $host) || wp_parse_url($url, PHP_URL_SCHEME) !== 'https') {
            return new WP_Error('upv_bad_url', 'Only https wpml.org URLs are allowed', ['status' => 400]);
        }
        require_once ABSPATH . 'wp-admin/includes/file.php';
        require_once ABSPATH . 'wp-admin/includes/plugin.php';
        require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
        require_once ABSPATH . 'wp-admin/includes/misc.php';
        $before = array_keys(get_plugins());
        $skin = new WP_Ajax_Upgrader_Skin();
        $up = new Plugin_Upgrader($skin);
        $res = $up->install($url, ['overwrite_package' => true]);
        if (is_wp_error($res)) return $res;
        if (!$res) return new WP_Error('upv_install_failed', implode(' | ', (array) $skin->get_error_messages()), ['status' => 500]);
        wp_clean_plugins_cache();
        $file = $up->plugin_info();
        $out = ['installed' => $file, 'new' => array_values(array_diff(array_keys(get_plugins()), $before))];
        if ($file && $r->get_param('activate')) {
            $a = activate_plugin($file);
            $out['activated'] = is_wp_error($a) ? $a->get_error_message() : true;
        }
        return $out;
    }]);
});

/* Admin-only: list or switch off must-use plugins left over from an older site on the same hosting (renamed to .off, reversible). */
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/mu-plugins', ['methods' => ['GET', 'POST'], 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $dir = WPMU_PLUGIN_DIR; $done = [];
        if ($r->get_method() === 'POST') {
            foreach ((array) $r->get_param('off') as $f) {
                $f = basename((string) $f);
                if (substr($f, -4) === '.php' && is_file("$dir/$f")) $done[$f] = @rename("$dir/$f", "$dir/$f.off");
            }
        }
        return ['dir' => $dir, 'files' => array_values(array_map('basename', (array) glob($dir . '/*'))), 'switched_off' => $done];
    }]);
});
