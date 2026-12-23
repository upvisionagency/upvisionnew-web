<?php
/**
 * Search positions (Dec 2026 analysis): the Slovak pages that sit on Google's second page get
 *  1. search titles and descriptions built around the phrase people type (set once, then editable in the Yoast box),
 *  2. a link from the body of every article to the service the topic belongs to (articles about agencies link to the home page),
 *  3. a short text block with the buying phrase on the home page and on the main service pages.
 * The language versions (texts in boost-i18n.php) get the same three things, with the phrases searched in that language.
 */
if (!defined('ABSPATH')) exit;
require_once __DIR__ . '/boost-i18n.php';

const UPV_BOOST_VER = '1';

/** Slovak path => [search title, description, new article headline (only where the old one was in capitals)]. */
const UPV_BOOST_SEO = [
    '' => ['Online marketingová agentúra | Digitálna agentúra UPVISION', 'Online marketingová a digitálna agentúra z Bratislavy a Senice. Google Ads, Meta Ads, sociálne siete, weby, SEO a AI v jednom tíme. Google Partner.'],
    'sluzby/ppc-reklama' => ['PPC agentúra: PPC reklama a správa kampaní | UPVISION', 'PPC agentúra s certifikátom Google Partner. Reklama na Googli, Facebooku, Instagrame aj v ChatGPT, meraná v objednávkach a dopytoch. Bezplatný audit PPC účtu.'],
    'sluzby/google-ads' => ['Google Ads agentúra: správa Google reklamy | UPVISION', 'Google Ads agentúra a Google Partner. Vytvoríme, spravujeme a optimalizujeme kampane vo vyhľadávaní, Shoppingu aj na YouTube. Správa od 290 € mesačne.'],
    'sluzby/seo' => ['SEO agentúra: SEO optimalizácia webu a GEO | UPVISION', 'SEO agentúra pre firmy a e-shopy. Technické a obsahové SEO, linkbuilding, lokálne SEO aj viditeľnosť v odpovediach AI (GEO). Začnite bezplatným auditom.'],
    'sluzby/socialne-siete' => ['Správa sociálnych sietí pre firmy | Agentúra UPVISION', 'Správa sociálnych sietí od 390 € mesačne: Facebook, Instagram aj LinkedIn. Tvoríme obsah a videá, ktoré budujú značku a prinášajú dopyty.'],
    'vsetko-co-potrebujete-vediet-o-reklame-na-youtube' => ['Reklama na YouTube: formáty, cena a nastavenie | UPVISION', 'Reklama na YouTube krok za krokom: formáty videoreklám, cielenie, ceny a nastavenie prvej kampane v Google Ads.'],
    'co-je-ssl-certifikat-a-preco-je-na-webe-potrebny' => ['SSL certifikát: čo to je a prečo ho web potrebuje | UPVISION', 'SSL certifikát jednoducho: čo to je, ako funguje a prečo ho každý web potrebuje pre bezpečnosť, dôveru návštevníkov aj SEO.'],
    'efektivna-instagram-reklama-pre-firemne-ucty' => ['Instagram reklama pre firmy: formáty, chyby a tipy | UPVISION', 'Reklama na Instagrame pre firemné účty: aké formáty použiť, ktorým chybám sa vyhnúť a ako nastaviť kampaň, ktorá prinesie zákazníkov.'],
    'tvorba-webovej-stranky-vo-wordpresse-krok-za-krokom' => ['Tvorba web stránok vo WordPresse krok za krokom | UPVISION', 'Tvorba web stránok vo WordPresse krok za krokom: doména, hosting, šablóna, pluginy a obsah. Návod pre jednoduchý firemný web.'],
    'google-moja-firma-profil' => ['Google Moja firma: ako optimalizovať firemný profil | UPVISION', 'Google Moja firma (Firemný profil na Googli): tipy, ako profil správne nastaviť a optimalizovať, aby vás zákazníci našli vo vyhľadávaní aj v Mapách.', 'Google Moja firma: tipy, ako správne optimalizovať profil'],
    'kolko-stoji-seo' => ['SEO cena a cenník: koľko stojí SEO optimalizácia | UPVISION', 'Koľko stojí SEO? Obsahové SEO v UPVISION stojí od 390 € mesačne bez DPH, linkbuilding od 249 €, technické SEO od 390 € jednorazovo.'],
    'co-je-sprava-webu-a-preco-je-potrebna' => ['Správa webu: čo zahŕňa a prečo ju potrebujete | UPVISION', 'Správa webu: čo zahŕňa, prečo je potrebná a čo za vás agentúra vyrieši, od aktualizácií po bezpečnosť a zálohy. V UPVISION od 49 € mesačne.'],
    'brand-branding-neodmyslitelna-sucast-znacky' => ['Branding značky: čo je brand a ako ho budovať | UPVISION', 'Branding a brand: prečo je značka viac ako logo, z čoho sa skladá a ako ju budovať, aby vás odlíšila od konkurencie.', 'Branding a brand: neodmysliteľná súčasť značky'],
    'bannerova-reklama-v-obsahovej-sieti-google' => ['Bannerová reklama Google: formáty a cielenie | UPVISION', 'Bannerová reklama v obsahovej sieti Google: formáty, cielenie a tipy, ako osloviť správne publikum a zvýšiť povedomie.', 'Bannerová reklama v obsahovej sieti Google'],
    'tvorba-eshopu-pozrite-co-vsetko-agentura-robi' => ['Tvorba e-shopu na mieru: čo všetko agentúra robí | UPVISION', 'Tvorba e-shopu na mieru: čo všetko pri nej agentúra rieši, od návrhu a dizajnu po spustenie a marketing.', 'Tvorba e-shopu: čo všetko agentúra robí'],
    'ako-vylepsit-instagram' => ['Ako vylepšiť Instagram Stories: 10 tipov | UPVISION', 'Ako vylepšiť Instagram Stories: 10 tipov, ako z príbehov dostať viac zhliadnutí a reakcií pre firemný profil.', 'Ako vylepšiť Instagram Stories: 10 tipov'],
    'co-je-digitalna-agentura-a-preco-je-klucova-pre-vas-online-uspech' => ['Čo je digitálna agentúra, čo robí a kedy ju potrebujete | UPVISION', 'Čo je digitálna agentúra, aké služby poskytuje a kedy sa firme oplatí. Vysvetlenie pojmu a tipy, podľa čoho si agentúru vybrať.'],
    'digitalna-reklamna-agentura-ako-motor-rastu-vasho-online-predaja' => ['Čo robí digitálna reklamná agentúra a ako pomáha predaju | UPVISION', 'Digitálna reklamná agentúra pomáha firmám rásť v online prostredí vďaka dátam, stratégii a marketingu, ktorý prináša merateľné výsledky.'],
    'online-reklamna-agentura-alebo-marketingova-agentura-tento-rozdiel-rozhoduje-o-vasom-uspechu' => ['Online reklamná vs. marketingová agentúra: aký je rozdiel? | UPVISION', 'Rozdiel medzi online reklamnou a marketingovou agentúrou rozhoduje o vašom online raste. Zistite, čo je pre vás vhodnejšie.'],
];

