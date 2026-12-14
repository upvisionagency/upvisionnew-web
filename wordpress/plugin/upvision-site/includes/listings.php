<?php
/* Listing shortcodes used inside Elementor pages: Tipy catalog, latest article card, references catalog. */
if (!defined('ABSPATH')) exit;

const UPV_TOPICS = ['Marketing', 'Výkonnostná reklama', 'Sociálne siete', 'Web a IT', 'AI', 'Case studies'];
const UPV_REF_FILTERS = ['PPC reklama', 'E-shopy', 'Získavanie dopytov', 'Weby', 'Sociálne siete', 'Kampane'];

function upv_count_label(int $n): string {
    switch (upv_lang()) {
        case 'en': return $n . ($n === 1 ? ' article' : ' articles');
        case 'de': return $n . ($n === 1 ? ' Artikel' : ' Artikel');
        case 'cs': return $n . ' ' . ($n === 1 ? 'článek' : ($n >= 2 && $n <= 4 ? 'články' : 'článků'));
        case 'uk': $m10 = $n % 10; $m100 = $n % 100;
            return $n . ' ' . ($m10 === 1 && $m100 !== 11 ? 'стаття' : ($m10 >= 2 && $m10 <= 4 && ($m100 < 12 || $m100 > 14) ? 'статті' : 'статей'));
    }
    return $n . ' ' . ($n === 1 ? 'článok' : ($n >= 2 && $n <= 4 ? 'články' : 'článkov'));
}

/** Page numbers like Lovable: first, last and two around the current one, with ellipses. */
function upv_pagination(int $page, int $pages, callable $url, bool $ellipsis = true): string {
    if ($pages < 2) return '';
    $h = '<nav class="upvt-pager" aria-label="' . upv_t('Stránkovanie') . '">';
    if ($page > 1) $h .= '<a href="' . esc_url($url($page - 1)) . '" aria-label="' . upv_t('Predchádzajúca strana') . '">' . upv_icon('chevron-left') . '</a>';
    $prev = 0;
    for ($n = 1; $n <= $pages; $n++) {
        if ($ellipsis && !($n === 1 || $n === $pages || abs($n - $page) <= 2)) continue;
        if ($prev && $n - $prev > 1) $h .= '<span class="upvt-gap" aria-hidden="true">…</span>';
        $h .= '<a href="' . esc_url($url($n)) . '"' . ($n === $page ? ' aria-current="page"' : '') . '>' . $n . '</a>';
        $prev = $n;
    }
    if ($page < $pages) $h .= '<a href="' . esc_url($url($page + 1)) . '" aria-label="' . upv_t('Ďalšia strana') . '">' . upv_icon('chevron-right') . '</a>';
    return $h . '</nav>';
}

function upv_list_url(string $base, array $args, string $hash): string {
    return add_query_arg(array_map('rawurlencode', array_filter($args)), $base) . '#' . $hash;
}

