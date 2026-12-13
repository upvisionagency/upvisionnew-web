<?php
/**
 * Languages: Slovak is the source. Other languages (EN first) come from WPML; this file translates the plugin's own
 * strings and maps Slovak page paths to their translated paths. Dictionaries live in i18n/<lang>.php.
 */
if (!defined('ABSPATH')) exit;

/** Current language code: WPML's choice, else the URL (/en/… or the EN domain), else Slovak. */
function upv_lang(): string {
    if (!empty($GLOBALS['upv_lang_override'])) return $GLOBALS['upv_lang_override'];
    $w = apply_filters('wpml_current_language', null);
    if (is_string($w) && $w !== '' && $w !== 'all') return strtok($w, '-_');  // WPML may store English as en-us
    $uri = (string) ($_SERVER['REQUEST_URI'] ?? '');
    $host = strtolower((string) ($_SERVER['HTTP_HOST'] ?? ''));
    return (preg_match('#^/en(/|$|\?)#', $uri) || str_contains($host, 'upvision.digital')) ? 'en' : 'sk';
}

function upv_dict(string $lang = ''): array {
    static $cache = [];
    $lang = $lang ?: upv_lang();
    if ($lang === 'sk') return [];
    if (!isset($cache[$lang])) {
        $f = UPV_DIR . 'i18n/' . preg_replace('/[^a-z]/', '', $lang) . '.php';
        $cache[$lang] = is_file($f) ? (array) include $f : [];
    }
    return $cache[$lang];
}

/** Translate a Slovak string of the plugin; unknown strings stay Slovak. */
function upv_t(string $s): string {
    if ($s === '') return $s;
    $d = upv_dict();
    return $d['strings'][$s] ?? $s;
}

/** Slovak path (/sluzby/seo/) to the current language's path (/services/seo/), query and hash kept. */
function upv_path(string $path): string {
    $d = upv_dict();
    if (!$d || $path === '' || $path[0] !== '/') return $path;
    if (!preg_match('~^([^?#]*)(.*)$~', $path, $m)) return $path;
    $p = '/' . trim($m[1], '/');
    $urls = $d['urls'] ?? [];
    if (isset($urls[$p])) return rtrim($urls[$p], '/') . '/' . $m[2];
    if (preg_match('~^/referencia/([^/]+)$~', $p, $r) && isset($d['refs'][$r[1]])) return '/reference/' . $d['refs'][$r[1]] . '/' . $m[2];
    return $path;
}
function upv_url(string $path): string { return home_url(upv_path($path)); }

/** A post in the current language (WPML), or the original when there is no translation. */
function upv_tr_id(int $id, string $type = 'page'): int {
    return (int) apply_filters('wpml_object_id', $id, $type, true);
}
/** A page by its Slovak path, returned in the current language. */
function upv_page(string $sk_path): ?WP_Post {
    $p = get_page_by_path($sk_path);
    if (!$p) return null;
    return get_post(upv_tr_id($p->ID, 'page')) ?: $p;
}

/* Front-end strings for upv.js and cookie.js. */
add_action('wp_enqueue_scripts', function () {
    $d = upv_dict();
    if (!$d) return;
    $js = 'window.upvLang=' . wp_json_encode(upv_lang()) . ';window.upvT=' . wp_json_encode($d['js'] ?? [], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . ';'
        . 'window.upvU=' . wp_json_encode(['/cookies/' => upv_path('/cookies/'), '/informacna-povinnost-gdpr/' => upv_path('/informacna-povinnost-gdpr/')], JSON_UNESCAPED_SLASHES) . ';';
    foreach (['upv', 'upv-cookie'] as $h) if (wp_script_is($h, 'enqueued')) wp_add_inline_script($h, $js, 'before');
}, 1000);

/* A form submission carries its page language, so replies and errors match it. */
add_filter('rest_pre_dispatch', function ($r, $server, $req) {
    if (str_starts_with($req->get_route(), '/upv/v1/form')) {
        $l = preg_replace('/[^a-z]/', '', strtolower((string) $req->get_param('lang')));
        if ($l && $l !== 'sk') $GLOBALS['upv_lang_override'] = substr($l, 0, 2);
    }
    return $r;
}, 10, 3);

/* While a language lives in a directory (/en/ on the test site), root-relative links written into translated layouts
   (/services/…) get that prefix. With the language on its own domain (www.upvision.digital) nothing changes. */
add_action('template_redirect', function () {
    if (upv_lang() === 'sk' || is_admin() || wp_doing_ajax()) return;
    $pre = rtrim((string) parse_url(home_url('/'), PHP_URL_PATH), '/');
    if ($pre === '' || $pre === '/') return;
    $d = upv_dict();
    $first = [];
    foreach (array_merge(array_values($d['urls'] ?? []), ['/reference/']) as $u) { $s = explode('/', trim($u, '/'))[0]; if ($s !== '') $first[$s] = 1; }
    if (!$first) return;
    $re = '~(\shref=["\'])/(' . implode('|', array_map(fn($s) => preg_quote($s, '~'), array_keys($first))) . ')(?=[/"\'?#])~';
    ob_start(fn($html) => preg_replace($re, '$1' . $pre . '/$2', $html));
}, 0);
