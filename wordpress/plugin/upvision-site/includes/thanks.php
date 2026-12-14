<?php
/**
 * Thank-you e-mail to the visitor after a form submission, in the language of the page.
 * Texts follow /mnt/project-files/lovable/dakovne-emaily.md (Jan's approved draft), localized per market.
 */
if (!defined('ABSPATH')) exit;

/** Jan 14 Dec 2026: hello@upvision.sk only sends; enquiries and replies go to jan.majek@upvision.sk. */
const UPV_FORM_SENDER = 'hello@upvision.sk';
const UPV_FORM_TO = 'jan.majek@upvision.sk';

function upv_thanks_texts(): array {
    $sk = [
        'hello' => 'Dobrý deň, %s,', 'hello0' => 'Dobrý deň,',
        'contact' => ['Ďakujeme, vašu správu sme dostali', "ďakujeme, že ste nám napísali. Vašu správu sme dostali a ozveme sa vám do 24 hodín v pracovné dni.\n\nAk je to súrne, zavolajte nám na +421 918 995 516."],
        'audit' => ['Ďakujeme za záujem o bezplatný audit', "ďakujeme za záujem o bezplatný marketingový audit. Pozrieme sa na váš web a do 24 hodín v pracovné dni sa vám ozveme s ďalším postupom a termínom krátkeho hovoru."],
        'career' => ['Ďakujeme za váš záujem o prácu v UPVISION', "ďakujeme za vašu reakciu%s. Prejdeme ju a ozveme sa vám najneskôr do 7 pracovných dní."],
        'pos' => ' na pozíciu %s',
        'newsletter' => ['Vitajte medzi odberateľmi tipov UPVISION', "ďakujeme za prihlásenie. Raz za čas vám pošleme praktické tipy z Google Ads, Meta, SEO a webov, ktoré používame u klientov.\n\nOdhlásiť sa môžete kedykoľvek, stačí odpovedať na tento e-mail."],
        'sent' => 'Čo ste nám poslali:', 'bye' => "S pozdravom\ntím UPVISION",
        'cta' => ['Pozrite si naše referencie', '/referencie/'], 'tag' => 'Online marketingová a IT agentúra',
        'labels' => ['Meno' => 'Meno', 'E-mail' => 'E-mail', 'Telefón' => 'Telefón', 'Web' => 'Web', 'Odvetvie' => 'Odvetvie', 'Cieľ' => 'Cieľ', 'Pozícia' => 'Pozícia', 'Správa' => 'Správa'],
    ];
    return [
        'sk' => $sk,
        'cs' => [
            'cta' => ['Podívejte se na naše reference', '/cs/reference/'], 'tag' => 'Online marketingová a IT agentura',
            'hello' => 'Dobrý den, %s,', 'hello0' => 'Dobrý den,',
            'contact' => ['Děkujeme, vaši zprávu jsme obdrželi', "děkujeme, že jste nám napsali. Vaši zprávu jsme obdrželi a ozveme se vám do 24 hodin v pracovní dny.\n\nPokud to spěchá, zavolejte nám na +421 918 995 516."],
            'audit' => ['Děkujeme za zájem o audit zdarma', "děkujeme za zájem o marketingový audit zdarma. Podíváme se na váš web a do 24 hodin v pracovní dny se vám ozveme s dalším postupem a termínem krátkého hovoru."],
            'career' => ['Děkujeme za váš zájem o práci v UPVISION', "děkujeme za vaši reakci%s. Projdeme ji a ozveme se vám nejpozději do 7 pracovních dnů."],
            'pos' => ' na pozici %s',
            'newsletter' => ['Vítejte mezi odběrateli tipů UPVISION', "děkujeme za přihlášení. Jednou za čas vám pošleme praktické tipy z Google Ads, Meta, SEO a webů, které používáme u klientů.\n\nOdhlásit se můžete kdykoli, stačí odpovědět na tento e-mail."],
            'sent' => 'Co jste nám poslali:', 'bye' => "S pozdravem\ntým UPVISION",
            'labels' => ['Meno' => 'Jméno', 'E-mail' => 'E-mail', 'Telefón' => 'Telefon', 'Web' => 'Web', 'Odvetvie' => 'Obor', 'Cieľ' => 'Cíl', 'Pozícia' => 'Pozice', 'Správa' => 'Zpráva'],
        ],
        'en' => [
            'cta' => ['See our case studies', '/en/references/'], 'tag' => 'Online marketing and IT agency',
            'hello' => 'Hello %s,', 'hello0' => 'Hello,',
            'contact' => ['Thank you, we have received your message', "Thank you for getting in touch. We have received your message and will get back to you within 24 hours on business days.\n\nIf it is urgent, call us on +421 918 995 516."],
            'audit' => ['Thank you for requesting a free audit', "Thank you for your interest in a free marketing audit. We will look at your website and get back to you within 24 hours on business days with the next steps and a time for a short call."],
            'career' => ['Thank you for your interest in working at UPVISION', "Thank you for your application%s. We will review it and get back to you within 7 business days at the latest."],
            'pos' => ' for the %s position',
            'newsletter' => ['Welcome to UPVISION tips', "Thank you for subscribing. From time to time we will send you practical tips on Google Ads, Meta, SEO and websites that we use with our clients.\n\nYou can unsubscribe at any time by replying to this e-mail."],
            'sent' => 'What you sent us:', 'bye' => "Kind regards\nThe UPVISION team",
            'labels' => ['Meno' => 'Name', 'E-mail' => 'E-mail', 'Telefón' => 'Phone', 'Web' => 'Website', 'Odvetvie' => 'Industry', 'Cieľ' => 'Goal', 'Pozícia' => 'Position', 'Správa' => 'Message'],
        ],
        'uk' => [
            'cta' => ['Перегляньте наші кейси', '/uk/keisy/'], 'tag' => 'Агенція онлайн-маркетингу та IT',
            'hello' => 'Добрий день, %s,', 'hello0' => 'Добрий день,',
            'contact' => ['Дякуємо, ми отримали ваше повідомлення', "дякуємо, що написали нам. Ми отримали ваше повідомлення і зв'яжемося з вами протягом 24 годин у робочі дні.\n\nЯкщо справа термінова, зателефонуйте нам: +421 918 995 516."],
            'audit' => ['Дякуємо за інтерес до безкоштовного аудиту', "дякуємо за інтерес до безкоштовного маркетингового аудиту. Ми переглянемо ваш сайт і протягом 24 годин у робочі дні зв'яжемося з вами щодо подальших кроків і часу короткої розмови."],
            'career' => ['Дякуємо за інтерес до роботи в UPVISION', "дякуємо за ваш відгук%s. Ми його розглянемо і зв'яжемося з вами не пізніше ніж за 7 робочих днів."],
            'pos' => ' на вакансію %s',
            'newsletter' => ['Вітаємо серед підписників порад UPVISION', "дякуємо за підписку. Час від часу ми надсилатимемо вам практичні поради щодо Google Ads, Meta, SEO та сайтів, які використовуємо в роботі з клієнтами.\n\nВідписатися можна будь-коли, просто відповівши на цей лист."],
            'sent' => 'Що ви нам надіслали:', 'bye' => "З повагою\nкоманда UPVISION",
            'labels' => ['Meno' => "Ім'я", 'E-mail' => 'E-mail', 'Telefón' => 'Телефон', 'Web' => 'Сайт', 'Odvetvie' => 'Галузь', 'Cieľ' => 'Мета', 'Pozícia' => 'Вакансія', 'Správa' => 'Повідомлення'],
        ],
        'de' => [
            'cta' => ['Unsere Referenzen ansehen', '/de/referenzen/'], 'tag' => 'Online-Marketing- und IT-Agentur',
            'hello' => 'Guten Tag %s,', 'hello0' => 'Guten Tag,',
            'contact' => ['Danke, wir haben Ihre Nachricht erhalten', "danke für Ihre Nachricht. Wir haben sie erhalten und melden uns innerhalb von 24 Stunden an Werktagen bei Ihnen.\n\nWenn es dringend ist, rufen Sie uns an: +421 918 995 516."],
            'audit' => ['Danke für Ihr Interesse am kostenlosen Audit', "danke für Ihr Interesse am kostenlosen Marketing-Audit. Wir sehen uns Ihre Website an und melden uns innerhalb von 24 Stunden an Werktagen mit den nächsten Schritten und einem Termin für ein kurzes Gespräch."],
            'career' => ['Danke für Ihr Interesse an einer Stelle bei UPVISION', "danke für Ihre Bewerbung%s. Wir sehen sie uns an und melden uns spätestens innerhalb von 7 Werktagen."],
            'pos' => ' als %s',
            'newsletter' => ['Willkommen bei den UPVISION-Tipps', "danke für Ihre Anmeldung. Von Zeit zu Zeit schicken wir Ihnen praktische Tipps zu Google Ads, Meta, SEO und Websites, die wir bei unseren Kunden einsetzen.\n\nSie können sich jederzeit abmelden, indem Sie auf diese E-Mail antworten."],
            'sent' => 'Ihre Angaben:', 'bye' => "Freundliche Grüße\nIhr UPVISION-Team",
            'labels' => ['Meno' => 'Name', 'E-mail' => 'E-Mail', 'Telefón' => 'Telefon', 'Web' => 'Website', 'Odvetvie' => 'Branche', 'Cieľ' => 'Ziel', 'Pozícia' => 'Stelle', 'Správa' => 'Nachricht'],
        ],
    ];
}