function upv_latest_id(): int {
    $p = get_posts(['suppress_filters' => false, 'numberposts' => 1, 'fields' => 'ids', 'post_status' => 'publish']);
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
        do_action('wpml_switch_language', apply_filters('wpml_default_language', null));  // topics are keyed by their Slovak names
        $term = get_term_by('name', $topic, 'category');
        do_action('wpml_switch_language', null);
        $args['cat'] = $term ? (int) apply_filters('wpml_object_id', $term->term_id, 'category', true) : -1;
    }
    $q = new WP_Query($args);
    $pages = max(1, (int) $q->max_num_pages);
    $base = get_permalink();
    $h = '';
    if ($latest && !$topic && $page === 1) {
        $t = upv_topics($latest);
        $img = get_the_post_thumbnail($latest, 'large', ['class' => 'upvt-feat-img', 'alt' => '']);
        $h .= '<a class="upvt-feat" href="' . esc_url(get_permalink($latest)) . '"><div class="upvt-feat-media">' . $img . '</div><div class="upvt-feat-body">'
            . '<p class="upvt-kicker">' . upv_t('Najnovší článok') . ' · ' . esc_html(upv_t($t[0] ?? 'Tipy')) . ' · ' . upv_minutes($latest) . ' min</p>'
            . '<h2 class="upvt-h2 upvt-feat-t">' . esc_html(get_the_title($latest)) . '</h2>'
            . '<p class="upvt-feat-x">' . esc_html(get_the_excerpt($latest)) . '</p>'
            . '<div class="upvt-feat-foot">' . upv_byline($latest, false) . upv_icon('arrow-up-right', 20, 'upvt-arrow') . '</div></div></a>';
    }
    $h .= '<div id="clanky" class="upvt-list' . ($h ? ' upvt-list-gap' : '') . '"><div class="upvt-filter" role="group" aria-label="' . upv_t('Témy') . '"><span class="upvt-filter-l">' . upv_t('Téma:') . '</span>';
    foreach (array_merge(['Všetko'], UPV_TOPICS) as $name) {
        $cur = ($name === 'Všetko' && !$topic) || $name === $topic;
        $h .= '<a href="' . esc_url(upv_list_url($base, ['tema' => $name === 'Všetko' ? '' : $name], 'clanky')) . '"' . ($cur ? ' aria-current="true"' : '') . '>' . esc_html(upv_t($name)) . '</a>';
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
    $args = ['suppress_filters' => false, 'post_type' => 'upv_referencia', 'post_status' => 'publish', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids'];
    if ($filter) $args['tax_query'] = [['taxonomy' => 'upv_obor', 'field' => 'name', 'terms' => $filter]];
    $ids = get_posts($args);
    $home = array_filter($ids, fn($id) => (int) get_post_meta($id, 'upv_home', true) > 0);
    usort($home, fn($a, $b) => (int) get_post_meta($a, 'upv_home', true) <=> (int) get_post_meta($b, 'upv_home', true));
    return array_values(array_merge($home, array_diff($ids, $home)));
}

function upv_reference_card(int $id): string {
    $stat = (string) get_post_meta($id, 'upv_stat', true);
    $img = get_the_post_thumbnail($id, 'large', ['alt' => upv_t('Referencia') . ' ' . get_post_meta($id, 'upv_client', true), 'loading' => 'lazy']);
    $h = '<article class="upvt-ref"><a href="' . esc_url(get_permalink($id)) . '" aria-label="' . esc_attr(upv_t('Pozrieť referenciu') . ': ' . get_post_meta($id, 'upv_client', true)) . '">'
        . '<div class="upvt-ref-media">' . $img . '</div><div class="upvt-ref-body"><div class="upvt-ref-copy">'
        . '<p class="upvt-ref-cat">' . esc_html((string) get_post_meta($id, 'upv_service', true)) . '</p>'
        . '<h2>' . esc_html((string) get_post_meta($id, 'upv_client', true)) . '</h2>'
        . '<p class="upvt-ref-x">' . esc_html(get_the_excerpt($id)) . '</p>'
        . '<span class="upvt-ref-btn">' . upv_t('Pozrieť referenciu') . upv_icon('arrow-up-right', 16) . '</span></div>';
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
        $h .= '<a href="' . esc_url(upv_list_url($base, ['kategoria' => $name === 'Všetko' ? '' : $name], 'projekty')) . '"' . ($cur ? ' aria-current="true"' : '') . '>' . esc_html(upv_t($name)) . '</a>';
    }
    $h .= '</div><div class="upvt-refs">';
    foreach (array_slice($ids, ($page - 1) * 8, 8) as $id) $h .= upv_reference_card($id);
    return $h . '</div>' . upv_pagination($page, $pages, fn($n) => upv_list_url($base, ['kategoria' => $f, 'strana' => $n > 1 ? $n : ''], 'projekty'), false);
});

/** Compact reference card (Lovable ReferenceCard): photo, client, category, tag and the headline figure. */
function upv_ref_card_html(string $url, string $img, string $client, string $cat, string $tag, string $stat, string $label): string {
    $h = '<a class="upv-rc" href="' . esc_url($url) . '"><div class="upv-rc-media">' . $img . '</div><div class="upv-rc-body">'
        . '<div class="upv-rc-top"><h2>' . esc_html($client) . '</h2>' . upv_icon('arrow-up-right', 24, 'upv-rc-arrow') . '</div>'
        . '<div class="upv-rc-foot"><div><p class="upv-rc-cat">' . esc_html($cat) . '</p><p class="upv-rc-tag">' . esc_html($tag) . '</p></div>';
    if ($stat !== '') $h .= '<div class="upv-rc-stat"><p class="upv-rc-v">' . esc_html($stat) . '</p><p class="upv-rc-l">' . esc_html($label) . '</p></div>';
    return $h . '</div></div></a>';
}

/** [upv_ref_cards slugs="a,b" extra_url="" extra_img="" extra_client="" extra_cat="" extra_tag="" extra_stat="" extra_label=""]: chosen references in two columns. */
add_shortcode('upv_ref_cards', function ($atts) {
    $a = shortcode_atts(['slugs' => '', 'cols' => '2', 'extra_url' => '', 'extra_img' => '', 'extra_client' => '', 'extra_cat' => '', 'extra_tag' => '', 'extra_stat' => '', 'extra_label' => ''], $atts);
    $out = '';
    foreach (array_filter(array_map('trim', explode(',', $a['slugs']))) as $slug) {
        $p = get_page_by_path($slug, OBJECT, 'upv_referencia');
        if (!$p) continue;
        $p = get_post(upv_tr_id($p->ID, 'upv_referencia')) ?: $p;
        $client = (string) get_post_meta($p->ID, 'upv_client', true);
        $img = get_the_post_thumbnail($p->ID, 'large', ['alt' => upv_t('Referencia') . ' ' . $client, 'loading' => 'lazy']);
        $out .= upv_ref_card_html(get_permalink($p), $img, $client, (string) get_post_meta($p->ID, 'upv_service', true),
            (string) get_post_meta($p->ID, 'upv_tag', true), (string) get_post_meta($p->ID, 'upv_stat', true), (string) get_post_meta($p->ID, 'upv_stat_label', true));
    }
    if ($a['extra_url'] !== '') {
        $img = '<img src="' . esc_url($a['extra_img']) . '" alt="' . esc_attr(upv_t('Referencia') . ' ' . $a['extra_client']) . '" loading="lazy">';
        $out .= upv_ref_card_html($a['extra_url'], $img, $a['extra_client'], $a['extra_cat'], $a['extra_tag'], $a['extra_stat'], $a['extra_label']);
    }
    return $out ? '<div class="upv-rcs' . ($a['cols'] === '3' ? ' upv-rcs-3' : '') . '">' . $out . '</div>' : '';
});