/* Runs once after the update, in wp-admin. The previous values stay in the option upv_boost_backup. */
add_action('admin_init', function () {
    if (get_option('upv_boost_ver') === UPV_BOOST_VER || wp_doing_ajax() || !current_user_can('manage_options')) return;
    update_option('upv_boost_ver', UPV_BOOST_VER, false); // first, so a failure half-way cannot loop
    $backup = (array) get_option('upv_boost_backup', []);
    $done = 0;
    foreach (UPV_BOOST_SEO as $path => $it) {
        $post = upv_post_by_path($path);
        // the front page option can resolve to a translation in wp-admin: always take the Slovak page
        if ($post && $path === '') $post = get_post((int) apply_filters('wpml_object_id', $post->ID, 'page', true, 'sk')) ?: $post;
        if (!$post || $post->post_status !== 'publish') continue;
        if (!isset($backup[$post->ID])) $backup[$post->ID] = [
            'title' => (string) get_post_meta($post->ID, '_yoast_wpseo_title', true),
            'desc' => (string) get_post_meta($post->ID, '_yoast_wpseo_metadesc', true),
            'post_title' => $post->post_title,
        ];
        update_post_meta($post->ID, '_yoast_wpseo_title', wp_slash($it[0]));
        update_post_meta($post->ID, '_yoast_wpseo_metadesc', wp_slash($it[1]));
        if (!empty($it[2]) && $post->post_type === 'post') {
            wp_update_post(['ID' => $post->ID, 'post_title' => wp_slash($it[2])]); // saving also refreshes Yoast's stored copy
        } else {
            clean_post_cache($post->ID);
            do_action('wp_insert_post', $post->ID, get_post($post->ID), true);
        }
        $done++;
    }
    update_option('upv_boost_backup', $backup, false);
    if (function_exists('upv_cache_purge')) upv_cache_purge();
    set_transient('upv_boost_notice', $done, HOUR_IN_SECONDS);
}, 30);
/* The same for the language versions: the Slovak page is found first, then its translation by id, so no other language is touched. */
add_action('admin_init', function () {
    if (get_option('upv_boost_tr_ver') === UPV_BOOST_TR_VER || wp_doing_ajax() || !current_user_can('manage_options')) return;
    update_option('upv_boost_tr_ver', UPV_BOOST_TR_VER, false);
    $backup = (array) get_option('upv_boost_backup', []);
    $done = 0;
    foreach (UPV_BOOST_TR_SEO as $lang => $items) {
        foreach ($items as $path => $it) {
            $src = upv_post_by_path($path);
            $sk = $src ? (int) apply_filters('wpml_object_id', $src->ID, 'page', false, 'sk') : 0;
            $id = $sk ? (int) apply_filters('wpml_object_id', $sk, 'page', false, $lang) : 0;
            $post = $id && $id !== $sk ? get_post($id) : null;
            if (!$post || $post->post_type !== 'page' || $post->post_status !== 'publish') continue;
            $info = apply_filters('wpml_post_language_details', null, $post->ID);
            if (!is_array($info) || strtok((string) ($info['language_code'] ?? ''), '-_') !== $lang) continue;
            if (!isset($backup[$post->ID])) $backup[$post->ID] = [
                'title' => (string) get_post_meta($post->ID, '_yoast_wpseo_title', true),
                'desc' => (string) get_post_meta($post->ID, '_yoast_wpseo_metadesc', true),
                'post_title' => $post->post_title,
            ];
            update_post_meta($post->ID, '_yoast_wpseo_title', wp_slash($it[0]));
            update_post_meta($post->ID, '_yoast_wpseo_metadesc', wp_slash($it[1]));
            clean_post_cache($post->ID);
            do_action('wp_insert_post', $post->ID, get_post($post->ID), true);
            $done++;
        }
    }
    update_option('upv_boost_backup', $backup, false);
    update_option('upv_boost_tr_done', $done, false);
    if (function_exists('upv_cache_purge')) upv_cache_purge();
}, 31);
add_action('admin_notices', function () {
    $n = get_transient('upv_boost_notice');
    if ($n === false) return;
    delete_transient('upv_boost_notice');
    echo '<div class="notice notice-success is-dismissible"><p>UPVISION web: nové titulky a popisy pre vyhľadávače sú nastavené na ' . (int) $n . ' stránkach. Dajú sa ďalej upravovať v poli Yoast SEO.</p></div>';
});

