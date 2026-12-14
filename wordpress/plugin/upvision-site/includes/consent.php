<?php
/** Cookie consent (Google Consent Mode v2) and the tag manager, which loads only once its ID is set in Nastavenia > UPVISION. */
if (!defined('ABSPATH')) exit;

/* Consent defaults go first in <head>, before any tag: everything denied until the visitor answers. */
add_action('wp_head', function () {
    ?>
<script>/* The old Cookiebot banner still sits in the GTM container: never load it, our own bar handles consent. */(function(){var b=/cookiebot\.(com|eu)/i;['appendChild','insertBefore'].forEach(function(m){var o=Node.prototype[m];Node.prototype[m]=function(n){if(n&&n.tagName==='SCRIPT'&&b.test(n.src||'')){setTimeout(function(){n.onerror&&n.onerror(new Event('error'));},0);return n;}return o.apply(this,arguments);};});})();
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500});
(function(){var any=0,s={analytics:['analytics_storage'],advertising:['ad_storage','ad_user_data','ad_personalization']};for(var p in s){var c=null;try{var v=JSON.parse(localStorage.getItem('cookie_consent_'+p)||'null');if(v&&(v.choice==='denied'||(v.choice==='granted'&&Date.now()-v.at<365*864e5)))c=v.choice;}catch(e){}if(navigator.globalPrivacyControl===true)c='denied';if(!c)continue;var u={};s[p].forEach(function(k){u[k]=c;});gtag('consent','update',u);any=1;}if(any)dataLayer.push({event:'cookie_consent_update'});})();</script>
<?php
    $gtm = upv_gtm_id();
    if ($gtm) : ?>
<script>/* GTM loads on the visitor's first interaction, so it never slows the first paint. */(function(w,d,i){var done=0,ev=['pointerdown','keydown','touchstart','scroll','mousemove','wheel'];function go(){if(done)return;done=1;ev.forEach(function(e){w.removeEventListener(e,go,{passive:true});});w.dataLayer=w.dataLayer||[];w.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j);}ev.forEach(function(e){w.addEventListener(e,go,{passive:true});});w.upvLoadGtm=go;})(window,document,<?php echo wp_json_encode($gtm); ?>);</script>
<?php endif;
    $gsc = trim((string) get_option('upv_gsc_verification', ''));
    if ($gsc) echo '<meta name="google-site-verification" content="' . esc_attr($gsc) . '">' . "\n";
}, 1);
add_action('wp_body_open', function () {
    $gtm = upv_gtm_id();
    if ($gtm) echo '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=' . esc_attr($gtm) . '" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>';
});
function upv_gtm_id(): string {
    $id = strtoupper(trim((string) get_option('upv_gtm_id', '')));
    // Logged-in editors are not measured.
    return preg_match('/^GTM-[A-Z0-9]+$/', $id) && !current_user_can('edit_posts') ? $id : '';
}
add_action('wp_enqueue_scripts', function () {
    wp_enqueue_style('upv-cookie', UPV_URL . 'assets/cookie.css', [], (string) filemtime(UPV_DIR . 'assets/cookie.css'));
    wp_enqueue_script('upv-cookie', UPV_URL . upv_asset_js('cookie'), [], (string) filemtime(UPV_DIR . upv_asset_js('cookie')), ['in_footer' => true, 'strategy' => 'defer']);
}, 999);

/* Nastavenia > UPVISION: IDs the owner fills in without touching code. */
add_action('admin_init', function () {
    foreach (['upv_gtm_id', 'upv_gsc_verification', 'upv_recaptcha_site', 'upv_recaptcha_secret', 'upv_form_to', 'upv_form_cc'] as $k) register_setting('upv_settings', $k, ['sanitize_callback' => 'sanitize_text_field']);
});
add_action('admin_menu', function () {
    add_options_page('UPVISION', 'UPVISION', 'manage_options', 'upv-settings', function () {
        $fields = [
            'upv_gtm_id' => ['Google Tag Manager ID', 'Napr. GTM-XXXXXXX. Cez GTM sa nasadzuje GA4, Google Ads aj Meta pixel. Značky sa spustia až po súhlase v cookie lište.'],
            'upv_gsc_verification' => ['Google Search Console – overovací kód', 'Hodnota z meta značky google-site-verification (len kód, nie celá značka).'],
            'upv_form_to' => ['E-mail pre formuláre', 'Kam chodia správy z formulárov. Prázdne = jan.majek@upvision.sk. Odosiela sa z hello@upvision.sk.'],
            'upv_form_cc' => ['Kópia správ z formulárov', 'Kto dostane kópiu každého dopytu. Viac adries oddeľte čiarkou. Prázdne = bez kópie.'],
            'upv_recaptcha_site' => ['Google reCAPTCHA v3 – kľúč webu (site key)', 'Ochrana formulárov pred spamom. Kľúče vytvoríte na google.com/recaptcha/admin (typ „Score based (v3)“, doména webu). Prázdne = len skrytá pasca a časový limit.'],
            'upv_recaptcha_secret' => ['Google reCAPTCHA v3 – tajný kľúč (secret key)', ''],
        ];
        echo '<div class="wrap"><h1>UPVISION – nastavenia webu</h1><form method="post" action="options.php">';
        settings_fields('upv_settings');
        echo '<table class="form-table" role="presentation">';
        foreach ($fields as $k => [$label, $help]) {
            echo '<tr><th scope="row"><label for="' . esc_attr($k) . '">' . esc_html($label) . '</label></th><td><input type="' . ($k === 'upv_recaptcha_secret' ? 'password' : 'text') . '" class="regular-text" id="' . esc_attr($k) . '" name="' . esc_attr($k) . '" value="' . esc_attr((string) get_option($k, '')) . '" autocomplete="off">'
                . ($help ? '<p class="description">' . esc_html($help) . '</p>' : '') . '</td></tr>';
        }
        echo '</table>';
        do_action('upv_settings_extra');
        submit_button();
        echo '</form></div>';
    });
});
