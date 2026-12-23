<?php
if (!defined('ABSPATH')) exit;

/** JSON post meta; repairs values saved before the importer kept backslashes (\\u00fd stored as u00fd). */
function upv_meta_json(int $id, string $key): array {
    $raw = get_post_meta($id, $key, true);
    if (is_array($raw)) return $raw;  // translations save these fields as arrays
    $raw = (string) $raw;
    if ($raw === '') return [];
    $v = json_decode(preg_replace('/(?<!\\\\)u(00[0-9a-f]{2}|01[0-9a-f]{2}|20[0-9a-f]{2})/', '\\\\u$1', $raw), true);
    if (!is_array($v)) $v = json_decode($raw, true);
    return is_array($v) ? $v : [];
}

/** Icon chosen from what a result measures (same rules as the Lovable reference page). */
function upv_stat_icon(string $label): string {
    $map = [
        '/nárast|ROAS|increase|growth/iu' => '<path d="M16 7h6v6"/><path d="m22 7-8.5 8.5-5-5L2 17"/>',
        '/nákup|objednáv|purchase|order/iu' => '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
        '/reklám|kampan|\bads?\b|campaign/iu' => '<path d="M11 6a13 13 0 0 0 8.4-2.8A1 1 0 0 1 21 4v12a1 1 0 0 1-1.6.8A13 13 0 0 0 11 14H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/><path d="M6 14a12 12 0 0 0 2.4 7.2 2 2 0 0 0 3.2-2.4A8 8 0 0 1 10 14"/><path d="M8 6v8"/>',
        '/registrovan|užívateľ|leadov|registered|users|leads/iu' => '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><path d="M16 3.128a4 4 0 0 1 0 7.744"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><circle cx="9" cy="7" r="4"/>',
        '/zobrazen|impresi/iu' => '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
        '/udalost/iu' => '<path d="M14 4.1 12 6"/><path d="m5.1 8-2.9-.8"/><path d="m6 12-1.9 2"/><path d="M7.2 2.2 8 5.1"/><path d="M9.037 9.69a.498.498 0 0 1 .653-.653l11 4.5a.5.5 0 0 1-.074.949l-4.349 1.041a1 1 0 0 0-.74.739l-1.04 4.35a.5.5 0 0 1-.95.074z"/>',
        '/dosah/iu' => '<path d="M16.247 7.761a6 6 0 0 1 0 8.478"/><path d="M19.075 4.933a10 10 0 0 1 0 14.134"/><path d="M4.925 19.067a10 10 0 0 1 0-14.134"/><path d="M7.753 16.239a6 6 0 0 1 0-8.478"/><circle cx="12" cy="12" r="2"/>',
    ];
    $p = '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>';
    foreach ($map as $re => $path) if (preg_match($re, $label)) { $p = $path; break; }
    return '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' . $p . '</svg>';
}

/** Top-level content nodes as [type, html, text, items]. */
function upv_case_nodes(string $html): array {
    $doc = new DOMDocument();
    libxml_use_internal_errors(true);
    $doc->loadHTML('<?xml encoding="utf-8"?><div id="upv-root">' . $html . '</div>', LIBXML_HTML_NOIMPLIED | LIBXML_HTML_NODEFDTD);
    libxml_clear_errors();
    $root = $doc->getElementById('upv-root');
    $out = [];
    if (!$root) return $out;
    foreach ($root->childNodes as $n) {
        if ($n->nodeType !== XML_ELEMENT_NODE) continue;
        $tag = strtolower($n->nodeName);
        $inner = $doc->saveHTML($n);
        if ($tag === 'h2' || $tag === 'h3') $out[] = ['t' => $tag, 'text' => trim($n->textContent)];
        elseif ($tag === 'ul' || $tag === 'ol') {
            $items = [];
            foreach ($n->childNodes as $li) if ($li->nodeType === XML_ELEMENT_NODE) { $h = ''; foreach ($li->childNodes as $c) $h .= $doc->saveHTML($c); $items[] = trim($h); }
            $out[] = ['t' => 'list', 'items' => $items];
        } elseif ($tag === 'figure' || $tag === 'img' || ($tag === 'p' && $n->getElementsByTagName('img')->length && trim($n->textContent) === '')) {
            $img = $tag === 'img' ? $n : $n->getElementsByTagName('img')->item(0);
            if ($img) { $img->removeAttribute('class'); $img->setAttribute('loading', 'lazy'); $out[] = ['t' => 'image', 'html' => $doc->saveHTML($img)]; }
        } else $out[] = ['t' => 'html', 'html' => $inner];
    }
    return $out;
}
function upv_case_split(array $nodes, string $level, ?string $opening = null): array {
    $parts = []; $part = ['title' => $opening, 'blocks' => []];
    foreach ($nodes as $b) {
        if ($b['t'] === $level) { if ($part['blocks']) $parts[] = $part; $part = ['title' => $b['text'], 'blocks' => []]; }
        else $part['blocks'][] = $b;
    }
    if ($part['blocks']) $parts[] = $part;
    return $parts;
}
function upv_case_title(?string $t): string { return esc_html(preg_replace('/^\d+\.\s*/u', '', (string) $t)); }
function upv_case_copy(array $blocks): string {
    $h = ''; $run = '';
    $flush = function () use (&$h, &$run) { if ($run !== '') { $h .= '<div class="upv-cs-copy upvt-prose">' . $run . '</div>'; $run = ''; } };
    $check = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
    foreach ($blocks as $b) {
        if ($b['t'] === 'image') continue;
        if ($b['t'] === 'list') {
            $flush();
            $h .= '<ul class="upv-cs-tiles">';
            foreach ($b['items'] as $it) $h .= '<li>' . $check . '<span>' . preg_replace('/,\s*$/u', '', $it) . '</span></li>';
            $h .= '</ul>';
        } elseif ($b['t'] === 'h3' || $b['t'] === 'h2') $run .= '<' . $b['t'] . '>' . esc_html($b['text']) . '</' . $b['t'] . '>';
        else $run .= $b['html'];
    }
    $flush();
    return $h === '' ? '' : '<div class="upv-cs-group">' . $h . '</div>';
}
function upv_case_has_copy(array $blocks): bool { foreach ($blocks as $b) if ($b['t'] !== 'image') return true; return false; }