/* ---------- Links from the article body ---------- */

/** Slovak texts of the box; the other languages are in UPV_BOOST_TR_BOX. 'anchors': service key (see UPV_LINK_RULES) => link text. */
const UPV_BOOST_BOX_SK = [
    'agency' => '<strong>Hľadáte digitálnu agentúru?</strong> UPVISION je <a href="%1$s">online marketingová a digitálna agentúra</a> z Bratislavy a Senice. Reklamu, sociálne siete, weby, SEO aj AI u nás rieši jeden tím. Začať môžete <a href="%2$s">bezplatným auditom</a>.',
    'service' => '<strong>Chcete to nechať na nás?</strong> Pozrite si službu <a href="%1$s">%3$s</a> alebo si vypýtajte <a href="%2$s">bezplatný audit</a>.',
    'anchors' => ['seo' => 'SEO optimalizácia', 'google-ads' => 'správa Google Ads', 'meta-ads' => 'reklama na Facebooku a Instagrame', 'video' => 'video reklamy', 'social' => 'správa sociálnych sietí',
        'web' => 'tvorba webov a e‑shopov', 'ai' => 'AI riešenia', 'analytics' => 'analytika a meranie', 'brand' => 'branding', 'full' => 'kompletný marketing na kľúč', 'ppc' => 'PPC reklama'],
];

