<?php
/**
 * Thank-you e-mail to the visitor after a form submission, in the language of the page.
 * Texts follow /mnt/project-files/lovable/dakovne-emaily.md (Jan's approved draft), localized per market.
 */
if (!defined('ABSPATH')) exit;

/** Default address for enquiries and the site's sender (Jan 14 Dec 2026). */
const UPV_FORM_MAILBOX = 'hello@upvision.sk';

function upv_thanks_texts(): array {
    $sk = [
        'hello' => 'Dobrý deň, %s,', 'hello0' => 'Dobrý deň,',
        'contact' => ['Ďakujeme, vašu správu sme dostali', "ďakujeme, že ste nám napísali. Vašu správu sme dostali a ozveme sa vám do 24 hodín v pracovné dni.\n\nAk je to súrne, zavolajte nám na +421 918 995 516."],
        'audit' => ['Ďakujeme za záujem o bezplatný audit', "ďakujeme za záujem o bezplatný marketingový audit. Pozrieme sa na váš web a do 24 hodín v pracovné dni sa vám ozveme s ďalším postupom a termínom krátkeho hovoru.\n\nAby bol audit čo najpresnejší, môžete nám v odpovedi na tento e-mail poslať, aké kanály dnes používate (Google Ads, Meta, SEO) a aký je váš hlavný cieľ."],
        'career' => ['Ďakujeme za váš záujem o prácu v UPVISION', "ďakujeme za vašu reakciu%s. Prejdeme ju a ozveme sa vám najneskôr do 7 pracovných dní."],
        'pos' => ' na pozíciu %s',
        'newsletter' => ['Vitajte medzi odberateľmi tipov UPVISION', "ďakujeme za prihlásenie. Raz za čas vám pošleme praktické tipy z Google Ads, Meta, SEO a webov, ktoré používame u klientov.\n\nOdhlásiť sa môžete kedykoľvek, stačí odpovedať na tento e-mail."],
        'sent' => 'Čo ste nám poslali:', 'bye' => "S pozdravom\ntím UPVISION",
        'labels' => ['Meno' => 'Meno', 'E-mail' => 'E-mail', 'Telefón' => 'Telefón', 'Web' => 'Web', 'Odvetvie' => 'Odvetvie', 'Cieľ' => 'Cieľ', 'Pozícia' => 'Pozícia', 'Správa' => 'Správa'],
    ];
    return [
        'sk' => $sk,
        'cs' => [
            'hello' => 'Dobrý den, %s,', 'hello0' => 'Dobrý den,',
            'contact' => ['Děkujeme, vaši zprávu jsme obdrželi', "děkujeme, že jste nám napsali. Vaši zprávu jsme obdrželi a ozveme se vám do 24 hodin v pracovní dny.\n\nPokud to spěchá, zavolejte nám na +421 918 995 516."],
            'audit' => ['Děkujeme za zájem o audit zdarma', "děkujeme za zájem o marketingový audit zdarma. Podíváme se na váš web a do 24 hodin v pracovní dny se vám ozveme s dalším postupem a termínem krátkého hovoru.\n\nAby byl audit co nejpřesnější, můžete nám v odpovědi na tento e-mail poslat, jaké kanály dnes používáte (Google Ads, Meta, SEO) a jaký je váš hlavní cíl."],
            'career' => ['Děkujeme za váš zájem o práci v UPVISION', "děkujeme za vaši reakci%s. Projdeme ji a ozveme se vám nejpozději do 7 pracovních dnů."],
            'pos' => ' na pozici %s',
            'newsletter' => ['Vítejte mezi odběrateli tipů UPVISION', "děkujeme za přihlášení. Jednou za čas vám pošleme praktické tipy z Google Ads, Meta, SEO a webů, které používáme u klientů.\n\nOdhlásit se můžete kdykoli, stačí odpovědět na tento e-mail."],
            'sent' => 'Co jste nám poslali:', 'bye' => "S pozdravem\ntým UPVISION",
            'labels' => ['Meno' => 'Jméno', 'E-mail' => 'E-mail', 'Telefón' => 'Telefon', 'Web' => 'Web', 'Odvetvie' => 'Obor', 'Cieľ' => 'Cíl', 'Pozícia' => 'Pozice', 'Správa' => 'Zpráva'],
        ],
        'en' => [
            'hello' => 'Hello %s,', 'hello0' => 'Hello,',
            'contact' => ['Thank you, we have received your message', "Thank you for getting in touch. We have received your message and will get back to you within 24 hours on business days.\n\nIf it is urgent, call us on +421 918 995 516."],
            'audit' => ['Thank you for requesting a free audit', "Thank you for your interest in a free marketing audit. We will look at your website and get back to you within 24 hours on business days with the next steps and a time for a short call.\n\nTo make the audit as accurate as possible, you can reply to this e-mail with the channels you use today (Google Ads, Meta, SEO) and your main goal."],
            'career' => ['Thank you for your interest in working at UPVISION', "Thank you for your application%s. We will review it and get back to you within 7 business days at the latest."],
            'pos' => ' for the %s position',
            'newsletter' => ['Welcome to UPVISION tips', "Thank you for subscribing. From time to time we will send you practical tips on Google Ads, Meta, SEO and websites that we use with our clients.\n\nYou can unsubscribe at any time by replying to this e-mail."],
            'sent' => 'What you sent us:', 'bye' => "Kind regards\nThe UPVISION team",
            'labels' => ['Meno' => 'Name', 'E-mail' => 'E-mail', 'Telefón' => 'Phone', 'Web' => 'Website', 'Odvetvie' => 'Industry', 'Cieľ' => 'Goal', 'Pozícia' => 'Position', 'Správa' => 'Message'],
        ],
        'uk' => [
            'hello' => 'Добрий день, %s,', 'hello0' => 'Добрий день,',
            'contact' => ['Дякуємо, ми отримали ваше повідомлення', "дякуємо, що написали нам. Ми отримали ваше повідомлення і зв'яжемося з вами протягом 24 годин у робочі дні.\n\nЯкщо справа термінова, зателефонуйте нам: +421 918 995 516."],
            'audit' => ['Дякуємо за інтерес до безкоштовного аудиту', "дякуємо за інтерес до безкоштовного маркетингового аудиту. Ми переглянемо ваш сайт і протягом 24 годин у робочі дні зв'яжемося з вами щодо подальших кроків і часу короткої розмови.\n\nЩоб аудит був якомога точнішим, у відповідь на цей лист можете написати, які канали ви зараз використовуєте (Google Ads, Meta, SEO) і яка ваша головна мета."],
            'career' => ['Дякуємо за інтерес до роботи в UPVISION', "дякуємо за ваш відгук%s. Ми його розглянемо і зв'яжемося з вами не пізніше ніж за 7 робочих днів."],
            'pos' => ' на вакансію %s',
            'newsletter' => ['Вітаємо серед підписників порад UPVISION', "дякуємо за підписку. Час від часу ми надсилатимемо вам практичні поради щодо Google Ads, Meta, SEO та сайтів, які використовуємо в роботі з клієнтами.\n\nВідписатися можна будь-коли, просто відповівши на цей лист."],
            'sent' => 'Що ви нам надіслали:', 'bye' => "З повагою\nкоманда UPVISION",
            'labels' => ['Meno' => "Ім'я", 'E-mail' => 'E-mail', 'Telefón' => 'Телефон', 'Web' => 'Сайт', 'Odvetvie' => 'Галузь', 'Cieľ' => 'Мета', 'Pozícia' => 'Вакансія', 'Správa' => 'Повідомлення'],
        ],
        'de' => [
            'hello' => 'Guten Tag %s,', 'hello0' => 'Guten Tag,',
            'contact' => ['Danke, wir haben Ihre Nachricht erhalten', "danke für Ihre Nachricht. Wir haben sie erhalten und melden uns innerhalb von 24 Stunden an Werktagen bei Ihnen.\n\nWenn es dringend ist, rufen Sie uns an: +421 918 995 516."],
            'audit' => ['Danke für Ihr Interesse am kostenlosen Audit', "danke für Ihr Interesse am kostenlosen Marketing-Audit. Wir sehen uns Ihre Website an und melden uns innerhalb von 24 Stunden an Werktagen mit den nächsten Schritten und einem Termin für ein kurzes Gespräch.\n\nDamit das Audit möglichst genau wird, können Sie uns in Ihrer Antwort auf diese E-Mail schreiben, welche Kanäle Sie derzeit nutzen (Google Ads, Meta, SEO) und was Ihr wichtigstes Ziel ist."],
            'career' => ['Danke für Ihr Interesse an einer Stelle bei UPVISION', "danke für Ihre Bewerbung%s. Wir sehen sie uns an und melden uns spätestens innerhalb von 7 Werktagen."],
            'pos' => ' als %s',
            'newsletter' => ['Willkommen bei den UPVISION-Tipps', "danke für Ihre Anmeldung. Von Zeit zu Zeit schicken wir Ihnen praktische Tipps zu Google Ads, Meta, SEO und Websites, die wir bei unseren Kunden einsetzen.\n\nSie können sich jederzeit abmelden, indem Sie auf diese E-Mail antworten."],
            'sent' => 'Ihre Angaben:', 'bye' => "Freundliche Grüße\nIhr UPVISION-Team",
            'labels' => ['Meno' => 'Name', 'E-mail' => 'E-Mail', 'Telefón' => 'Telefon', 'Web' => 'Website', 'Odvetvie' => 'Branche', 'Cieľ' => 'Ziel', 'Pozícia' => 'Stelle', 'Správa' => 'Nachricht'],
        ],
    ];
}

