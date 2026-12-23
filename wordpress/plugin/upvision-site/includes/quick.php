<?php
/**
 * More enquiries from phones:
 *  - a short audit form printed inside the home page hero, right after its intro block (text, buttons, badges);
 *  - a bar fixed to the bottom of phone screens with "free audit" and "call" (styles and behaviour in assets/upv.css, upv.js).
 */
if (!defined('ABSPATH')) exit;

function upv_quick_form_html(): string {
    $t = 'upv_t';
    return '<section class="upv-quick upv-form-light" id="upv-quick" aria-labelledby="upv-quick-h"><div class="upv-quick-in">'
        . '<div class="upv-quick-txt"><span class="upv-quick-k">' . esc_html($t('Bezplatný audit')) . '</span>'
        . '<h2 id="upv-quick-h">' . esc_html($t('Zistite, kde váš marketing stráca zákazníkov')) . '</h2>'
        . '<p>' . esc_html($t('Nechajte nám kontakt. Do 24 hodín v pracovný deň sa ozveme a povieme vám, čo by sme zmenili ako prvé.')) . '</p></div>'
        . '<form class="upv-form" method="post" novalidate>'
        . '<input type="hidden" name="formType" value="audit"><input type="hidden" name="goal" value="Krátky formulár na úvodnej stránke">'
        . '<input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="' . esc_attr($t('Toto pole nevypĺňajte')) . '">'
        . '<label><span class="upv-lbl">' . esc_html($t('Meno')) . '</span><input required name="name" autocomplete="name" type="text"></label>'
        . '<label><span class="upv-lbl">' . esc_html($t('Telefón')) . '</span><input type="tel" name="phone" autocomplete="tel"></label>'
        . '<label><span class="upv-lbl">E-mail</span><input required type="email" name="email" autocomplete="email"></label>'
        . '<label class="upv-consent"><input type="checkbox" required name="privacyConsent"><span><a href="' . esc_url(upv_url('/informacna-povinnost-gdpr/')) . '" target="_blank">' . esc_html($t('Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.')) . '</a></span></label>'
        . '<button type="submit">' . esc_html($t('Chcem bezplatný audit')) . '</button>'
        . '<p class="upv-msg" role="status"></p>'
        . '<ul class="upv-quick-pts"><li>' . esc_html($t('Nezáväzne a zadarmo')) . '</li><li>' . esc_html($t('Odpoveď do 24 hodín')) . '</li><li>' . esc_html($t('Od roku 2015')) . '</li></ul>'
        . '</form></div></section>';
}

/*
 * Placement. The hero is the top-level container with the class upv-hero; inside its boxed container the intro block is the
 * child container that holds the "#audit" button. Element ids differ between language copies, so the block is found by
 * position and content. When no such block is met, the form is printed right after the hero instead.
 */
$GLOBALS['upv_quick'] = ['depth' => -1, 'done' => false];
add_action('elementor/frontend/container/before_render', function ($el) {
    $q = &$GLOBALS['upv_quick'];
    if ($q['done'] || !did_action('wp') || !is_front_page()) return;
    if ($q['depth'] < 0) {
        if (!$el->get_data('isInner') && str_contains(' ' . (string) $el->get_settings('css_classes') . ' ', ' upv-hero ')) $q['depth'] = 0;
        return;
    }
    $q['depth']++;
}, 5);
add_action('elementor/frontend/container/after_render', function ($el) {
    $q = &$GLOBALS['upv_quick'];
    if ($q['done'] || $q['depth'] < 0) return;
    if ($q['depth'] === 0) { // the hero itself closes and nothing was printed
        $q['done'] = true;
        echo upv_quick_form_html();
        return;
    }
    if ($q['depth'] === 2 && str_contains((string) wp_json_encode($el->get_raw_data(), JSON_UNESCAPED_SLASHES), '#audit')) {
        $q['done'] = true;
        echo upv_quick_form_html();
        return;
    }
    $q['depth']--;
}, 5);

/* Bottom bar for phones. The link goes to the contact page; upv.js points it at the form of the current page when there is one. */
add_action('wp_footer', function () {
    if (is_admin() || is_404()) return;
    $phone = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>';
    echo '<nav class="upv-bar" aria-label="' . esc_attr(upv_t('Rýchly kontakt')) . '">'
        . '<a class="upv-bar-a" href="' . esc_url(upv_url('/kontakt/')) . '">' . esc_html(upv_t('Audit zadarmo')) . '</a>'
        . '<a class="upv-bar-c" href="tel:+421918995516">' . $phone . esc_html(upv_t('Zavolať')) . '</a></nav>';
}, 5);