/** The box for one article: agency topics point to the home page, everything else to the matching service. The topic is read from the Slovak title. */
function upv_boost_box(int $post_id): string {
    $lang = upv_lang();
    $t = $lang === 'sk' ? UPV_BOOST_BOX_SK : (UPV_BOOST_TR_BOX[$lang] ?? null);
    if (!$t) return '';
    $sk = (int) apply_filters('wpml_object_id', $post_id, 'post', true, 'sk') ?: $post_id;
    $title = (string) get_post_field('post_title', $sk);
    $contact = esc_url(upv_url('/kontakt/'));
    if (preg_match('~agentúr~iu', $title)) return '<aside class="upvt-inline-cta"><p>' . sprintf($t['agency'], esc_url(upv_url('/')), $contact) . '</p></aside>';
    $key = upv_link_services($post_id)[0] ?? 'full';
    if (preg_match('~moja firma|firemn\w+ profil|lokáln~iu', $title)) $key = 'seo'; // Google Business Profile is local SEO, not advertising
    $path = UPV_LINK_RULES[$key][0] ?? '';
    if ($key === 'google-ads' && preg_match('~\bppc\b~iu', $title)) { $path = '/sluzby/ppc-reklama'; $key = 'ppc'; }
    $text = $t['anchors'][$key] ?? '';
    $page = $path !== '' ? upv_page(trim($path, '/')) : null;
    if (!$page || $page->post_status !== 'publish' || $text === '') return '';
    return '<aside class="upvt-inline-cta"><p>' . sprintf($t['service'], esc_url(get_permalink($page)), $contact, esc_html($text)) . '</p></aside>';
}

/** Puts the box after the given top-level paragraph (not inside a list, quote or table); at the end when the text is shorter. */
function upv_boost_insert(string $html, string $box, int $after): string {
    if ($box === '') return $html;
    $depth = 0; $seen = 0;
    if (preg_match_all('~<(/?)(p|ul|ol|blockquote|table|figure)\b[^>]*>~i', $html, $m, PREG_OFFSET_CAPTURE)) {
        foreach ($m[0] as $i => $tag) {
            $closing = $m[1][$i][0] === '/'; $name = strtolower($m[2][$i][0]);
            if ($name !== 'p') { $depth += $closing ? -1 : 1; continue; }
            if ($closing && $depth <= 0 && ++$seen === $after) {
                $pos = $tag[1] + strlen($tag[0]);
                return substr($html, 0, $pos) . $box . substr($html, $pos);
            }
        }
    }
    return $html . $box;
}
add_filter('the_content', function ($html) {
    if (!is_singular('post') || !in_the_loop() || !is_main_query() || is_admin()) return $html;
    if (str_contains($html, 'upvt-inline-cta')) return $html;
    return upv_boost_insert($html, upv_boost_box(get_the_ID()), 4);
}, 35);

/* ---------- Text block with the buying phrase on the home page and the service pages ---------- */