/** Numbered chapters: title on the left, copy on the right, the chapter's images below it. */
function upv_case_study(string $html, string $opening): string {
    $nodes = upv_case_nodes($html);
    if (!$nodes) return '';
    $level = 'h3';
    foreach ($nodes as $n) if ($n['t'] === 'h2') { $level = 'h2'; break; }
    $chapters = upv_case_split($nodes, $level, $nodes[0]['t'] === $level ? null : $opening);
    $out = '';
    foreach ($chapters as $i => $ch) {
        $parts = $level === 'h2' ? upv_case_split($ch['blocks'], 'h3') : [['title' => null, 'blocks' => $ch['blocks']]];
        $intro = ($parts && $parts[0]['title'] === null) ? array_shift($parts) : null;
        $blocks = $intro ? $intro['blocks'] : [];
        $has = upv_case_has_copy($blocks);
        $copy = $has ? upv_case_copy($blocks) : '';
        foreach ($parts as $k => $p) {
            $copy .= '<div class="upv-cs-part' . (($has || $k > 0) ? ' upv-cs-sep' : '') . '">' . ($p['title'] ? '<h3>' . upv_case_title($p['title']) . '</h3>' : '') . upv_case_copy($p['blocks']) . '</div>';
        }
        $out .= '<article class="upv-cs"><div class="upv-cs-head"><span class="upv-cs-n" aria-hidden="true">' . sprintf('%02d', $i + 1) . '</span><h2>' . upv_case_title($ch['title']) . '</h2></div><div class="upv-cs-main">' . $copy . '</div></article>';
        $shots = [];
        foreach (array_merge($blocks, ...array_map(fn($p) => $p['blocks'], $parts)) as $b) if ($b['t'] === 'image') $shots[] = $b['html'];
        if ($shots) {
            $out .= '<div class="upv-cs-shots' . (count($shots) % 2 === 1 ? ' upv-cs-odd' : '') . '">' . implode('', $shots) . '</div>';
        }
    }
    return $out;
}

/** Descriptive H1 of a case study (service, client, result): the post's own upv_h1 field wins, else the shared list keyed by the Slovak slug. */
function upv_ref_h1(int $id): string {
    $h1 = trim((string) get_post_meta($id, 'upv_h1', true));
    if ($h1 !== '') return $h1;
    static $map = null;
    if ($map === null) $map = (array) require UPV_DIR . 'includes/ref-h1-data.php';
    $sk_id = (int) apply_filters('wpml_object_id', $id, 'upv_referencia', true, 'sk');
    $sk_slug = (string) get_post_field('post_name', $sk_id ?: $id);
    return isset($map[$sk_slug]) ? upv_t($map[$sk_slug]) : '';
}

