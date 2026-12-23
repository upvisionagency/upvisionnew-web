<?php
/**
 * Internal links from articles to the money pages: under every article a block with the services the topic belongs to
 * and one case study for that service. Matching runs on the Slovak original (title + category), so one rule set serves
 * every language. Articles used to link only to other articles and the contact page.
 */
if (!defined('ABSPATH')) exit;

/** Service key => [Slovak page path, title pattern for articles, pattern for case studies (title + service label)]. */
const UPV_LINK_RULES = [
    'seo' => ['/sluzby/seo', '~\bseo\b|vyhľadáva|kľúčov|linkbuild|organick|prv\w+ stran\w+ (na|v) googl~iu', '~\bseo\b|obsah~iu'],
    'google-ads' => ['/sluzby/google-ads', '~google ads|google reklam|reklam\w* (na|v) googl|adwords|\bppc\b|performance max|kampa~iu', '~\bppc\b|google ads|kampa~iu'],
    'meta-ads' => ['/sluzby/meta-ads', '~meta ads|facebook reklam|instagram reklam|reklam\w* na (facebooku|instagrame)|remarketing|lead gen~iu', '~facebook|meta ads|instagram|sociál~iu'],
    'video' => ['/sluzby/video-reklamy', '~video|reels|tiktok|youtube~iu', '~video~iu'],
    'social' => ['/sluzby/socialne-siete', '~instagram|facebook|linkedin|sociáln|hashtag|tiktok|\big\b~iu', '~sociál|social~iu'],
    'web' => ['/sluzby/weby-a-eshopy', '~\bweb|e-?shop|wordpress|backend|frontend|landing|\bux\b|hosting|domén~iu', '~\bweb|e-?shop|portál~iu'],
    'ai' => ['/sluzby/ai-riesenia', '~\bai\b|umel\w+ inteligenc|chatgpt|automatiz|chatbot~iu', '~\bai\b|automatiz~iu'],
    'analytics' => ['/sluzby/analytika', '~analyti|\bga4\b|meran|konverzi|tag manager~iu', '~analyti|meran~iu'],
    'brand' => ['/sluzby/branding', '~brand|značk|\blogo|dizajn manu~iu', '~brand|logo|dizajn~iu'],
    'full' => ['/riesenia/kompletny-marketing-na-kluc', '~marketingov\w+ (stratég|agentúr|plán)|rozpoč~iu', '~marketing~iu'],
];
/** Category slug (any language) => service key, used when the title says nothing. */
const UPV_LINK_CATS = [
    'ai' => 'ai', 'ai-en' => 'ai', 'ki' => 'ai',
    'socialne-siete' => 'social', 'social-media' => 'social', 'socialni-site' => 'social', 'soziale-netzwerke' => 'social', 'sotsmerezhi' => 'social',
    'vykonnostna-reklama' => 'google-ads', 'performance-advertising' => 'google-ads', 'performance-werbung' => 'google-ads', 'vykonnostni-reklama' => 'google-ads', 'rezultatyvna-reklama' => 'google-ads',
    'web-a-it' => 'web', 'web-and-it' => 'web', 'web-und-it' => 'web', 'veb-ta-it' => 'web',
];

/** Up to two service keys for an article. */
function upv_link_services(int $post_id): array {
    $sk = (int) apply_filters('wpml_object_id', $post_id, 'post', true, 'sk') ?: $post_id;
    $title = (string) get_post_field('post_title', $sk);
    $keys = [];
    foreach (UPV_LINK_RULES as $key => $rule) if (preg_match($rule[1], $title)) $keys[] = $key;
    foreach ((array) get_the_category($post_id) as $c) if (isset(UPV_LINK_CATS[$c->slug])) $keys[] = UPV_LINK_CATS[$c->slug];
    $keys[] = 'full';
    return array_slice(array_values(array_unique($keys)), 0, 2);
}