/** Slovak page path => [class that marks the section the block goes in front of, heading, paragraphs]. Links are Slovak paths. The other languages: UPV_BOOST_TR_BLOCKS. */
const UPV_BOOST_BLOCKS = [
    '' => ['upv-faq', 'Digitálna marketingová agentúra, kde reklamu, web aj dáta rieši jeden tím', [
        'UPVISION je online marketingová a digitálna agentúra z Bratislavy a Senice. Od roku 2015 spravujeme firmám na Slovensku, v Česku a Chorvátsku <a href="/sluzby/google-ads/">Google Ads</a> a <a href="/sluzby/meta-ads/">Meta Ads</a>, staráme sa o <a href="/sluzby/socialne-siete/">sociálne siete</a>, tvoríme <a href="/sluzby/weby-a-eshopy/">weby a e‑shopy</a>, robíme <a href="/sluzby/seo/">SEO</a> a nasadzujeme <a href="/sluzby/ai-riesenia/">AI riešenia</a>.',
        'Ako digitálna agentúra nepredávame jednotlivé kanály, ale výsledok: viac dopytov a objednávok. Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém. Ceny nájdete v <a href="/cennik/">cenníku služieb</a> a osobne sa stretneme v <a href="/marketingova-agentura-bratislava/">Bratislave</a> aj v <a href="/marketingova-agentura-senica/">Senici</a>.',
    ]],
    'sluzby/ppc-reklama' => ['upv-faq', 'PPC agentúra s certifikátom Google Partner', [
        'Ako PPC agentúra spravujeme kampane v <a href="/sluzby/google-ads/">Google Ads</a>, <a href="/sluzby/meta-ads/">Meta Ads</a>, TikTok Ads aj reklamu v ChatGPT. Postaráme sa o audit účtu, PPC stratégiu, meranie konverzií, tvorbu reklám aj priebežnú optimalizáciu.',
        'Správa PPC kampaní stojí od 249 € mesačne bez DPH pri Meta Ads a od 290 € mesačne pri Google Ads. Podrobnosti sú v <a href="/cennik/">cenníku služieb</a> a v článku <a href="/kolko-stoji-reklama-na-googli/">Koľko stojí reklama na Googli</a>. Výsledky klientov nájdete v <a href="/referencie/">referenciách</a>.',
    ]],
    'sluzby/google-ads' => ['upv-faq', 'Google Ads agentúra a Google Partner', [
        'Ako Google Ads agentúra spravujeme kampane vo vyhľadávaní, v Nákupoch Google (Shopping), Performance Max aj na YouTube. Začíname auditom účtu a nastavením merania, aby bolo jasné, ktoré kampane prinášajú dopyty a objednávky.',
        'Správa Google Ads stojí od 290 € mesačne bez DPH, úvodné nastavenie účtu od 290 € jednorazovo. Viac v <a href="/cennik/">cenníku služieb</a> a v článku <a href="/kolko-stoji-reklama-na-googli/">Koľko stojí reklama na Googli</a>. Ďalšie kanály rieši naša <a href="/sluzby/ppc-reklama/">PPC reklama</a>.',
    ]],
    'sluzby/seo' => ['upv-faq', 'SEO agentúra pre firmy a e‑shopy', [
        'Ako SEO agentúra riešime všetko, čo rozhoduje o pozíciách vo vyhľadávaní: SEO audit a stratégiu, technické SEO, obsah, linkbuilding aj lokálne SEO. K tomu pridávame GEO, teda optimalizáciu pre odpovede AI vyhľadávačov, ako sú ChatGPT a režim AI od Googlu.',
        'Obsahové SEO stojí od 390 € mesačne bez DPH a linkbuilding od 249 € mesačne. Viac v článku <a href="/kolko-stoji-seo/">Koľko stojí SEO</a> a v <a href="/cennik/">cenníku služieb</a>. Ako sa SEO a AI vyhľadávanie dopĺňajú, vysvetľujeme v článku <a href="/co-je-seo-a-geo/">Čo je SEO a GEO</a>.',
    ]],
    'sluzby/socialne-siete' => ['upv-faq', 'Správa sociálnych sietí pre firmy', [
        'Správa sociálnych sietí v UPVISION zahŕňa obsahový plán, tvorbu príspevkov a videí, komunikáciu so sledovateľmi aj platenú reklamu. Staráme sa o Facebook, Instagram a LinkedIn a obsah prepájame s <a href="/sluzby/meta-ads/">reklamou na Facebooku a Instagrame</a>.',
        'Cena správy sociálnych sietí je od 390 € mesačne bez DPH za 8 až 12 príspevkov na dvoch sieťach. Čo cena zahŕňa, rozoberáme v článku <a href="/sprava-socialnych-sieti-cena/">Správa sociálnych sietí: cena</a>, ostatné ceny sú v <a href="/cennik/">cenníku služieb</a>.',
    ]],
    'sluzby/weby-a-eshopy' => ['upv-tone-red', 'Tvorba e‑shopov a web stránok na mieru', [
        'Tvorba e‑shopu na mieru aj tvorba web stránok u nás znamená celý proces: UX a dizajn, programovanie, integrácie, meranie a napojenie na reklamu. Web tak nie je len vizitka, ale miesto, ktoré z návštevy spraví dopyt alebo objednávku.',
        'Tvorba webových stránok stojí od 1 190 € a tvorba e‑shopu od 2 790 € bez DPH. Viac v článkoch <a href="/kolko-stoji-e-shop/">Koľko stojí e‑shop</a> a <a href="/kolko-stoji-webstranka/">Koľko stojí webstránka</a> a v <a href="/cennik/">cenníku služieb</a>.',
    ]],
];

