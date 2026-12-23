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
    if ($path === '' || preg_match('#^/(wp-admin|wp-json|wp-login|wp-cron|xmlrpc|wp-content|wp-includes)|\.php$#', $path)) return;
    // Sitemaps, llms.txt and the feed are built by WordPress on every request; crawlers ask for them all the time, so they get a stored copy too.
    $kind = 'html';
    if (preg_match('#sitemap[^/]*\.xml$#', $path)) $kind = 'xml';
    elseif (preg_match('#/llms(-full)?\.txt$#', $path)) $kind = 'txt';
    elseif (preg_match('#/feed/?$#', $path)) $kind = 'feed';
    elseif (preg_match('#\.(xml|xsl|txt)$#', $path)) return;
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
    $file = $dir . '/' . md5($host . $path) . '.' . $kind;
    $ttl = 7 * 86400; // content changes mark every copy as outdated (see upv_cache_purge), so a copy may live long
    $mtime = is_file($file) ? (int) filemtime($file) : 0;
    $purged = is_file($dir . '/.purged') ? (int) filemtime($dir . '/.purged') : 0;
    $warm = isset($_SERVER['HTTP_X_UPV_WARM']);
    $serve = $mtime && (time() - $mtime) < $ttl && !$warm;
    $stale = $serve && $mtime <= $purged;
    // An outdated copy is still handed to search and AI crawlers (they must never wait for WordPress); the warmer rebuilds it
    // within minutes. People always get a freshly built page after a change.
    if ($stale && !preg_match('/bot|crawl|spider|slurp|GoogleOther|Google-|lighthouse|facebookexternalhit/i', (string) ($_SERVER['HTTP_USER_AGENT'] ?? ''))) $serve = false;
    if ($serve) {
        $types = ['html' => 'text/html; charset=UTF-8', 'xml' => 'text/xml; charset=UTF-8', 'txt' => 'text/plain; charset=UTF-8', 'feed' => 'application/rss+xml; charset=UTF-8'];
        header('Content-Type: ' . $types[$kind]);
        header('Cache-Control: no-cache, must-revalidate, max-age=0');
        header('X-Upv-Cache: ' . ($stale ? 'STALE' : 'HIT'));
        header('Vary: Accept-Encoding');
        header('Last-Modified: ' . gmdate('D, d M Y H:i:s', $mtime) . ' GMT');
        if ($kind === 'xml') header('X-Robots-Tag: noindex, follow');
        $ims = isset($_SERVER['HTTP_IF_MODIFIED_SINCE']) ? strtotime((string) $_SERVER['HTTP_IF_MODIFIED_SINCE']) : false;
        if ($ims && $ims >= $mtime) { http_response_code(304); exit; }
        if ($method === 'GET') readfile($file);
        exit;
    }
    header('X-Upv-Cache: MISS');
    ob_start(function ($html) use ($dir, $file, $host, $kind) {
        if (defined('DONOTCACHEPAGE') || http_response_code() !== 200) return $html;
        if (function_exists('is_user_logged_in') && is_user_logged_in()) return $html;
        if ($kind === 'html') {
            if (strlen($html) < 2000 || stripos($html, '</html>') === false) return $html;
            // Never keep a copy that links the site's own files over plain http: browsers on https block them.
            if ($host !== '' && function_exists('get_option') && stripos((string) get_option('home'), 'https://') === 0 && strpos($html, 'http://' . $host . '/wp-') !== false) return $html;
        } elseif (strlen($html) < 100 || ($kind !== 'txt' && stripos($html, '<?xml') === false) || ($kind === 'txt' && stripos($html, '<html') !== false)) return $html;
        $want = ['html' => 'text/html', 'xml' => 'xml', 'txt' => 'text/plain', 'feed' => 'xml'][$kind];
        foreach (headers_list() as $h) {
            if (stripos($h, 'Content-Type:') === 0 && stripos($h, $want) === false) return $html;
            if (stripos($h, 'Set-Cookie:') === 0) return $html;
        }
        if (!is_dir($dir)) @mkdir($dir, 0755, true);
        $tmp = $file . '.' . getmypid() . '.tmp';
        if (@file_put_contents($tmp, $kind === 'html' ? $html . "\n<!-- upv-cache " . gmdate('c') . " -->" : $html)) @rename($tmp, $file);
        return $html;
    });
})();
