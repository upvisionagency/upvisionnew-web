<?php
/**
 * Plugin Name: UPVISION – presmerovanie na upvision.sk
 * Description: Celá doména upvision.digital trvalo (301) presmeruje na https://www.upvision.sk/en/. Administrácia (wp-admin, prihlásenie) ostáva dostupná.
 * Version: 1.0.0
 */
if (!defined('ABSPATH')) exit;
add_action('plugins_loaded', function () {
    if (is_admin() || wp_doing_ajax() || (defined('REST_REQUEST') && REST_REQUEST) || (defined('WP_CLI') && WP_CLI)) return;
    $path = (string) parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH);
    if (preg_match('#^/(wp-login\.php|wp-admin|wp-json|xmlrpc\.php)#', $path)) return;
    header('Cache-Control: public, max-age=86400');
    wp_redirect('https://www.upvision.sk/en/', 301, 'UPVISION');
    exit;
}, 0);