function upv_boost_block_html(array $b): string {
    $ps = '';
    foreach ($b[2] as $p) $ps .= '<p>' . preg_replace_callback('~href="(/[^"]*)"~', fn($m) => 'href="' . esc_url(upv_url($m[1])) . '"', $p) . '</p>';
    return '<section class="upv-kw upv-tone-white"><div class="upvt-wrap"><div class="upv-kw-in"><h2 class="upvt-h2">' . esc_html($b[1]) . '</h2><div class="upv-kw-txt">' . $ps . '</div></div></div></section>';
}
/** The block of the page being shown, in its language, or null. */
function upv_boost_current(): ?array {
    static $b = false;
    if ($b !== false) return $b;
    $b = null;
    if (is_admin() || !is_page()) return $b;
    $page = get_queried_object();
    if (!$page instanceof WP_Post) return $b;
    $lang = upv_lang();
    $sk = $lang === 'sk' ? $page->ID : (int) apply_filters('wpml_object_id', $page->ID, 'page', false, 'sk');
    if (!$sk) return $b;
    $path = is_front_page() ? '' : trim((string) get_page_uri($sk), '/');
    $base = UPV_BOOST_BLOCKS[$path] ?? null;
    if (!$base || $lang === 'sk') return $b = $base;
    $tr = UPV_BOOST_TR_BLOCKS[$lang][$path] ?? null;
    return $b = $tr ? [$base[0], $tr[0], $tr[1]] : null;
}
/* Printed in front of the first top-level section that holds the marker text (the FAQ section on most pages). */
add_action('elementor/frontend/container/before_render', function ($element) {
    static $printed = false;
    if ($printed || !did_action('wp') || $element->get_data('isInner')) return;
    $b = upv_boost_current();
    if (!$b) return;
    if (!str_contains((string) wp_json_encode($element->get_raw_data(), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), $b[0])) return;
    $printed = true;
    echo upv_boost_block_html($b);
});
/** Safety net on the finished page: when the hook above printed nothing, the block is placed in front of that section in the HTML. */
function upv_boost_fallback(string $html): string {
    if (!did_action('wp') || str_contains($html, 'class="upv-kw ')) return $html;
    $b = upv_boost_current();
    if (!$b) return $html;
    $marker = '~<(?:section|div)\b[^>]*class="[^"]*\b' . preg_quote($b[0], '~') . '\b~';
    $body = (int) stripos($html, '<body');
    if (!preg_match($marker, $html, $m, PREG_OFFSET_CAPTURE, $body)) return $html;
    if (!preg_match_all('~<(?:section|div)\b[^>]*\be-parent\b[^>]*>~', $html, $tops, PREG_OFFSET_CAPTURE)) return $html;
    $at = -1;
    foreach ($tops[0] as $top) if ($top[1] <= $m[0][1]) $at = $top[1]; // the marked section itself, or the top-level section around it
    if ($at < $body) return $html;
    return substr($html, 0, $at) . upv_boost_block_html($b) . substr($html, $at);
}