/** [upv_videos slugs="a,b" layout="track|grid" dense="0|1"]: video ad cards (poster first, the MP4 loads only after play). */
add_shortcode('upv_videos', function ($atts) {
    $a = shortcode_atts(['slugs' => '', 'layout' => 'track', 'dense' => '0'], $atts);
    $items = '';
    foreach (array_filter(array_map('trim', explode(',', $a['slugs']))) as $slug) {
        $p = get_page_by_path($slug, OBJECT, 'upv_video');
        if (!$p) continue;
        $p = get_post(upv_tr_id($p->ID, 'upv_video')) ?: $p;
        $client = (string) get_post_meta($p->ID, 'upv_client', true) ?: get_the_title($p);
        $src = (string) get_post_meta($p->ID, 'upv_video_url', true);
        $cover = (string) get_the_post_thumbnail_url($p->ID, 'large');
        $items .= '<li class="upv-vi"><figure class="upv-vc' . ($a['dense'] === '1' ? ' upv-vc-dense' : '') . '" data-src="' . esc_url($src) . '" data-poster="' . esc_url($cover) . '">'
            . '<img src="' . esc_url($cover) . '" alt="' . esc_attr('Video reklama ' . $client) . '" loading="lazy" draggable="false">'
            . '<span class="upv-vc-shade" aria-hidden="true"></span><span class="upv-vc-dim" aria-hidden="true"></span>'
            . '<figcaption><h2>' . esc_html($client) . '</h2><dl><div><dt>Dosah</dt><dd>' . esc_html((string) get_post_meta($p->ID, 'upv_reach', true)) . '</dd></div>'
            . '<div><dt>Impresie</dt><dd>' . esc_html((string) get_post_meta($p->ID, 'upv_impressions', true)) . '</dd></div></dl></figcaption>'
            . '<span class="upv-vc-play" aria-hidden="true"><span><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 3l14 9-14 9V3z"/></svg></span></span>'
            . ($src ? '<button type="button" class="upv-vc-btn" aria-label="' . esc_attr(upv_t('Prehrať reklamu') . ' ' . $client) . '"></button>' : '')
            . '</figure></li>';
    }
    if (!$items) return '';
    return $a['layout'] === 'grid' ? '<ul class="upv-vgrid" aria-label="Video kampane">' . $items . '</ul>'
        : '<ul class="upv-vtrack" aria-label="Video kampane" tabindex="0">' . $items . '</ul>';
});

/** [upv_tips_teaser]: newest article beside the FAQ link (Lovable TipsTeaser). */
add_shortcode('upv_tips_teaser', function () {
    $id = upv_latest_id();
    $faq = '<a class="upv-tt-row" href="' . esc_attr(upv_path('/tipy/caste-otazky/')) . '"><span class="upv-tt-top"><span class="upv-tt-ic"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/></svg></span>' . upv_icon('arrow-up-right', 20, 'upv-tt-arrow') . '</span>'
        . '<span class="upv-tt-k">' . upv_t('Časté otázky') . '</span><span class="upv-tt-t">' . upv_t('Koľko stojí PPC reklama a za ako dlho prinesie výsledky?') . '</span>'
        . '<span class="upv-tt-x">' . upv_t('Odpovede na časté otázky o PPC reklame, Googli, sociálnych sieťach, remarketingu a meraní výsledkov.') . '</span></a>';
    if (!$id) return '<div class="upv-tt">' . $faq . '</div>';
    $img = get_the_post_thumbnail($id, 'large', ['alt' => '', 'loading' => 'lazy']);
    $art = '<a class="upv-tt-art" href="' . esc_url(get_permalink($id)) . '"><div class="upv-tt-img">' . $img . '</div><div class="upv-tt-body"><div>'
        . '<p class="upv-tt-k">' . upv_t('Článok') . ' · ' . upv_minutes($id) . ' ' . upv_t('min čítania') . '</p><h3>' . esc_html(get_the_title($id)) . '</h3><p class="upv-tt-x">' . esc_html(get_the_excerpt($id)) . '</p>'
        . '<div class="upv-tt-by">' . upv_byline($id, false) . '</div></div>' . upv_icon('arrow-up-right', 24, 'upv-tt-arrow') . '</div></a>';
    return '<div class="upv-tt upv-tt-2">' . $art . '<div class="upv-tt-side">' . $faq . '</div></div>';
});