/** First case study (catalog order) that belongs to one of the services, in the current language. */
function upv_link_reference(array $keys): int {
    $lang = upv_lang();
    $cache = get_transient('upv_link_refs_' . $lang);
    if (!is_array($cache)) {
        $cache = [];
        $ids = get_posts(['post_type' => 'upv_referencia', 'numberposts' => -1, 'fields' => 'ids', 'orderby' => 'menu_order', 'order' => 'ASC', 'suppress_filters' => false]);
        foreach ($ids as $id) {
            $sk = (int) apply_filters('wpml_object_id', $id, 'upv_referencia', true, 'sk') ?: $id;
            $text = get_post_field('post_title', $sk) . ' ' . get_post_meta($sk, 'upv_service', true);
            foreach (UPV_LINK_RULES as $key => $rule) if (!isset($cache[$key]) && preg_match($rule[2], $text)) $cache[$key] = (int) $id;
        }
        set_transient('upv_link_refs_' . $lang, $cache, DAY_IN_SECONDS);
    }
    foreach ($keys as $k) if (!empty($cache[$k]) && get_post_status($cache[$k]) === 'publish') return $cache[$k];
    return 0;
}
add_action('save_post_upv_referencia', function () {
    foreach (['sk', 'en', 'cs', 'uk', 'de'] as $l) delete_transient('upv_link_refs_' . $l);
});

function upv_link_card(string $url, string $kicker, string $title, string $text, string $cta): string {
    return '<a class="upvt-card upvt-link-card" href="' . esc_url($url) . '"><div class="upvt-card-body"><p class="upvt-kicker">' . esc_html($kicker) . '</p>'
        . '<h3 class="upvt-card-t">' . esc_html($title) . '</h3><p class="upvt-card-x">' . esc_html($text) . '</p>'
        . '<div class="upvt-card-foot"><div class="upvt-foot-row"><span class="upvt-link-cta">' . esc_html($cta) . '</span>' . upv_icon('arrow-up-right', 20, 'upvt-arrow') . '</div></div></div></a>';
}

/** The block itself; empty when nothing can be linked. */
function upv_article_links(int $post_id): string {
    $keys = upv_link_services($post_id);
    $cards = '';
    foreach ($keys as $k) {
        $page = upv_page(trim(UPV_LINK_RULES[$k][0], '/'));
        if (!$page || $page->post_status !== 'publish') continue;
        $desc = trim((string) get_post_meta($page->ID, '_yoast_wpseo_metadesc', true));
        $cards .= upv_link_card(get_permalink($page), upv_t($k === 'full' ? 'Riešenie' : 'Služba'), wp_strip_all_tags(get_the_title($page)), $desc, upv_t('Zobraziť službu'));
    }
    $ref = upv_link_reference($keys);
    if ($ref) {
        $stat = trim(get_post_meta($ref, 'upv_stat', true) . ' ' . get_post_meta($ref, 'upv_stat_label', true));
        $cards .= upv_link_card(get_permalink($ref), upv_t('Prípadová štúdia'), (string) get_post_meta($ref, 'upv_client', true) ?: wp_strip_all_tags(get_the_title($ref)),
            $stat !== '' ? $stat . '. ' . wp_strip_all_tags(get_the_title($ref)) : wp_strip_all_tags(get_the_title($ref)), upv_t('Pozrieť referenciu'));
    }
    if ($cards === '') return '';
    return '<section class="upvt-sec upvt-links upv-tone-light"><div class="upvt-wrap"><h2 class="upvt-h2 upvt-mb">' . upv_t('S týmto vám vieme pomôcť') . '</h2>'
        . '<div class="upvt-grid">' . $cards . '</div></div></section>';
}

/* ---------- Industry pages: linked from the case studies of that industry and from the services they combine ---------- */

