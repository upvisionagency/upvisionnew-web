<?php
/**
 * UPVISION page cache (installed by the "UPVISION web" plugin; remove with POST /wp-json/upv/v1/cache-setup {"enable":false}).
 * Runs inside PHP, after the site's auto_prepend_file, so any gate in front of the site still applies.
 * Anonymous GET requests get a stored copy of the page; logged-in users, forms, REST and admin are never cached.
 */
if (!defined('ABSPATH') || PHP_SAPI === 'cli') return;
/* Ukrainian lives at /ua/ (country code) while WPML's language directory stays "uk": old /uk/ addresses get a 301,
   /ua/ requests are handed to WordPress as /uk/. The cache below still keys on the visitor's /ua/ address. */
$GLOBALS['upv_req_uri'] = $_SERVER['REQUEST_URI'] ?? '/';
if (preg_match('#^/uk(?=/|\?|$)#', $GLOBALS['upv_req_uri']) && in_array($_SERVER['REQUEST_METHOD'] ?? 'GET', ['GET', 'HEAD'], true)) {
    header('Location: https://' . preg_replace('/[^a-z0-9.\-:]/i', '', $_SERVER['HTTP_HOST'] ?? 'www.upvision.sk') . '/ua' . substr($GLOBALS['upv_req_uri'], 3), true, 301);
    header('Cache-Control: public, max-age=86400');
    exit;
}
if (preg_match('#^/ua(?=/|\?|$)#', $GLOBALS['upv_req_uri'])) { $_SERVER['REQUEST_URI'] = '/uk' . substr($GLOBALS['upv_req_uri'], 3); $GLOBALS['upv_ua'] = true; }
(function () {
    $method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
    if ($method !== 'GET' && $method !== 'HEAD') return;
    $uri = $GLOBALS['upv_req_uri'] ?? ($_SERVER['REQUEST_URI'] ?? '/');
    $path = (string) parse_url($uri, PHP_URL_PATH);
    if ($path === '' || preg_match('#^/(wp-admin|wp-json|wp-login|wp-cron|xmlrpc|wp-content|wp-includes)|\.(php|xml|xsl|txt)$|/feed/?$#', $path)) return;
    $anon = false;
    parse_str((string) ($_SERVER['QUERY_STRING'] ?? ''), $q);
    if (isset($q['upv_anon'])) { $anon = true; unset($q['upv_anon']); }
    foreach (array_keys($q) as $k) if (preg_match('/^(utm_|gclid|gbraid|wbraid|fbclid|msclkid|_gl$)/', $k)) unset($q[$k]);
    if ($q) return;
    foreach (array_keys($_COOKIE) as $k) {
        if (preg_match('/^(wordpress_logged_in|wordpress_sec|wp-postpass|comment_author|wordpress_no_cache)/', $k)) {
            if (!$anon) return;
            unset($_COOKIE[$k]); // view the page exactly as a visitor does
        }
    }
    $host = strtolower(preg_replace('/[^a-z0-9.\-]/i', '', $_SERVER['HTTP_HOST'] ?? ''));
    $dir = WP_CONTENT_DIR . '/cache/upv-pages';
    $file = $dir . '/' . md5($host . $path) . '.html';
    $ttl = 12 * 3600;
    if (is_file($file) && (time() - filemtime($file)) < $ttl) {
        header('Content-Type: text/html; charset=UTF-8');
        header('Cache-Control: no-cache, must-revalidate, max-age=0');
        header('X-Upv-Cache: HIT');
        header('Vary: Accept-Encoding');
        if ($method === 'GET') readfile($file);
        exit;
    }
    header('X-Upv-Cache: MISS');
    ob_start(function ($html) use ($dir, $file, $host) {
        if (defined('DONOTCACHEPAGE') || http_response_code() !== 200 || strlen($html) < 2000 || stripos($html, '</html>') === false) return $html;
        if (function_exists('is_user_logged_in') && is_user_logged_in()) return $html;
        // Never keep a copy that links the site's own files over plain http: browsers on https block them.
        if ($host !== '' && function_exists('get_option') && stripos((string) get_option('home'), 'https://') === 0 && strpos($html, 'http://' . $host . '/wp-') !== false) return $html;
        foreach (headers_list() as $h) {
            if (stripos($h, 'Content-Type:') === 0 && stripos($h, 'text/html') === false) return $html;
            if (stripos($h, 'Set-Cookie:') === 0) return $html;
        }
        if (!is_dir($dir)) @mkdir($dir, 0755, true);
        $tmp = $file . '.' . getmypid() . '.tmp';
        if (@file_put_contents($tmp, $html . "\n<!-- upv-cache " . gmdate('c') . " -->")) @rename($tmp, $file);
        return $html;
    });
})();
