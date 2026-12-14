<?php
/* One-off content import from the previous site (admin only). Safe to run again: items are matched by slug. */
if (!defined('ABSPATH')) exit;

add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/import', [
        'methods' => 'POST',
        'permission_callback' => fn() => current_user_can('manage_options'),
        'callback' => 'upv_import',
    ]);
});

function upv_sideload(string $url, int $parent = 0, string $alt = ''): int {
    if (!$url) return 0;
    $found = get_posts(['post_type' => 'attachment', 'post_status' => 'any', 'fields' => 'ids', 'numberposts' => 1, 'meta_key' => 'upv_source_url', 'meta_value' => $url]);
    if ($found) return (int) $found[0];
    require_once ABSPATH . 'wp-admin/includes/media.php';
    require_once ABSPATH . 'wp-admin/includes/file.php';
    require_once ABSPATH . 'wp-admin/includes/image.php';
    $id = media_sideload_image($url, $parent, $alt ?: null, 'id');
    if (is_wp_error($id)) return 0;
    update_post_meta($id, 'upv_source_url', $url);
    if ($alt) update_post_meta($id, '_wp_attachment_image_alt', $alt);
    return (int) $id;
}

function upv_inline(string $text): string {
    $out = esc_html($text);
    return preg_replace_callback('~https?://[^\s<]+~', fn($m) => '<a href="' . esc_url(rtrim($m[0], '.,;)')) . '" target="_blank" rel="noopener">' . $m[0] . '</a>', $out);
}

function upv_rich(string $html): string {
    return wp_kses($html, ['a' => ['href' => true, 'target' => true, 'rel' => true], 'strong' => [], 'b' => [], 'em' => [], 'i' => [], 'code' => [], 'br' => []]);
}

/** Article blocks from the previous site become regular editor blocks, so they stay editable in wp-admin. */
function upv_blocks_to_html(array $blocks, int $parent): string {
    $out = [];
    foreach ($blocks as $b) {
        $t = $b['t'] ?? '';
        if ($t === 'p') {
            $inner = !empty($b['html']) ? upv_rich($b['html']) : upv_inline($b['text'] ?? '');
            $out[] = "<!-- wp:paragraph -->\n<p>$inner</p>\n<!-- /wp:paragraph -->";
        } elseif ($t === 'h2' || $t === 'h3') {
            $lvl = $t === 'h2' ? 2 : 3;
            $attr = $lvl === 3 ? ' {"level":3}' : '';
            $out[] = "<!-- wp:heading$attr -->\n<h$lvl class=\"wp-block-heading\">" . esc_html($b['text'] ?? '') . "</h$lvl>\n<!-- /wp:heading -->";
        } elseif ($t === 'ul' || $t === 'ol') {
            $items = '';
            foreach (($b['items'] ?? []) as $i => $item) {
                $inner = !empty($b['html'][$i]) ? upv_rich($b['html'][$i]) : upv_inline($item);
                $items .= "<!-- wp:list-item -->\n<li>$inner</li>\n<!-- /wp:list-item -->";
            }
            $attr = $t === 'ol' ? ' {"ordered":true}' : '';
            $out[] = "<!-- wp:list$attr -->\n<$t class=\"wp-block-list\">$items</$t>\n<!-- /wp:list -->";
        } elseif ($t === 'quote') {
            $out[] = "<!-- wp:quote -->\n<blockquote class=\"wp-block-quote\"><!-- wp:paragraph -->\n<p>" . esc_html($b['text'] ?? '') . "</p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->";
        } elseif ($t === 'image') {
            $id = upv_sideload($b['src'] ?? '', $parent, $b['alt'] ?? '');
            $src = $id ? wp_get_attachment_image_url($id, 'large') : ($b['src'] ?? '');
            $attr = $id ? ' {"id":' . $id . ',"sizeSlug":"large"}' : '';
            $cls = $id ? " wp-image-$id" : '';
            $out[] = "<!-- wp:image$attr -->\n<figure class=\"wp-block-image size-large\"><img src=\"" . esc_url($src) . '" alt="' . esc_attr($b['alt'] ?? '') . "\" class=\"$cls\"/></figure>\n<!-- /wp:image -->";
        } elseif ($t === 'table') {
            $head = '';
            if (!empty($b['head'])) $head = '<thead><tr>' . implode('', array_map(fn($c) => '<th>' . esc_html($c) . '</th>', $b['head'])) . '</tr></thead>';
            $rows = implode('', array_map(fn($r) => '<tr>' . implode('', array_map(fn($c) => '<td>' . esc_html($c) . '</td>', $r)) . '</tr>', $b['rows'] ?? []));
            $out[] = "<!-- wp:table -->\n<figure class=\"wp-block-table\"><table>$head<tbody>$rows</tbody></table></figure>\n<!-- /wp:table -->";
        } elseif ($t === 'dl') {
            foreach (($b['items'] ?? []) as $item) {
                $out[] = "<!-- wp:paragraph -->\n<p><strong>" . esc_html($item['term'] ?? '') . '</strong> ' . esc_html($item['text'] ?? '') . "</p>\n<!-- /wp:paragraph -->";
            }
        }
    }
    return implode("\n\n", $out);
}