/** "About us / references / how we can help" block under the thank-you text (Jan 14 Dec 2026). */
function upv_thanks_more(string $lang): array {
    $M = [
        'sk' => ['Kým sa vám ozveme, môžete sa o nás dozvedieť viac:', ['Viac o nás', '/o-nas/'], ['Naše referencie', '/referencie/'], 'S čím vám vieme pomôcť',
            [['IT a programovanie webov a e-shopov', '/sluzby/weby-a-eshopy/'], ['Reklama na Facebooku a Instagrame (Meta Ads)', '/sluzby/meta-ads/'], ['Reklama vo vyhľadávaní (Google Ads)', '/sluzby/google-ads/'], ['Marketingová stratégia a obsah', '/riesenia/kompletny-marketing-na-kluc/'], ['Zavedenie AI do firmy', '/sluzby/ai-riesenia/']]],
        'cs' => ['Než se vám ozveme, můžete se o nás dozvědět víc:', ['Více o nás', '/cs/o-nas/'], ['Naše reference', '/cs/reference/'], 'S čím vám umíme pomoct',
            [['IT a programování webů a e-shopů', '/cs/sluzby/weby-a-eshopy/'], ['Reklama na Facebooku a Instagramu (Meta Ads)', '/cs/sluzby/meta-ads/'], ['Reklama ve vyhledávání (Google Ads)', '/cs/sluzby/google-ads/'], ['Marketingová strategie a obsah', '/cs/reseni/kompletni-marketing-na-klic/'], ['Zavedení AI do firmy', '/cs/sluzby/ai-reseni/']]],
        'en' => ['While you wait for our reply, find out more about us:', ['About us', '/en/about-us/'], ['Our case studies', '/en/references/'], 'How we can help you',
            [['IT and development of websites and e-shops', '/en/services/websites-and-eshops/'], ['Facebook and Instagram advertising (Meta Ads)', '/en/services/meta-ads/'], ['Search advertising (Google Ads)', '/en/services/google-ads/'], ['Marketing strategy and content', '/en/solutions/full-service-marketing/'], ['AI implementation in your company', '/en/services/ai-solutions/']]],
        'uk' => ['Поки ми готуємо відповідь, дізнайтеся про нас більше:', ['Про нас', '/uk/pro-nas/'], ['Наші кейси', '/uk/keisy/'], 'З чим ми можемо допомогти',
            [['IT та розробка сайтів і інтернет-магазинів', '/uk/posluhy/saity-ta-internet-mahazyny/'], ['Реклама у Facebook та Instagram (Meta Ads)', '/uk/posluhy/meta-ads/'], ['Пошукова реклама (Google Ads)', '/uk/posluhy/google-ads/'], ['Маркетингова стратегія та контент', '/uk/rishennia/marketynh-pid-kliuch/'], ['Впровадження AI у компанії', '/uk/posluhy/ai-rishennia/']]],
        'de' => ['Bis wir uns melden, können Sie uns hier näher kennenlernen:', ['Über uns', '/de/ueber-uns/'], ['Unsere Referenzen', '/de/referenzen/'], 'Wobei wir Sie unterstützen',
            [['IT und Programmierung von Websites und Onlineshops', '/de/leistungen/websites-und-onlineshops/'], ['Werbung auf Facebook und Instagram (Meta Ads)', '/de/leistungen/meta-ads/'], ['Suchmaschinenwerbung (Google Ads)', '/de/leistungen/google-ads/'], ['Marketingstrategie und Content', '/de/loesungen/marketing-komplettloesung/'], ['KI-Einführung im Unternehmen', '/de/leistungen/ki-loesungen/']]],
    ];
    return $M[$lang] ?? $M['sk'];
}

