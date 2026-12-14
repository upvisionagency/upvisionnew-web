<?php
/*
 * Site icon as PNG files (WordPress' own site icon goes through our WebP conversion, and Apple touch icons need PNG).
 *   POST /upv/v1/favicon {url}  -> downloads a square PNG, writes uploads/upv-favicon/favicon-{32,180,192,270,512}.png
 * The <link> tags then point at these files instead of WordPress' site icon sizes.
 */
if (!defined('ABSPATH')) exit;

const UPV_FAV_SIZES = [32, 180, 192, 270, 512];

function upv_fav_dir(): array {
    $u = wp_upload_dir(null, false);
    return [$u['basedir'] . '/upv-favicon', $u['baseurl'] . '/upv-favicon'];
}

add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/favicon', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $url = esc_url_raw((string) $r->get_param('url'));
        if (!preg_match('#^https://#', $url)) return new WP_Error('bad_url', 'HTTPS URL of a PNG expected', ['status' => 400]);
        require_once ABSPATH . 'wp-admin/includes/file.php';
        $tmp = download_url($url, 60);
        if (is_wp_error($tmp)) return $tmp;
        $info = @getimagesize($tmp);
        if (!$info || $info['mime'] !== 'image/png' || $info[0] !== $info[1]) { @unlink($tmp); return new WP_Error('bad_image', 'Square PNG expected', ['status' => 400]); }
        [$dir, $base] = upv_fav_dir();
        wp_mkdir_p($dir);
        $out = [];
        $keepPng = fn() => [];  // our WebP conversion (perf.php) must not touch these files
        add_filter('image_editor_output_format', $keepPng, 99);
        foreach (UPV_FAV_SIZES as $s) {
            $ed = wp_get_image_editor($tmp);
            if (is_wp_error($ed)) { remove_filter('image_editor_output_format', $keepPng, 99); @unlink($tmp); return $ed; }
            $ed->resize($s, $s, true);
            $saved = $ed->save("$dir/favicon-$s.png", 'image/png');
            if (is_wp_error($saved)) { remove_filter('image_editor_output_format', $keepPng, 99); @unlink($tmp); return $saved; }
            $out[$s] = "$base/favicon-$s.png";
        }
        remove_filter('image_editor_output_format', $keepPng, 99);
        @unlink($tmp);
        update_option('upv_favicon', ['v' => time(), 'files' => $out], true);
        if (function_exists('upv_cache_purge')) upv_cache_purge();
        return $out;
    }]);
});

/* Replace WordPress' site icon tags with ours when they exist. */
add_filter('site_icon_meta_tags', function ($tags) {
    $f = get_option('upv_favicon');
    if (empty($f['files'])) return $tags;
    $v = '?v=' . (int) $f['v'];
    $u = fn($s) => esc_url($f['files'][$s] . $v);
    return [
        '<link rel="icon" href="' . $u(32) . '" sizes="32x32" type="image/png" />',
        '<link rel="icon" href="' . $u(192) . '" sizes="192x192" type="image/png" />',
        '<link rel="apple-touch-icon" href="' . $u(180) . '" />',
        '<meta name="msapplication-TileImage" content="' . $u(270) . '" />',
    ];
});
/* Browsers that ask for /favicon.ico directly get the 32 px PNG. */
add_filter('get_site_icon_url', function ($url, $size) {
    $f = get_option('upv_favicon');
    if (empty($f['files'])) return $url;
    $pick = 512;
    foreach (UPV_FAV_SIZES as $s) if ($s >= $size) { $pick = $s; break; }
    return $f['files'][$pick];
}, 10, 2);
