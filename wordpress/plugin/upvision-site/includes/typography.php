<?php
/**
 * Typography: a one-letter word (o, a, v, s, z, k, i, u, в, з, у, і …) never stays alone at the end of a line.
 * The space after it becomes a non-breaking space in visible text only (scripts, styles, attributes and code are left alone).
 */
if (!defined('ABSPATH')) exit;

function upv_bind_short(string $text): string {
    return (string) preg_replace('/(?<![\p{L}\p{N}\-])(\p{L})[ \t]+(?=[\p{L}\p{N}„"“(«])/u', "$1\u{00A0}", $text);
}

function upv_bind_html(string $html): string {
    $parts = preg_split('/(<[^>]*>)/', $html, -1, PREG_SPLIT_DELIM_CAPTURE);
    if (!$parts) return $html;
    $raw = '';   // inside <script>/<style>/...: only its own closing tag counts
    $svg = 0;
    foreach ($parts as $i => $p) {
        if ($p === '') continue;
        if ($raw !== '') {
            if (preg_match('#^</' . $raw . '\s*>#i', $p)) $raw = '';
            continue;
        }
        if ($p[0] === '<') {
            if (preg_match('#^<(script|style|textarea|pre|code|title|noscript)\b#i', $p, $m) && substr($p, -2) !== '/>') $raw = strtolower($m[1]);
            elseif (preg_match('#^<svg\b#i', $p) && substr($p, -2) !== '/>') $svg++;
            elseif ($svg && preg_match('#^</svg\s*>#i', $p)) $svg--;
            continue;
        }
        if (!$svg) $parts[$i] = upv_bind_short($p);
    }
    return implode('', $parts);
}

add_action('template_redirect', function () {
    if (is_admin() || is_feed() || (defined('REST_REQUEST') && REST_REQUEST) || isset($_GET['upv_raw'])) return;
    if (function_exists('upv_is_editor') && upv_is_editor()) return;
    ob_start(function ($html) {
        if (!is_string($html) || stripos($html, '<html') === false) return $html;
        return upv_bind_html($html);
    });
}, 1);