/** Expanding strips of the homepage projects, the current one replaced by the next catalog case. */
function upv_ref_showcase(int $current): string {
    $ids = get_posts(['suppress_filters' => false, 'post_type' => 'upv_referencia', 'post_status' => 'publish', 'numberposts' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'fields' => 'ids']);
    $home = array_values(array_filter($ids, fn($i) => (int) get_post_meta($i, 'upv_home', true) > 0));
    usort($home, fn($a, $b) => (int) get_post_meta($a, 'upv_home', true) <=> (int) get_post_meta($b, 'upv_home', true));
    $catalog = array_merge($home, array_values(array_diff($ids, $home)));
    $pick = array_slice(array_values(array_filter($catalog, fn($i) => $i !== $current)), 0, max(1, count($home)));
    $h = '<div class="upv-showcase upv-showcase-php">';
    foreach ($pick as $i) {
        $client = (string) get_post_meta($i, 'upv_client', true) ?: get_the_title($i);
        $stat = (string) get_post_meta($i, 'upv_stat', true);
        $url = get_permalink($i);
        $h .= '<div class="upv-strip"><div class="upv-strip-img">' . get_the_post_thumbnail($i, 'large', ['alt' => upv_t('Referencia') . ' ' . $client, 'loading' => 'lazy']) . '</div>'
            . '<div class="upv-strip-name"><p class="elementor-heading-title">' . esc_html($client) . '</p></div>'
            . '<div class="upv-strip-detail"><div class="upv-strip-body"><div class="upv-strip-copy"><p class="upv-strip-cat">' . esc_html((string) get_post_meta($i, 'upv_service', true)) . '</p><h3>' . esc_html($client) . '</h3>'
            . '<p class="upv-strip-sum">' . esc_html(get_the_excerpt($i)) . '</p><a class="upv-obtn upv-obtn-dark" href="' . esc_url($url) . '">' . upv_t('Pozrieť referenciu') . upv_icon('arrow-up-right', 16) . '</a></div>'
            . ($stat ? '<div class="upv-strip-stat upv-glow"><p class="upv-count upv-num">' . esc_html($stat) . '</p><p>' . esc_html((string) get_post_meta($i, 'upv_stat_label', true)) . '</p></div>' : '')
            . '</div></div></div>';
    }
    return $h . '</div>';
}

/** Article text as on Lovable: two images in a row sit side by side and a trailing "Zdroje" list becomes its own block. */
function upv_article_body(string $html): string {
    $sources = '';
    if (preg_match('~<p[^>]*>\s*Zdroje:?\s*</p>(.*)$~isu', $html, $m, PREG_OFFSET_CAPTURE)) {
        $tail = trim($m[1][0]);
        if ($tail !== '' && preg_match_all('~<p[^>]*>(.*?)</p>~isu', $tail, $ps) && trim(preg_replace('~<p[^>]*>.*?</p>~isu', '', $tail)) === '') {
            $items = []; $ok = true;
            foreach ($ps[1] as $p) {
                $text = html_entity_decode(wp_strip_all_tags($p), ENT_QUOTES, 'UTF-8');
                if (!preg_match('~https?://\S+~u', $text, $u)) { $ok = false; break; }
                $url = preg_replace('~[.,;)]+$~', '', $u[0]);
                $items[] = ['url' => $url, 'site' => preg_replace('~^www\.~', '', (string) (wp_parse_url($url, PHP_URL_HOST) ?: $url)), 'note' => trim(preg_replace('~https?://\S+~u', '', $text))];
            }
            if ($ok && $items) {
                $html = substr($html, 0, $m[0][1]);
                $sources = '<aside aria-labelledby="zdroje" class="upvt-src"><div class="upvt-src-h"><h2 id="zdroje">Zdroje</h2><p>' . count($items) . '</p></div><ol>';
                foreach ($items as $i => $s) {
                    $sources .= '<li><a href="' . esc_url($s['url']) . '" target="_blank" rel="noopener noreferrer nofollow"><span class="upvt-src-n" aria-hidden="true">' . sprintf('%02d', $i + 1) . '</span>'
                        . '<span class="upvt-src-t"><span class="upvt-src-s" translate="no">' . esc_html($s['site']) . '</span>' . ($s['note'] !== '' ? '<span class="upvt-src-x">' . esc_html($s['note']) . '</span>' : '') . '</span>'
                        . upv_icon('arrow-up-right', 16, 'upvt-src-a') . '</a></li>';
                }
                $sources .= '</ol></aside>';
            }
        }
    }
    $fig = '<figure\b(?![^>]*wp-block-table)[^>]*>(?:(?!</figure>|<table).)*</figure>';
    $html = preg_replace('~(' . $fig . ')\s*(' . $fig . ')~isu', '<div class="upvt-pair">$1$2</div>', $html);
    return '<div class="upvt-prose">' . $html . '</div>' . $sources;
}