function upv_import(WP_REST_Request $req) {
    @set_time_limit(300);
    $type = $req->get_param('type');
    $items = (array) $req->get_param('items');
    $done = [];
    foreach ($items as $it) {
        $slug = sanitize_title($it['slug'] ?? '');
        if (!$slug) continue;
        $post_type = $type === 'article' ? 'post' : ($type === 'reference' ? 'upv_referencia' : ($type === 'video' ? 'upv_video' : ''));
        if (!$post_type) return new WP_Error('upv_type', 'Unknown type', ['status' => 400]);
        $existing = get_posts(['post_type' => $post_type, 'name' => $slug, 'post_status' => 'any', 'numberposts' => 1, 'fields' => 'ids']);
        $id = $existing ? (int) $existing[0] : 0;
        $data = [
            'ID' => $id, 'post_type' => $post_type, 'post_status' => 'publish', 'post_name' => $slug,
            'post_title' => wp_strip_all_tags($it['title'] ?? $slug), 'post_excerpt' => sanitize_textarea_field($it['excerpt'] ?? ''),
            'menu_order' => (int) ($it['order'] ?? 0),
        ];
        if (!empty($it['date'])) { $data['post_date_gmt'] = gmdate('Y-m-d H:i:s', strtotime($it['date'])); $data['post_date'] = get_date_from_gmt($data['post_date_gmt']); }
        $id = $id ? wp_update_post($data, true) : wp_insert_post($data, true);
        if (is_wp_error($id)) { $done[] = ['slug' => $slug, 'error' => $id->get_error_message()]; continue; }
        if (isset($it['body'])) wp_update_post(['ID' => $id, 'post_content' => upv_blocks_to_html((array) $it['body'], $id)]);
        if (!empty($it['topics']) && $post_type === 'post') {
            $cats = [];
            foreach ((array) $it['topics'] as $topic) {
                $term = term_exists($topic, 'category') ?: wp_insert_term($topic, 'category');
                if (!is_wp_error($term)) $cats[] = (int) $term['term_id'];
            }
            wp_set_post_categories($id, $cats);
        }
        if (!empty($it['areas']) && $post_type === 'upv_referencia') wp_set_object_terms($id, array_values((array) $it['areas']), 'upv_obor');
        foreach ((array) ($it['meta'] ?? []) as $k => $v) if (str_starts_with($k, 'upv_')) update_post_meta($id, $k, is_scalar($v) ? $v : wp_slash(wp_json_encode($v, JSON_UNESCAPED_UNICODE)));
        if (!empty($it['image'])) {
            $img = upv_sideload($it['image'], $id, $it['title'] ?? '');
            if ($img) set_post_thumbnail($id, $img);
        }
        if (!empty($it['video'])) {
            $vid = upv_sideload_file($it['video'], $id);
            if ($vid) update_post_meta($id, 'upv_video_url', wp_get_attachment_url($vid));
        }
        $done[] = ['slug' => $slug, 'id' => $id];
    }
    return ['done' => $done];
}

/** Non-image media (videos) are copied into the media library the same way. */
function upv_sideload_file(string $url, int $parent = 0): int {
    $found = get_posts(['post_type' => 'attachment', 'post_status' => 'any', 'fields' => 'ids', 'numberposts' => 1, 'meta_key' => 'upv_source_url', 'meta_value' => $url]);
    if ($found) return (int) $found[0];
    require_once ABSPATH . 'wp-admin/includes/media.php';
    require_once ABSPATH . 'wp-admin/includes/file.php';
    require_once ABSPATH . 'wp-admin/includes/image.php';
    $tmp = download_url($url, 300);
    if (is_wp_error($tmp)) return 0;
    $file = ['name' => basename(parse_url($url, PHP_URL_PATH)), 'tmp_name' => $tmp];
    $id = media_handle_sideload($file, $parent);
    if (is_wp_error($id)) { @unlink($tmp); return 0; }
    update_post_meta($id, 'upv_source_url', $url);
    return (int) $id;
}