/** Sends the thank-you e-mail; $rows are the stored form fields (Slovak keys). */
function upv_send_thanks(string $type, string $lang, string $email, string $name, array $rows): bool {
    $all = upv_thanks_texts();
    $lang = strtolower(substr($lang, 0, 2));
    $T = $all[$lang] ?? $all['sk'];
    $kind = in_array($type, ['audit', 'career', 'newsletter'], true) ? $type : 'contact';
    [$subject, $text] = $T[$kind];
    if ($kind === 'career') $text = sprintf($text, !empty($rows['Pozícia']) ? sprintf($T['pos'], $rows['Pozícia']) : '');

    $msg = $text;
    $greet = $name !== '' ? sprintf($T['hello'], $name) : $T['hello0'];
    $sum = [];
    if ($kind !== 'newsletter') foreach ($T['labels'] as $k => $label) if (!empty($rows[$k]) && $k !== 'E-mail') $sum[$label] = $rows[$k];
    $home = rtrim(home_url('/'), '/');
    $site = $home . ($lang !== 'sk' && isset($all[$lang]) ? '/' . $lang . '/' : '/');
    $ctaUrl = $home . $T['cta'][1];

    $text = $greet . "\n\n" . $text . "\n";
    if ($sum) { $text .= "\n" . $T['sent'] . "\n"; foreach ($sum as $k => $v) $text .= $k . ': ' . $v . "\n"; }
    $X = upv_thanks_more(isset($all[$lang]) ? $lang : 'sk');
    $text .= "\n" . $X[0] . "\n" . $X[1][0] . ': ' . $home . $X[1][1] . "\n" . $X[2][0] . ': ' . $home . $X[2][1] . "\n";
    if ($kind !== 'career') { $text .= "\n" . $X[3] . ":\n"; foreach ($X[4] as [$l, $u]) $text .= '- ' . $l . ': ' . $home . $u . "\n"; }
    $text .= "\n" . $T['bye'] . "\n" . preg_replace('#^https?://#', '', $site) . "\n";

    $html = upv_thanks_html($lang, $subject, $greet, $msg, $sum, $T, $ctaUrl, $site, $X, $home, $kind !== 'career');
    $alt = function ($m) use ($text) { $m->AltBody = $text; };
    add_action('phpmailer_init', $alt);
    $ok = wp_mail($email, $subject, $html, ['Content-Type: text/html; charset=UTF-8', 'Reply-To: UPVISION <' . upv_form_mailbox() . '>']);
    remove_action('phpmailer_init', $alt);
    return $ok;
}

