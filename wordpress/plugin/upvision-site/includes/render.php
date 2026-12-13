<?php
if (!defined('ABSPATH')) exit;

const UPV_MONTHS = ['januára','februára','marca','apríla','mája','júna','júla','augusta','septembra','októbra','novembra','decembra'];
const UPV_AUTHOR = 'Alena Šimeková';

function upv_date(int $post_id): string {
    $t = get_post_timestamp($post_id);
    $l = upv_lang();
    if ($l === 'en') return wp_date('j F Y', $t);
    $mm = ['cs' => ['ledna','února','března','dubna','května','června','července','srpna','září','října','listopadu','prosince'],
           'uk' => ['січня','лютого','березня','квітня','травня','червня','липня','серпня','вересня','жовтня','листопада','грудня'],
           'de' => ['Jänner','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember']];
    if (isset($mm[$l])) return wp_date('j', $t) . ($l === 'uk' ? ' ' : '. ') . $mm[$l][(int) wp_date('n', $t) - 1] . ' ' . wp_date('Y', $t);
    return wp_date('j', $t) . '. ' . UPV_MONTHS[(int) wp_date('n', $t) - 1] . ' ' . wp_date('Y', $t);
}
function upv_minutes(int $post_id): int {
    $m = (int) get_post_meta($post_id, 'upv_minutes', true);
    if ($m) return $m;
    $words = str_word_count(wp_strip_all_tags(get_post_field('post_content', $post_id)));
    return max(1, (int) round($words / 200));
}
function upv_topics(int $post_id): array {
    return array_values(array_filter(array_map(fn($t) => $t->name, get_the_category($post_id) ?: []), fn($n) => $n !== 'Uncategorized' && $n !== 'Nezaradené'));
}
function upv_icon(string $name, int $size = 20, string $cls = ''): string {
    $p = [
        'arrow-up-right' => '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
        'arrow-right' => '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
        'chevron-right' => '<path d="m9 18 6-6-6-6"/>',
        'chevron-left' => '<path d="m15 18-6-6 6-6"/>',
        'user' => '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
    ][$name] ?? '';
    return '<svg class="' . esc_attr($cls) . '" xmlns="http://www.w3.org/2000/svg" width="' . $size . '" height="' . $size . '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="' . ($name === 'user' ? '1.5' : '2') . '" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' . $p . '</svg>';
}

function upv_breadcrumbs(array $items): string {
    $h = '<nav aria-label="' . upv_t('Omrvinky') . '" class="upvt-crumbs"><a href="' . esc_url(home_url('/')) . '">' . upv_t('Domov') . '</a>';
    foreach ($items as $label => $url) {
        $h .= upv_icon('chevron-right', 12);
        $h .= $url ? '<a href="' . esc_url($url) . '">' . esc_html($label) . '</a>' : '<span>' . esc_html($label) . '</span>';
    }
    return $h . '</nav>';
}

function upv_byline(int $post_id, bool $minutes = true): string {
    return '<div class="upvt-byline">' . upv_icon('user') . '<div><p class="upvt-by-n">' . esc_html(UPV_AUTHOR) . '</p><p class="upvt-by-d">'
        . esc_html(upv_date($post_id)) . ($minutes ? ' · ' . upv_minutes($post_id) . ' min' : '') . '</p></div></div>';
}

function upv_article_card(int $id): string {
    $img = get_the_post_thumbnail($id, 'medium_large', ['class' => 'upvt-card-img', 'loading' => 'lazy', 'alt' => '']);
    return '<a class="upvt-card" href="' . esc_url(get_permalink($id)) . '"><div class="upvt-card-media">' . ($img ?: '<div class="upvt-card-img"></div>') . '</div>'
        . '<div class="upvt-card-body"><p class="upvt-kicker">' . esc_html(implode(' · ', array_map('upv_t', upv_topics($id)))) . '</p>'
        . '<h3 class="upvt-card-t">' . esc_html(get_the_title($id)) . '</h3>'
        . '<p class="upvt-card-x">' . esc_html(get_the_excerpt($id)) . '</p>'
        . '<div class="upvt-card-foot"><div class="upvt-foot-row">' . upv_byline($id) . upv_icon('arrow-up-right', 20, 'upvt-arrow') . '</div></div></div></a>';
}

function upv_cta_band(string $title, string $lead = '', string $cta = 'Bezplatný marketingový audit', string $url = '/kontakt'): string {
    $title = upv_t($title); $lead = upv_t($lead); $cta = upv_t($cta); $url = upv_path($url);
    return '<section class="upvt-cta upv-tone-red"><div class="upvt-wrap upvt-cta-in"><div class="upvt-cta-text"><h2 class="upvt-h2">' . esc_html($title) . '</h2>'
        . ($lead ? '<p>' . esc_html($lead) . '</p>' : '') . '</div><a class="upvt-btn-light" href="' . esc_url(home_url($url)) . '">' . esc_html($cta) . upv_icon('arrow-up-right', 20) . '</a></div></section>';
}

/* [upv_articles] – article grid with topic filter and pages (used on /tipy). */
add_shortcode('upv_articles', function ($atts) {
    $a = shortcode_atts(['per_page' => 12, 'topic' => ''], $atts);
    $paged = max(1, (int) ($_GET['strana'] ?? 1));
    $topic = sanitize_text_field(wp_unslash($_GET['tema'] ?? $a['topic']));
    $latest = get_posts(['suppress_filters' => false, 'numberposts' => 1, 'fields' => 'ids']);
    $args = ['post_type' => 'post', 'posts_per_page' => (int) $a['per_page'], 'paged' => $paged, 'post__not_in' => $latest];
    if ($topic) $args['category_name'] = sanitize_title($topic);
    $q = new WP_Query($args);
    $cats = get_categories(['hide_empty' => true]);
    $h = '<div class="upvt-filter" role="group" aria-label="' . upv_t('Témy') . '"><a href="' . esc_url(remove_query_arg(['tema', 'strana'])) . '"' . (!$topic ? ' aria-current="true"' : '') . '>' . upv_t('Všetko') . '</a>';
    foreach ($cats as $c) {
        if (in_array($c->name, ['Uncategorized', 'Nezaradené'], true)) continue;
        $h .= '<a href="' . esc_url(add_query_arg(['tema' => $c->slug], remove_query_arg('strana'))) . '"' . ($topic === $c->slug ? ' aria-current="true"' : '') . '>' . esc_html(upv_t($c->name)) . '</a>';
    }
    $h .= '</div><div class="upvt-grid">';
    foreach ($q->posts as $p) $h .= upv_article_card($p->ID);
    $h .= '</div>';
    if ($q->max_num_pages > 1) {
        $h .= '<nav class="upvt-pages" aria-label="' . upv_t('Stránkovanie') . '">';
        for ($i = 1; $i <= $q->max_num_pages; $i++) {
            $h .= $i === $paged ? '<span aria-current="page">' . $i . '</span>' : '<a href="' . esc_url(add_query_arg('strana', $i)) . '">' . $i . '</a>';
        }
        $h .= '</nav>';
    }
    wp_reset_postdata();
    return $h;
});
