<?php
/**
 * Admin-only: replace this plugin with a new build sent in the request.
 *
 * POST /wp-json/upv/v1/self-update
 *   body: the plugin zip (Content-Type: application/zip), or JSON {"zip_b64": "..."}
 *   query/JSON: sha256 = hex digest of the zip (required, guards against a cut-off upload)
 *
 * The zip must hold exactly one top folder "upvision-site" with upvision-site.php in it.
 * GET returns the running version, so a caller can confirm the update took effect.
 */
if (!defined('ABSPATH')) exit;

function upv_deploy_version(): string {
    if (!function_exists('get_file_data')) return '';
    $d = get_file_data(UPV_DIR . 'upvision-site.php', ['v' => 'Version']);
    return (string) ($d['v'] ?? '');
}

function upv_deploy_check_zip(string $file) {
    if (!class_exists('ZipArchive')) return new WP_Error('upv_no_zip', 'ZipArchive is not available', ['status' => 500]);
    $zip = new ZipArchive();
    if ($zip->open($file) !== true) return new WP_Error('upv_bad_zip', 'Not a readable zip', ['status' => 400]);
    $main = false;
    $version = '';
    for ($i = 0; $i < $zip->numFiles; $i++) {
        $name = (string) $zip->getNameIndex($i);
        if (strpos($name, 'upvision-site/') !== 0 || strpos($name, '..') !== false || strpos($name, '\\') !== false) {
            $zip->close();
            return new WP_Error('upv_bad_zip', 'Unexpected entry: ' . $name, ['status' => 400]);
        }
        if ($name === 'upvision-site/upvision-site.php') {
            $main = true;
            $head = (string) $zip->getFromIndex($i, 4096);
            if (preg_match('/^\s*\*\s*Version:\s*([0-9][0-9A-Za-z.\-]*)/m', $head, $m)) $version = $m[1];
        }
    }
    $zip->close();
    if (!$main || $version === '') return new WP_Error('upv_bad_zip', 'upvision-site/upvision-site.php with a Version header is missing', ['status' => 400]);
    return $version;
}

add_action('rest_api_init', function () {
    $perm = fn() => current_user_can('install_plugins') && current_user_can('activate_plugins');

    register_rest_route('upv/v1', '/self-update', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function () {
        return ['version' => upv_deploy_version()];
    }]);

    register_rest_route('upv/v1', '/self-update', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $b64 = (string) $r->get_param('zip_b64');
        $data = $b64 !== '' ? base64_decode($b64, true) : $r->get_body();
        if (!is_string($data) || strlen($data) < 1000) return new WP_Error('upv_no_zip', 'No zip in the request', ['status' => 400]);
        $want = strtolower((string) $r->get_param('sha256'));
        if (!preg_match('/^[0-9a-f]{64}$/', $want) || !hash_equals($want, hash('sha256', $data))) {
            return new WP_Error('upv_bad_hash', 'sha256 is missing or does not match the zip', ['status' => 400]);
        }

        require_once ABSPATH . 'wp-admin/includes/file.php';
        require_once ABSPATH . 'wp-admin/includes/plugin.php';
        require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
        require_once ABSPATH . 'wp-admin/includes/misc.php';

        $tmp = wp_tempnam('upvision-site.zip');
        if (!$tmp || file_put_contents($tmp, $data) === false) return new WP_Error('upv_tmp', 'Could not write a temporary file', ['status' => 500]);
        $new = upv_deploy_check_zip($tmp);
        if (is_wp_error($new)) { @unlink($tmp); return $new; }

        $before = upv_deploy_version();
        $skin = new WP_Ajax_Upgrader_Skin();
        $up = new Plugin_Upgrader($skin);
        $res = $up->install($tmp, ['overwrite_package' => true]);
        @unlink($tmp);
        if (is_wp_error($res)) return $res;
        if (!$res) return new WP_Error('upv_install_failed', implode(' | ', (array) $skin->get_error_messages()), ['status' => 500]);

        wp_clean_plugins_cache();
        if (function_exists('opcache_reset')) @opcache_reset();
        $purged = function_exists('upv_cache_purge') ? upv_cache_purge(true) : 0;
        return ['from' => $before, 'to' => $new, 'purged' => $purged];
    }]);
});
