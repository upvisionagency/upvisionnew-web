<?php
/**
 * Moves files still served from Lovable (upvisionnew.lovable.app/__l5e/...) into the WordPress media library
 * and points every page, template and field at the new address. Admin only, one file per request.
 *   GET  /upv/v1/lovable-media            -> list of Lovable URLs still in use
 *   POST /upv/v1/lovable-media {url}      -> download one into media, replace it everywhere
 */
if (!defined('ABSPATH')) exit;

function upv_lovable_urls(): array {
    global $wpdb;
    // Only places a visitor sees: page/template layouts and fields of non-attachment posts (attachments keep their source address as a note).
    $rows = $wpdb->get_col("SELECT m.meta_value FROM {$wpdb->postmeta} m JOIN {$wpdb->posts} p ON p.ID = m.post_id WHERE p.post_type <> 'attachment' AND m.meta_key NOT LIKE '\\_upv\\_src%' AND m.meta_key NOT LIKE '\\_upv\\_source%' AND m.meta_value LIKE '%lovable.app%'");
    $rows = array_merge($rows, $wpdb->get_col("SELECT post_content FROM {$wpdb->posts} WHERE post_content LIKE '%lovable.app%' AND post_status IN ('publish','private','draft')"));
    $urls = [];
    foreach ($rows as $v) {
        $v = str_replace('\\/', '/', (string) $v);
        if (preg_match_all('#https://upvisionnew\.lovable\.app/__l5e/[^"\'\s)\\\\<>]+#', $v, $m)) foreach ($m[0] as $u) $urls[$u] = true;
    }
    return array_keys($urls);
}
/* An attachment already made from this source URL (by the migration or by the content import). */
function upv_media_by_source(string $url): int {
    foreach (['_upv_source', 'upv_source_url'] as $k) {
        $ids = get_posts(['post_type' => 'attachment', 'post_status' => 'any', 'fields' => 'ids', 'numberposts' => 1, 'meta_key' => $k, 'meta_value' => $url]);
        if ($ids) return (int) $ids[0];
    }
    return 0;
}
function upv_replace_everywhere(string $from, string $to): int {
    global $wpdb;
    $n = 0;
    foreach ([[$from, $to], [str_replace('/', '\\/', $from), str_replace('/', '\\/', $to)]] as [$a, $b]) {
        $ids = $wpdb->get_results($wpdb->prepare("SELECT meta_id, post_id, meta_key, meta_value FROM {$wpdb->postmeta} WHERE meta_value LIKE %s", '%' . $wpdb->esc_like($a) . '%'));
        foreach ($ids as $r) {
            $val = maybe_unserialize($r->meta_value);
            if (is_string($val)) $new = str_replace($a, $b, $val);
            else $new = map_deep($val, fn($x) => is_string($x) ? str_replace($a, $b, $x) : $x);
            $wpdb->update($wpdb->postmeta, ['meta_value' => maybe_serialize($new)], ['meta_id' => $r->meta_id]);
            clean_post_cache((int) $r->post_id);
            $n++;
        }
        $n += (int) $wpdb->query($wpdb->prepare("UPDATE {$wpdb->posts} SET post_content = REPLACE(post_content, %s, %s) WHERE post_content LIKE %s", $a, $b, '%' . $wpdb->esc_like($a) . '%'));
    }
    return $n;
}
add_action('rest_api_init', function () {
    $perm = fn() => current_user_can('manage_options');
    register_rest_route('upv/v1', '/lovable-media', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function () {
        global $wpdb;
        return ['urls' => upv_lovable_urls(), 'keys' => $wpdb->get_results("SELECT p.post_type, m.meta_key, COUNT(*) n FROM {$wpdb->postmeta} m JOIN {$wpdb->posts} p ON p.ID = m.post_id WHERE m.meta_value LIKE '%lovable.app%' GROUP BY p.post_type, m.meta_key")];
    }]);
    register_rest_route('upv/v1', '/lovable-media', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function (WP_REST_Request $r) {
        $url = (string) $r->get_param('url');
        if (!preg_match('#^https://upvisionnew\.lovable\.app/__l5e/#', $url)) return new WP_Error('bad_url', 'Only Lovable files', ['status' => 400]);
        require_once ABSPATH . 'wp-admin/includes/file.php';
        require_once ABSPATH . 'wp-admin/includes/media.php';
        require_once ABSPATH . 'wp-admin/includes/image.php';
        @set_time_limit(300);
        $name = basename((string) parse_url($url, PHP_URL_PATH));
        $existing = upv_media_by_source($url);
        if ($existing) { $id = $existing; }
        else {
            $tmp = download_url($url, 280);
            if (is_wp_error($tmp)) return $tmp;
            $id = media_handle_sideload(['name' => $name, 'tmp_name' => $tmp], 0);
            if (is_wp_error($id)) { @unlink($tmp); return $id; }
            update_post_meta($id, '_upv_source', $url);
        }
        $new = wp_get_attachment_url($id);
        $n = upv_replace_everywhere($url, $new);
        if (class_exists('\Elementor\Plugin')) \Elementor\Plugin::$instance->files_manager->clear_cache();
        if (function_exists('upv_cache_purge')) upv_cache_purge();
        return ['id' => $id, 'url' => $new, 'replaced' => $n, 'bytes' => filesize(get_attached_file($id))];
    }]);
});

/* Admins may add SVG files (our own logos); everyone else cannot. */
add_filter('upload_mimes', function ($m) { if (current_user_can('manage_options')) $m['svg'] = 'image/svg+xml'; return $m; });
add_filter('wp_check_filetype_and_ext', function ($d, $file, $filename) {
    if (current_user_can('manage_options') && strtolower(pathinfo($filename, PATHINFO_EXTENSION)) === 'svg') {
        $head = (string) @file_get_contents($file, false, null, 0, 2048);
        if (stripos($head, '<svg') !== false && stripos($head, '<script') === false) return ['ext' => 'svg', 'type' => 'image/svg+xml', 'proper_filename' => $filename];
    }
    return $d;
}, 10, 3);
