<?php
/* Listing shortcodes used inside Elementor pages: Tipy catalog, latest article card, references catalog. */
if (!defined('ABSPATH')) exit;

const UPV_TOPICS = ['Marketing', 'Výkonnostná reklama', 'Sociálne siete', 'Web a IT', 'AI', 'Case studies'];
const UPV_REF_FILTERS = ['PPC reklama', 'E-shopy', 'Získavanie dopytov', 'Weby', 'Sociálne siete', 'Kampane'];

function upv_count_label(int $n): string {
    return $n . ' ' . ($n === 1 ? 'článok' : ($n >= 2 && $n <= 4 ? 'články' : 'článkov'));
}

/** Page numbers like Lovable: first, last and two around the current one, with ellipses. */
function upv_pagination(int $page, int $pages, callable $url, bool $ellipsis = true): string {
    if ($pages < 2) return '';
    $h = '<nav class="upvt-pager" aria-label="Stránkovanie">';
    if ($page > 1) $h .= '<a href="' . esc_url($url($page - 1)) . '" aria-label="Predchádzajúca strana">' . upv_icon('chevron-left') . '</a>';
    $prev = 0;
    for ($n = 1; $n <= $pages; $n++) {
        if ($ellipsis && !($n === 1 || $n === $pages || abs($n - $page) <= 2)) continue;
        if ($prev && $n - $prev > 1) $h .= '<span class="upvt-gap" aria-hidden="true">…</span>';
        $h .= '<a href="' . esc_url($url($n)) . '"' . ($n === $page ? ' aria-current="page"' : '') . '>' . $n . '</a>';
        $prev = $n;
    }
    if ($page < $pages) $h .= '<a href="' . esc_url($url($page + 1)) . '" aria-label="Ďalšia strana">' . upv_icon('chevron-right') . '</a>';
    return $h . '</nav>';
}

function upv_list_url(string $base, array $args, string $hash): string {
    return add_query_arg(array_map('rawurlencode', array_filter($args)), $base) . '#' . $hash;
}

function upv_latest_id(): int {
    $p = get_posts(['numberposts' => 1, 'fields' => 'ids', 'post_status' => 'publish']);
    return $p ? (int) $p[0] : 0;
}

/** [upv_tips]: newest article as a featured card (unfiltered first page), topic filter, grid of 12, pagination. */
add_shortcode('upv_tips', function () {
    $topic = sanitize_text_field(wp_unslash($_GET['tema'] ?? ''));
    if (!in_array($topic, UPV_TOPICS, true)) $topic = '';
    $page = max(1, (int) ($_GET['strana'] ?? 1));
    $latest = upv_latest_id();
    $args = ['post_type' => 'post', 'post_status' => 'publish', 'posts_per_page' => 12, 'paged' => $page, 'post__not_in' => [$latest]];
    if ($topic) {
        $term = get_term_by('name', $topic, 'category');
        $args['cat'] = $term ? $term->term_id : -1;
    }
    $q = new WP_Query($args);
    $pages = max(1, (int) $q->max_num_pages);
    $base = get_permalink();
    $h = '';
    if ($latest && !$topic && $page === 1) {
        $t = upv_topics($latest);
        $img = get_the_post_thumbnail($latest, 'large', ['class' => 'upvt-feat-img', 'alt' => '']);
        $h .= '<a class="upvt-feat" href="' . esc_url(get_permalink($latest)) . '"><div class="upvt-feat-media">' . $img . '</div><div class="upvt-feat-body">'
            . '<p class="upvt-kicker">Najnovší článok · ' . esc_html($t[0] ?? 'Tipy') . ' · ' . upv_minutes($latest) . ' min</p>'
            . '<h2 class="upvt-h2 upvt-feat-t">' . esc_html(get_the_title($latest)) . '</h2>'
            . '<p class="upvt-feat-x">' . esc_html(get_the_excerpt($latest)) . '</p>'
            . '<div class="upvt-feat-foot">' . upv_byline($latest, false) . upv_icon('arrow-up-right', 20, 'upvt-arrow') . '</div></div></a>';
    }
    $h .= '<div id="clanky" class="upvt-list' . ($h ? ' upvt-list-gap' : '') . '"><div class="upvt-filter" role="group" aria-label="Témy"><span class="upvt-filter-l">Téma:</span>';
    foreach (array_merge(['Všetko'], UPV_TOPICS) as $name) {
        $cur = ($name === 'Všetko' && !$topic) || $name === $topic;
        $h .= '<a href="' . esc_url(upv_list_url($base, ['tema' => $name === 'Všetko' ? '' : $name], 'clanky')) . '"' . ($cur ? ' aria-current="true"' : '') . '>' . esc_html($name) . '</a>';
    }
    $h .= '<p class="upvt-count">' . esc_html(upv_count_label((int) $q->found_posts)) . '</p></div><div class="upvt-grid upvt-grid-tips">';
    foreach ($q->posts as $p) $h .= upv_article_card($p->ID);
    $h .= '</div>' . upv_pagination($page, $pages, fn($n) => upv_list_url($base, ['tema' => $topic, 'strana' => $n > 1 ? $n : ''], 'clanky')) . '</div>';
    wp_reset_postdata();
    return $h;
});
add_shortcode('upv_articles', fn() => do_shortcode('[upv_tips]'));