/** Sends the thank-you e-mail; $rows are the stored form fields (Slovak keys). */
function upv_send_thanks(string $type, string $lang, string $email, string $name, array $rows): bool {
    $all = upv_thanks_texts();
    $lang = strtolower(substr($lang, 0, 2));
    $T = $all[$lang] ?? $all['sk'];
    $kind = in_array($type, ['audit', 'career', 'newsletter'], true) ? $type : 'contact';
    [$subject, $text] = $T[$kind];
    if ($kind === 'career') $text = sprintf($text, !empty($rows['Pozícia']) ? sprintf($T['pos'], $rows['Pozícia']) : '');

    $body = ($name !== '' ? sprintf($T['hello'], $name) : $T['hello0']) . "\n\n" . $text . "\n";
    if ($kind !== 'newsletter') {
        $sum = '';
        foreach ($T['labels'] as $k => $label) if (!empty($rows[$k]) && $k !== 'E-mail') $sum .= $label . ': ' . $rows[$k] . "\n";
        if ($sum !== '') $body .= "\n" . $T['sent'] . "\n" . $sum;
    }
    $site = rtrim(home_url('/'), '/') . ($lang !== 'sk' && isset($all[$lang]) ? '/' . $lang . '/' : '/');
    $body .= "\n" . $T['bye'] . "\n" . preg_replace('#^https?://#', '', $site) . "\n";

    $box = upv_form_mailbox();
    return wp_mail($email, $subject, $body, ['Reply-To: UPVISION <' . $box . '>']);
}

/** Copy of every enquiry (Jan 14 Dec 2026: jan.majek@upvision.sk). */
function upv_form_cc(): array {
    $v = trim((string) get_option('upv_form_cc', ''));
    if ($v === '-') return [];
    if ($v === '') $v = 'jan.majek@upvision.sk';
    return array_values(array_filter(array_map('sanitize_email', explode(',', $v))));
}

function upv_form_mailbox(): string {
    return sanitize_email((string) get_option('upv_form_to', '')) ?: UPV_FORM_MAILBOX;
}

/* Site sender: hello@upvision.sk as "UPVISION" unless an SMTP plugin forces its own. */
add_filter('wp_mail_from', fn($from) => (str_starts_with((string) $from, 'wordpress@') || $from === '') ? UPV_FORM_MAILBOX : $from, 5);
add_filter('wp_mail_from_name', fn($n) => ($n === 'WordPress' || $n === '') ? 'UPVISION' : $n, 5);
