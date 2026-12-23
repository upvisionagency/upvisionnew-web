<?php
/**
 * Plugin Name: UPVISION web
 * Description: Obsahové sekcie (Články, Referencie, Videá, Kariéra), šablóny článkov a referencií, štýly a skripty webu, import obsahu z pôvodného webu.
 * Version: 1.5.13
 * Author: upvision.s.r.o.
 * Text Domain: upvision
 * Requires PHP: 8.0
 */
if (!defined('ABSPATH')) exit;

define('UPV_VER', '1.5.3');
define('UPV_DIR', plugin_dir_path(__FILE__));
define('UPV_URL', plugin_dir_url(__FILE__));

require UPV_DIR . 'includes/i18n.php';
require UPV_DIR . 'includes/content-types.php';
require UPV_DIR . 'includes/render.php';
require UPV_DIR . 'includes/import.php';
require UPV_DIR . 'includes/media-migrate.php';
require UPV_DIR . 'includes/listings.php';
require UPV_DIR . 'includes/case-study.php';
require UPV_DIR . 'includes/seo.php';
require UPV_DIR . 'includes/geo.php';
require UPV_DIR . 'includes/consent.php';
require UPV_DIR . 'includes/typography.php';
require UPV_DIR . 'includes/thanks.php';
require UPV_DIR . 'includes/quick.php';
require UPV_DIR . 'includes/forms.php';
require UPV_DIR . 'includes/mailchimp.php';
require UPV_DIR . 'includes/jobs.php';
require UPV_DIR . 'includes/perf.php';
require UPV_DIR . 'includes/translate.php';
require UPV_DIR . 'includes/favicon.php';
require UPV_DIR . 'includes/links.php';
require UPV_DIR . 'includes/faq-auto.php';
require UPV_DIR . 'includes/boost.php';
// includes/ai-setup.php sa nenacitava: obsah bol 23 Dec 2026 nahraty priamo cez REST.

register_activation_hook(__FILE__, function () {
    upv_register_content_types();
    if (get_option('permalink_structure') !== '/%postname%/') update_option('permalink_structure', '/%postname%/');
    flush_rewrite_rules();
});
register_deactivation_hook(__FILE__, 'flush_rewrite_rules');

/* Site-wide styles and behaviour shared by Elementor pages and the PHP templates. */
add_action('wp_enqueue_scripts', function () {
    wp_enqueue_style('upv-fonts', 'https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap', [], null);
    // Load after Elementor's own CSS, otherwise its generic .e-con rules win over ours at equal specificity.
    $deps = array_values(array_filter(['elementor-frontend', 'hello-elementor', 'hello-elementor-theme-style'], fn($h) => wp_style_is($h, 'registered')));
    wp_enqueue_style('upv', UPV_URL . 'assets/upv.css', $deps, (string) filemtime(UPV_DIR . 'assets/upv.css'));
    wp_enqueue_style('upv-templates', UPV_URL . 'assets/templates.css', ['upv'], (string) filemtime(UPV_DIR . 'assets/templates.css'));
    wp_enqueue_script('upv', UPV_URL . upv_asset_js('upv'), [], (string) filemtime(UPV_DIR . upv_asset_js('upv')), ['in_footer' => true, 'strategy' => 'defer']);
}, 999);

/* Templates for articles and references; header and footer still come from the site templates. */
add_filter('template_include', function ($template) {
    if (is_singular('post')) return UPV_DIR . 'templates/single-post.php';
    if (is_singular('upv_referencia')) return UPV_DIR . 'templates/single-referencia.php';
    if (is_singular('upv_kariera')) return UPV_DIR . 'templates/single-kariera.php';
    if (is_404()) return UPV_DIR . 'templates/404.php';
    if (is_category()) return UPV_DIR . 'templates/category.php';
    return $template;
}, 99);

/* Admin wording: posts are "Články". */
add_action('init', function () {
    global $wp_post_types;
    if (empty($wp_post_types['post'])) return;
    $l = $wp_post_types['post']->labels;
    $l->name = $l->menu_name = $l->name_admin_bar = 'Články';
    $l->singular_name = 'Článok';
    $l->add_new = $l->add_new_item = 'Pridať článok';
    $l->edit_item = 'Upraviť článok';
    $l->all_items = 'Všetky články';
    $l->search_items = 'Hľadať články';
}, 20);

/* No comments anywhere (spam surface, not used on the site). */
add_action('init', function () {
    foreach (get_post_types() as $type) { remove_post_type_support($type, 'comments'); remove_post_type_support($type, 'trackbacks'); }
}, 100);
add_filter('comments_open', '__return_false', 20);
add_filter('pings_open', '__return_false', 20);
add_filter('comments_array', '__return_empty_array', 10);
add_action('admin_menu', function () { remove_menu_page('edit-comments.php'); });
add_filter('xmlrpc_enabled', '__return_false');

/* Rewrite rules are rebuilt once after every plugin update (address changes of content types). */
add_action('init', function () {
    if (get_option('upv_rewrite_ver') !== UPV_VER) { flush_rewrite_rules(); update_option('upv_rewrite_ver', UPV_VER); }
}, 99);

/* Minified copy (assets/<name>.min.js, built with terser) when it is at least as new as the source; otherwise the source. */
function upv_asset_js(string $name): string {
    $src = UPV_DIR . "assets/$name.js"; $min = UPV_DIR . "assets/$name.min.js";
    return (is_file($min) && filemtime($min) >= filemtime($src)) ? "assets/$name.min.js" : "assets/$name.js";
}
/* WPML's language cookie script is not needed on the front end (languages live in the URL).
   Hello theme's hello-frontend.js only drives the theme's own header menu (.site-header), which the Elementor header replaces. */
add_action('wp_enqueue_scripts', function () {
    if (is_admin()) return;
    global $wp_scripts;
    foreach ((array) ($wp_scripts->registered ?? []) as $h => $d) if (!empty($d->src) && (strpos((string) $d->src, 'language-cookie.js') !== false || strpos((string) $d->src, 'hello-frontend.js') !== false)) { wp_dequeue_script($h); }
}, 100);
/* Same script, removed at print time too (the theme can enqueue it after our dequeue runs). */
add_filter('script_loader_tag', function ($tag, $handle, $src) {
    return (!is_admin() && strpos((string) $src, 'hello-frontend') !== false) ? '' : $tag;
}, 10, 3);
