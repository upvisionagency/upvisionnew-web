<?php
/** Kariéra: job ads (wp-admin > Kariéra) keep their original addresses /pracovna-pozicia/<slug>/. */
if (!defined('ABSPATH')) exit;

add_action('init', function () {
    foreach (['upv_salary', 'upv_start'] as $key) {
        register_post_meta('upv_kariera', $key, ['type' => 'string', 'single' => true, 'show_in_rest' => true, 'auth_callback' => fn() => current_user_can('edit_posts')]);
    }
}, 11);
add_filter('upv_admin_fields', function ($boxes) {
    $boxes['upv_kariera'] = ['upv_location' => 'Miesto práce', 'upv_type' => 'Typ úväzku', 'upv_salary' => 'Plat (napr. od 1500€)', 'upv_start' => 'Nástup (napr. ihneď)'];
    return $boxes;
});

function upv_job_facts(int $id): array {
    return array_filter([
        upv_t('Nástup') => (string) get_post_meta($id, 'upv_start', true),
        upv_t('Lokalita') => (string) get_post_meta($id, 'upv_location', true),
        upv_t('Úväzok') => (string) get_post_meta($id, 'upv_type', true),
        upv_t('Plat') => (string) get_post_meta($id, 'upv_salary', true),
    ]);
}

/** Application form; $position is stored with the submission. */
function upv_job_form(string $position = ''): string {
    return '<div class="upv-form-light upv-job-form"><form class="upv-form" method="post" novalidate>'
        . '<input type="hidden" name="formType" value="career"><input type="hidden" name="position" value="' . esc_attr($position) . '">'
        . '<input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="' . upv_t('Toto pole nevypĺňajte') . '">'
        . '<label><span class="upv-lbl">' . upv_t('Meno') . '</span><input required name="name" autocomplete="name" type="text"></label>'
        . '<label><span class="upv-lbl">E-mail</span><input required type="email" name="email" autocomplete="email"></label>'
        . '<label><span class="upv-lbl">' . upv_t('Telefón') . '</span><input type="tel" name="phone" autocomplete="tel"></label>'
        . '<label><span class="upv-lbl">' . upv_t('Odkaz na životopis alebo LinkedIn') . '</span><input name="web" type="text" placeholder="https://"></label>'
        . '<label class="upv-span"><span class="upv-lbl">' . upv_t('Správa') . '</span><textarea name="message" rows="5"></textarea></label>'
        . '<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="' . esc_url(upv_url('/informacna-povinnost-gdpr/')) . '" target="_blank">' . upv_t('Súhlasím so spracovaním osobných údajov na účely výberového konania.') . '</a></span></label>'
        . '<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">' . upv_t('Odoslať správu') . '</button><p class="upv-msg" role="status" style="margin:0"></p></div>'
        . '<p class="upv-span upv-note">' . upv_t('Životopis môžete poslať aj e-mailom na') . ' <a href="mailto:jan.majek@upvision.sk">jan.majek@upvision.sk</a>.</p>'
        . '</form></div>';
}
add_shortcode('upv_job_form', fn($atts) => upv_job_form((string) (shortcode_atts(['position' => ''], $atts)['position'])));

/** [upv_jobs]: open positions as cards. */
add_shortcode('upv_jobs', function () {
    $ids = get_posts(['suppress_filters' => false, 'post_type' => 'upv_kariera', 'post_status' => 'publish', 'numberposts' => -1, 'orderby' => 'menu_order date', 'order' => 'ASC', 'fields' => 'ids']);
    if (!$ids) return '<p class="upv-jobs-none">' . upv_t('Momentálne nemáme otvorenú žiadnu pozíciu. Životopis nám môžete poslať cez formulár nižšie.') . '</p>';
    $h = '<ul class="upv-jobs">';
    foreach ($ids as $id) {
        $facts = array_values(array_filter([get_post_meta($id, 'upv_location', true), get_post_meta($id, 'upv_type', true), get_post_meta($id, 'upv_salary', true)]));
        $h .= '<li><a class="upv-job" href="' . esc_url(get_permalink($id)) . '"><span class="upv-job-t">' . esc_html(get_the_title($id)) . '</span>'
            . '<span class="upv-job-f">' . implode('<i aria-hidden="true">•</i>', array_map('esc_html', $facts)) . '</span>'
            . '<span class="upv-job-c">' . upv_t('Viac informácií') . upv_icon('arrow-up-right', 16) . '</span></a></li>';
    }
    return $h . '</ul>';
});

/** JobPosting structured data on a job ad. */
add_action('wp_head', function () {
    if (!is_singular('upv_kariera')) return;
    $id = get_queried_object_id();
    $data = [
        '@context' => 'https://schema.org', '@type' => 'JobPosting', 'title' => get_the_title($id),
        'description' => wp_kses_post(apply_filters('the_content', get_post_field('post_content', $id))),
        'datePosted' => get_the_date('c', $id), 'employmentType' => 'FULL_TIME', 'directApply' => true,
        'hiringOrganization' => ['@type' => 'Organization', 'name' => 'UPVISION', 'sameAs' => home_url('/')],
        'jobLocation' => ['@type' => 'Place', 'address' => ['@type' => 'PostalAddress', 'streetAddress' => 'Hurbanova 40/2941', 'addressLocality' => 'Senica', 'postalCode' => '905 01', 'addressCountry' => 'SK']],
    ];
    echo '<script type="application/ld+json">' . wp_json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . '</script>' . "\n";
});