/** [upv_latest_article]: the homepage "Tipy" card, always showing the newest article. */
add_shortcode('upv_latest_article', function () {
    $id = upv_latest_id();
    if (!$id) return '';
    $t = upv_topics($id);
    $img = get_the_post_thumbnail($id, 'large', ['alt' => '', 'loading' => 'lazy']);
    return '<a class="upv-latest" href="' . esc_url(get_permalink($id)) . '"><div class="upv-latest-img">' . $img . '</div><div class="upv-latest-body">'
        . '<p class="upvt-kicker">' . esc_html($t[0] ?? 'Tipy') . '</p><h3>' . esc_html(get_the_title($id)) . '</h3><p class="upv-latest-x">' . esc_html(get_the_excerpt($id)) . '</p>'
        . upv_byline($id, false) . '</div></a>';
});

/** Catalog order: the five homepage references first, then the rest in their original order. */
function upv_reference_ids(string $filter = ''): array {
    $args = ['post_type' => 'upv_referencia', 'post_status' => 'publish', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids'];
    if ($filter) $args['tax_query'] = [['taxonomy' => 'upv_obor', 'field' => 'name', 'terms' => $filter]];
    $ids = get_posts($args);
    $home = array_filter($ids, fn($id) => (int) get_post_meta($id, 'upv_home', true) > 0);
    usort($home, fn($a, $b) => (int) get_post_meta($a, 'upv_home', true) <=> (int) get_post_meta($b, 'upv_home', true));
    return array_values(array_merge($home, array_diff($ids, $home)));
}

function upv_reference_card(int $id): string {
    $stat = (string) get_post_meta($id, 'upv_stat', true);
    $img = get_the_post_thumbnail($id, 'large', ['alt' => 'Referencia ' . get_post_meta($id, 'upv_client', true), 'loading' => 'lazy']);
    $h = '<article class="upvt-ref"><a href="' . esc_url(get_permalink($id)) . '" aria-label="' . esc_attr('Pozrieť referenciu: ' . get_post_meta($id, 'upv_client', true)) . '">'
        . '<div class="upvt-ref-media">' . $img . '</div><div class="upvt-ref-body"><div class="upvt-ref-copy">'
        . '<p class="upvt-ref-cat">' . esc_html((string) get_post_meta($id, 'upv_service', true)) . '</p>'
        . '<h3>' . esc_html((string) get_post_meta($id, 'upv_client', true)) . '</h3>'
        . '<p class="upvt-ref-x">' . esc_html(get_the_excerpt($id)) . '</p>'
        . '<span class="upvt-ref-btn">Pozrieť referenciu' . upv_icon('arrow-up-right', 16) . '</span></div>';
    if ($stat) $h .= '<div class="upvt-ref-stat"><p class="upvt-ref-v">' . esc_html($stat) . '</p><p class="upvt-ref-l">' . esc_html((string) get_post_meta($id, 'upv_stat_label', true)) . '</p></div>';
    return $h . '</div></a></article>';
}

/** [upv_references]: filter buttons, two-column cards, 8 per page. */
add_shortcode('upv_references', function () {
    $f = sanitize_text_field(wp_unslash($_GET['kategoria'] ?? ''));
    if (!in_array($f, UPV_REF_FILTERS, true)) $f = '';
    $ids = upv_reference_ids($f);
    $pages = max(1, (int) ceil(count($ids) / 8));
    $page = min($pages, max(1, (int) ($_GET['strana'] ?? 1)));
    $base = get_permalink();
    $h = '<div id="projekty" class="upvt-rfilter" role="group" aria-label="Filter">';
    foreach (array_merge(['Všetko'], UPV_REF_FILTERS) as $name) {
        $cur = ($name === 'Všetko' && !$f) || $name === $f;
        $h .= '<a href="' . esc_url(upv_list_url($base, ['kategoria' => $name === 'Všetko' ? '' : $name], 'projekty')) . '"' . ($cur ? ' aria-current="true"' : '') . '>' . esc_html($name) . '</a>';
    }
    $h .= '</div><div class="upvt-refs">';
    foreach (array_slice($ids, ($page - 1) * 8, 8) as $id) $h .= upv_reference_card($id);
    return $h . '</div>' . upv_pagination($page, $pages, fn($n) => upv_list_url($base, ['kategoria' => $f, 'strana' => $n > 1 ? $n : ''], 'projekty'), false);
});