/** Slovak industry page path => [Slovak case-study slugs, service page slugs]. */
const UPV_INDUSTRIES = [
    'marketing-pre-fotovoltiku' => [['generovanie-leadov-pre-slnco-sk'], ['meta-ads', 'google-ads', 'weby-a-eshopy', 'video-reklamy', 'analytika']],
    'marketing-pre-zimne-zahrady-a-pergoly' => [['online-reklama-na-socialnych-sietach', 'adwords-reklama', 'generovanie-leadov-pre-markizy-sk', 'webova-stranka-pre-firmu-ok-mont'], ['meta-ads', 'google-ads', 'weby-a-eshopy', 'video-reklamy', 'seo']],
    'marketing-pre-e-shopy' => [['ppc-reklamy-pre-x-bionic', 'ppc-kampane-pre-eshop-s-prirodnou-kozmetikou', 'ecommerce-strategia-pre-solo-spirits'], ['google-ads', 'meta-ads', 'weby-a-eshopy', 'seo', 'analytika']],
    'marketing-pre-salony-a-kliniky' => [['ppc-reklamy-pre-kozmeticky-salon', 'ppc-reklama-pre-chirurgicke-centrum', 'instagram-reklama-a-sprava-social-media', 'webova-stranka-pre-chirurgicke-centrum'], ['google-ads', 'meta-ads', 'socialne-siete', 'seo', 'weby-a-eshopy']],
    'marketing-pre-vyrobne-a-b2b-firmy' => [['lead-generation-kampane-pre-ziza-sk', 'sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin', 'sprava-socialnych-sieti-facebook-a-instagram', 'vytvorenie-webovej-stranky'], ['weby-a-eshopy', 'socialne-siete', 'google-ads', 'seo', 'ai-riesenia']],
    'naborovy-marketing' => [['webova-platforma-s-integraciou-hr-systemu-pre-dtse', 'tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal', 'webova-stranka-pre-personalnu-agenturu-talent-solutions', 'webova-stranka-pre-personalnu-agenturu-storadis-hr'], ['weby-a-eshopy', 'meta-ads', 'video-reklamy', 'socialne-siete', 'analytika']],
    'marketing-pre-realitne-kancelarie' => [['digitalny-marketing-pre-realitnu-kancelariu-re-max-vista'], ['socialne-siete', 'meta-ads', 'video-reklamy', 'google-ads', 'weby-a-eshopy']],
    'marketing-pre-financne-sluzby' => [['webova-aplikacia-epodpis-pre-finanzpartner', 'google-ads-pre-gepard-finance', 'prezentacny-web-pre-fintech-platformu-digfin', 'webova-stranka-fintech-startup-pre-hypoteka-z-mobilu', 'webova-stranka-pre-uctovnu-firmu-bps-group', 'webova-stranka-pre-advokatsku-kancelariu-devens'], ['weby-a-eshopy', 'google-ads', 'seo', 'analytika', 'ai-riesenia']],
    'marketing-pre-polnohospodarstvo' => [['obsahova-sprava-webu-pre-syngenta'], ['socialne-siete', 'meta-ads', 'weby-a-eshopy', 'seo', 'video-reklamy']],
    'marketing-pre-hotely-a-gastro' => [['namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign', 'webova-stranka-segment-hotelierstvo', 'tma-campaign-pre-poctivu-limonadu'], ['socialne-siete', 'meta-ads', 'weby-a-eshopy', 'video-reklamy', 'branding']],
];

/** Slovak slug of a post or page, whatever language it is shown in. */
function upv_sk_slug(int $id, string $type): string {
    $sk = (int) apply_filters('wpml_object_id', $id, $type, true, 'sk') ?: $id;
    return (string) get_post_field('post_name', $sk);
}

/** The industry page (current language) a case study belongs to, or null. */
function upv_ref_industry(int $ref_id): ?WP_Post {
    $slug = upv_sk_slug($ref_id, 'upv_referencia');
    foreach (UPV_INDUSTRIES as $path => $def) {
        if (!in_array($slug, $def[0], true)) continue;
        $p = upv_page($path);
        return ($p && $p->post_status === 'publish') ? $p : null;
    }
    return null;
}

/** [upv_industries]: on a service page, the industries that service is used for (all six when fewer than three match). */
add_shortcode('upv_industries', function () {
    $slug = is_page() ? upv_sk_slug((int) get_queried_object_id(), 'page') : '';
    $match = array_keys(array_filter(UPV_INDUSTRIES, fn($def) => in_array($slug, $def[1], true)));
    if (count($match) < 3) $match = array_keys(UPV_INDUSTRIES);
    $items = '';
    foreach ($match as $path) {
        $p = upv_page($path);
        if (!$p || $p->post_status !== 'publish') continue;
        $items .= '<li><a href="' . esc_url(get_permalink($p)) . '">' . esc_html(get_the_title($p)) . upv_icon('arrow-up-right', 16) . '</a></li>';
    }
    if ($items === '') return '';
    return '<div class="upv-indl"><div class="upv-indl-h"><p class="upv-indl-eb">' . esc_html(upv_t('Odvetvia')) . '</p><h2>' . esc_html(upv_t('Pre koho to robíme')) . '</h2>'
        . '<p class="upv-indl-lead">' . esc_html(upv_t('Skúsenosti a merateľné výsledky máme najmä v týchto odvetviach.')) . '</p></div><ul class="upv-tiles">' . $items . '</ul></div>';
});
