<?php
if (!defined('ABSPATH')) exit;

function upv_labels(string $plural, string $singular, string $add): array {
    return [
        'name' => $plural, 'menu_name' => $plural, 'singular_name' => $singular,
        'add_new' => $add, 'add_new_item' => $add, 'edit_item' => "Upraviť: $singular",
        'new_item' => $add, 'view_item' => "Zobraziť: $singular", 'all_items' => "Všetky: $plural",
        'search_items' => "Hľadať", 'not_found' => 'Nič sa nenašlo', 'not_found_in_trash' => 'Kôš je prázdny',
    ];
}

function upv_register_content_types(): void {
    register_post_type('upv_referencia', [
        'labels' => upv_labels('Referencie', 'Referencia', 'Pridať referenciu'),
        'public' => true, 'show_in_rest' => true, 'menu_position' => 6, 'menu_icon' => 'dashicons-awards',
        'has_archive' => false, 'rewrite' => ['slug' => 'referencia', 'with_front' => false],
        'supports' => ['title', 'editor', 'excerpt', 'thumbnail', 'custom-fields', 'page-attributes', 'revisions'],
    ]);
    register_taxonomy('upv_obor', ['upv_referencia'], [
        'labels' => ['name' => 'Oblasti', 'singular_name' => 'Oblasť', 'menu_name' => 'Oblasti'],
        'public' => false, 'show_ui' => true, 'show_in_rest' => true, 'hierarchical' => true, 'show_admin_column' => true,
    ]);
    register_post_type('upv_video', [
        'labels' => upv_labels('Videá', 'Video', 'Pridať video'),
        'public' => false, 'show_ui' => true, 'show_in_rest' => true, 'menu_position' => 7, 'menu_icon' => 'dashicons-format-video',
        'supports' => ['title', 'thumbnail', 'custom-fields', 'page-attributes'],
    ]);
    register_post_type('upv_kariera', [
        'labels' => upv_labels('Kariéra', 'Pracovná ponuka', 'Pridať ponuku'),
        'public' => true, 'show_in_rest' => true, 'menu_position' => 8, 'menu_icon' => 'dashicons-groups',
        'has_archive' => false, 'rewrite' => ['slug' => 'pracovna-pozicia', 'with_front' => false],
        'supports' => ['title', 'editor', 'excerpt', 'custom-fields', 'revisions'],
    ]);
    $meta = [
        'post' => ['upv_minutes' => 'integer', 'upv_source_image' => 'string'],
        'upv_referencia' => ['upv_client' => 'string', 'upv_service' => 'string', 'upv_stat' => 'string', 'upv_stat_label' => 'string', 'upv_url' => 'string', 'upv_source_image' => 'string'],
        'upv_video' => ['upv_video_url' => 'string', 'upv_client' => 'string', 'upv_reach' => 'string', 'upv_source_image' => 'string'],
        'upv_kariera' => ['upv_location' => 'string', 'upv_type' => 'string', 'upv_open' => 'boolean'],
    ];
    foreach ($meta as $type => $fields) foreach ($fields as $key => $kind) {
        register_post_meta($type, $key, ['type' => $kind, 'single' => true, 'show_in_rest' => true, 'auth_callback' => fn() => current_user_can('edit_posts')]);
    }
}
add_action('init', 'upv_register_content_types');

/* Plain-language field boxes in the editor for the custom fields, so nobody has to know meta keys. */
add_action('add_meta_boxes', function () {
    $boxes = [
        'post' => ['upv_minutes' => 'Čas čítania (min)'],
        'upv_referencia' => ['upv_client' => 'Klient', 'upv_service' => 'Služba (krátko, napr. „Web a integrácie")', 'upv_stat' => 'Výsledok – číslo (napr. 160+)', 'upv_stat_label' => 'Výsledok – popis', 'upv_url' => 'Web klienta (URL)'],
        'upv_video' => ['upv_video_url' => 'Adresa videa (MP4 z knižnice médií)', 'upv_client' => 'Klient', 'upv_reach' => 'Dosah (napr. 120 000)'],
        'upv_kariera' => ['upv_location' => 'Miesto práce', 'upv_type' => 'Typ úväzku'],
    ];
    $boxes = apply_filters('upv_admin_fields', $boxes);
    foreach ($boxes as $type => $fields) {
        add_meta_box('upv_fields', 'Údaje', function ($post) use ($fields) {
            wp_nonce_field('upv_fields', 'upv_fields_nonce');
            echo '<table class="form-table" role="presentation">';
            foreach ($fields as $key => $label) {
                printf('<tr><th><label for="%1$s">%2$s</label></th><td><input class="regular-text" id="%1$s" name="%1$s" value="%3$s"></td></tr>', esc_attr($key), esc_html($label), esc_attr((string) get_post_meta($post->ID, $key, true)));
            }
            echo '</table>';
        }, $type, 'normal', 'high');
    }
});
add_action('save_post', function ($id) {
    if (!isset($_POST['upv_fields_nonce']) || !wp_verify_nonce($_POST['upv_fields_nonce'], 'upv_fields')) return;
    if (defined('DOING_AUTOSAVE') && DOING_AUTOSAVE) return;
    if (!current_user_can('edit_post', $id)) return;
    foreach (['upv_minutes', 'upv_client', 'upv_service', 'upv_stat', 'upv_stat_label', 'upv_url', 'upv_video_url', 'upv_reach', 'upv_location', 'upv_type'] as $key) {
        if (isset($_POST[$key])) update_post_meta($id, $key, sanitize_text_field(wp_unslash($_POST[$key])));
    }
});