/** Table-based HTML in the site's look (dark band, red #EC1B35, sharp corners), safe for Gmail and Outlook. */
function upv_thanks_html(string $lang, string $subject, string $greet, string $msg, array $sum, array $T, string $ctaUrl, string $site, array $X = [], string $home = '', bool $svc = true): string {
    $e = fn($v) => esc_html($v);
    $p = fn($t) => '<p style="margin:0 0 16px;font-size:16px;line-height:1.6;color:#161616;">' . nl2br(esc_html($t)) . '</p>';
    $paras = implode('', array_map($p, preg_split("/\n\n+/", trim($msg))));
    $rows = '';
    foreach ($sum as $k => $v) $rows .= '<tr><td style="padding:8px 12px 8px 0;font-size:14px;color:#5B5B5B;vertical-align:top;white-space:nowrap;">' . $e($k) . '</td><td style="padding:8px 0;font-size:14px;color:#161616;line-height:1.5;">' . nl2br($e($v)) . '</td></tr>';
    $box = $rows ? '<tr><td style="padding:8px 40px 8px;"><p style="margin:0 0 8px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#EC1B35;">' . $e($T['sent']) . '</p><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F5F5F5;border-left:3px solid #EC1B35;"><tr><td style="padding:12px 16px;"><table role="presentation" cellpadding="0" cellspacing="0">' . $rows . '</table></td></tr></table></td></tr>' : '';
    $icon = esc_url(content_url('uploads/upv-favicon/favicon-180.png'));
    $font = "'Poppins',Arial,Helvetica,sans-serif";
    $host = preg_replace('#^https?://#', '', rtrim($site, '/'));
    return '<!DOCTYPE html><html lang="' . esc_attr($lang) . '"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' . $e($subject) . '</title></head>'
        . '<body style="margin:0;padding:0;background:#F5F5F5;font-family:' . $font . ';">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F5F5F5;"><tr><td align="center" style="padding:24px 12px;">'
        . '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#FFFFFF;font-family:' . $font . ';">'
        // header
        . '<tr><td style="background:#171717;padding:24px 40px;"><table role="presentation" cellpadding="0" cellspacing="0"><tr>'
        . '<td style="padding-right:12px;"><img src="' . $icon . '" width="36" height="36" alt="" style="display:block;border:0;"></td>'
        . '<td style="font-size:22px;font-weight:800;letter-spacing:.04em;color:#FAFAFA;">UPVISION</td></tr></table>'
        . '<p style="margin:8px 0 0;font-size:13px;color:#A4A4A4;">' . $e($T['tag']) . '</p></td></tr>'
        . '<tr><td style="height:4px;background:#EC1B35;line-height:4px;font-size:0;">&nbsp;</td></tr>'
        // body
        . '<tr><td style="padding:40px 40px 8px;"><h1 style="margin:0 0 24px;font-size:26px;line-height:1.25;font-weight:700;color:#161616;">' . $e($subject) . '</h1>'
        . $p($greet) . $paras . '</td></tr>'
        . $box
        . '<tr><td style="padding:24px 40px 8px;">' . $p($X[0])
        . '<table role="presentation" cellpadding="0" cellspacing="0"><tr>'
        . '<td style="background:#EC1B35;"><a href="' . esc_url($home . $X[1][1]) . '" style="display:inline-block;padding:14px 24px;font-size:15px;font-weight:600;color:#FFFFFF;text-decoration:none;font-family:' . $font . ';">' . $e($X[1][0]) . ' &rarr;</a></td>'
        . '<td style="width:12px;">&nbsp;</td>'
        . '<td style="border:2px solid #161616;"><a href="' . esc_url($home . $X[2][1]) . '" style="display:inline-block;padding:12px 22px;font-size:15px;font-weight:600;color:#161616;text-decoration:none;font-family:' . $font . ';">' . $e($X[2][0]) . ' &rarr;</a></td>'
        . '</tr></table></td></tr>'
        . ($svc ? '<tr><td style="padding:32px 40px 8px;"><p style="margin:0 0 12px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#EC1B35;">' . $e($X[3]) . '</p>'
            . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">'
            . implode('', array_map(fn($s) => '<tr><td style="border-top:1px solid #DEDEDE;padding:12px 0;"><a href="' . esc_url($home . $s[1]) . '" style="font-size:15px;font-weight:600;color:#161616;text-decoration:none;font-family:' . $font . ';">' . $e($s[0]) . '</a></td><td align="right" style="border-top:1px solid #DEDEDE;padding:12px 0;"><a href="' . esc_url($home . $s[1]) . '" style="font-size:16px;font-weight:700;color:#EC1B35;text-decoration:none;">&rarr;</a></td></tr>', $X[4]))
            . '<tr><td colspan="2" style="border-top:1px solid #DEDEDE;font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>' : '')
        . '<tr><td style="padding:24px 40px 40px;">' . $p($T['bye']) . '</td></tr>'
        // footer
        . '<tr><td style="background:#171717;padding:24px 40px;font-size:13px;line-height:1.6;color:#A4A4A4;">'
        . '<p style="margin:0 0 4px;color:#FAFAFA;font-weight:600;">upvision.s.r.o.</p>'
        . '<p style="margin:0;">Hurbanova 40/2941, 905 01 Senica</p>'
        . '<p style="margin:0;"><a href="tel:+421918995516" style="color:#A4A4A4;text-decoration:none;">+421 918 995 516</a> &middot; <a href="' . esc_url($site) . '" style="color:#FAFAFA;text-decoration:none;">' . $e($host) . '</a></p>'
        . '</td></tr></table></td></tr></table></body></html>';
}

/** Optional copies of every enquiry (Nastavenia > UPVISION), comma separated. */
function upv_form_cc(): array {
    $v = trim((string) get_option('upv_form_cc', ''));
    return array_values(array_filter(array_map('sanitize_email', explode(',', $v))));
}

function upv_form_mailbox(): string {
    return sanitize_email((string) get_option('upv_form_to', '')) ?: UPV_FORM_TO;
}

/* Site sender: hello@upvision.sk as "UPVISION" unless an SMTP plugin forces its own. */
add_filter('wp_mail_from', fn($from) => (str_starts_with((string) $from, 'wordpress@') || $from === '') ? UPV_FORM_SENDER : $from, 5);
add_filter('wp_mail_from_name', fn($n) => ($n === 'WordPress' || $n === '') ? 'UPVISION' : $n, 5);
