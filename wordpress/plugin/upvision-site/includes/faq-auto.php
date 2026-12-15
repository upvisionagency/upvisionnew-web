<?php
/* FAQPage structured data for articles: every H2/H3 that is a question, with the text that follows it up to the next heading.
   The questions and answers are the visible text of the article, nothing is added. */
if (!defined('ABSPATH')) exit;

function upv_article_faq(int $id): array {
    $html = (string) get_post_field('post_content', $id);
    if ($html === '' || !preg_match_all('#<h([23])[^>]*>(.*?)</h\1>#si', $html, $m, PREG_OFFSET_CAPTURE)) return [];
    $out = [];
    $n = count($m[0]);
    for ($i = 0; $i < $n; $i++) {
        $q = trim(html_entity_decode(wp_strip_all_tags($m[2][$i][0]), ENT_QUOTES, 'UTF-8'));
        if ($q === '' || mb_substr($q, -1) !== '?') continue;
        $start = $m[0][$i][1] + strlen($m[0][$i][0]);
        $end = $i + 1 < $n ? $m[0][$i + 1][1] : strlen($html);
        $part = substr($html, $start, $end - $start);
        $part = preg_replace('#<(figure|table|script|style)\b.*?</\1>#si', ' ', $part);
        $part = preg_replace('#</(p|li|h[1-6])>#i', '$0 ', $part);
        $a = trim(preg_replace('/\s+/u', ' ', html_entity_decode(wp_strip_all_tags($part), ENT_QUOTES, 'UTF-8')));
        if (mb_strlen($a) < 40) continue;
        if (mb_strlen($a) > 900) $a = rtrim(mb_substr($a, 0, 900 - 1)) . '…';
        $out[] = ['@type' => 'Question', 'name' => $q, 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $a]];
        if (count($out) >= 10) break;
    }
    return count($out) >= 2 ? $out : [];
}

add_action('wp_head', function () {
    if (!is_singular('post')) return;
    $faq = upv_article_faq((int) get_queried_object_id());
    if (!$faq) return;
    $data = ['@context' => 'https://schema.org', '@type' => 'FAQPage', '@id' => get_permalink() . '#faq', 'inLanguage' => get_bloginfo('language'), 'mainEntity' => $faq];
    echo '<script type="application/ld+json">' . wp_json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "</script>\n";
}, 30);
