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
        'audit' => ['Ďakujeme za záujem o spoluprácu a bezplatný audit', "ďakujeme za záujem o spoluprácu a bezplatný marketingový audit. Ozveme sa vám do 24 hodín v pracovné dni s ďalším postupom a termínom krátkeho hovoru."],
        'career' => ['Ďakujeme za váš záujem o prácu v UPVISION', "ďakujeme za vašu reakciu%s. Prejdeme ju a ozveme sa vám najneskôr do 7 pracovných dní."],
        'pos' => ' na pozíciu %s',
        'newsletter' => ['Vitajte medzi odberateľmi tipov UPVISION', "ďakujeme za prihlásenie. Raz za čas vám pošleme praktické tipy z Google Ads, Meta, SEO a webov, ktoré používame u klientov.\n\nOdhlásiť sa môžete kedykoľvek, stačí odpovedať na tento e-mail."],
        'calc' => ['Váš výsledok z kalkulačky ROAS a PNO', "posielame výsledok, ktorý ste si vypočítali v našej kalkulačke.\n\nDo 24 hodín v pracovný deň sa vám ozveme s ponukou bezplatného auditu. Prejdeme pri ňom vaše kampane a meranie a ukážeme, kde reklama zarába a kde nie."], 'calc_eb' => 'Váš výsledok', 'calc_btn' => 'Otvoriť kalkulačku',
            'quiz' => ['Váš výsledok z testu zdravia marketingu', "posielame výsledok testu a odporúčania k oblastiam, ktoré vyšli najslabšie.\n\nDo 24 hodín v pracovný deň sa vám ozveme s ponukou bezplatného auditu. Pozrieme sa pri ňom priamo na váš web, reklamu a meranie."], 'quiz_btn' => 'Otvoriť test', 'quiz_tips' => 'Čo urobiť ako prvé',
        'training' => ['Ďakujeme za prihlášku na školenie', "vašu prihlášku na školenie sme dostali. Do 24 hodín vám ju potvrdíme e-mailom spolu s ďalšími informáciami.\n\nAk máte otázku, zavolajte mi na +421 918 995 516."],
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
            'audit' => ['Děkujeme za zájem o spolupráci a audit zdarma', "děkujeme za zájem o spolupráci a marketingový audit zdarma. Ozveme se vám do 24 hodin v pracovní dny s dalším postupem a termínem krátkého hovoru."],
            'career' => ['Děkujeme za váš zájem o práci v UPVISION', "děkujeme za vaši reakci%s. Projdeme ji a ozveme se vám nejpozději do 7 pracovních dnů."],
            'pos' => ' na pozici %s',
            'newsletter' => ['Vítejte mezi odběrateli tipů UPVISION', "děkujeme za přihlášení. Jednou za čas vám pošleme praktické tipy z Google Ads, Meta, SEO a webů, které používáme u klientů.\n\nOdhlásit se můžete kdykoli, stačí odpovědět na tento e-mail."],
            'calc' => ['Váš výsledek z kalkulačky ROAS a PNO', "posíláme výsledek, který jste si spočítali v naší kalkulačce.\n\nDo 24 hodin v pracovní den se vám ozveme s nabídkou auditu zdarma. Projdeme při něm vaše kampaně a měření a ukážeme, kde reklama vydělává a kde ne."], 'calc_eb' => 'Váš výsledek', 'calc_btn' => 'Otevřít kalkulačku',
            'quiz' => ['Váš výsledek z testu zdraví marketingu', "posíláme výsledek testu a doporučení k oblastem, které vyšly nejslaběji.\n\nDo 24 hodin v pracovní den se vám ozveme s nabídkou auditu zdarma. Podíváme se při něm přímo na váš web, reklamu a měření."], 'quiz_btn' => 'Otevřít test', 'quiz_tips' => 'Co udělat jako první',
            'training' => ['Děkujeme za přihlášku na školení', "vaši přihlášku na školení jsme obdrželi. Do 24 hodin vám ji potvrdíme e-mailem spolu s dalšími informacemi.\n\nPokud máte dotaz, zavolejte mi na +421 918 995 516."],
            'sent' => 'Co jste nám poslali:', 'bye' => "S pozdravem\ntým UPVISION",
            'labels' => ['Meno' => 'Jméno', 'E-mail' => 'E-mail', 'Telefón' => 'Telefon', 'Web' => 'Web', 'Odvetvie' => 'Obor', 'Cieľ' => 'Cíl', 'Pozícia' => 'Pozice', 'Správa' => 'Zpráva'],
        ],
        'en' => [
            'cta' => ['See our case studies', '/en/references/'], 'tag' => 'Online marketing and IT agency',
            'hello' => 'Hello %s,', 'hello0' => 'Hello,',
            'contact' => ['Thank you, we have received your message', "Thank you for getting in touch. We have received your message and will get back to you within 24 hours on business days.\n\nIf it is urgent, call us on +421 918 995 516."],
            'audit' => ['Thank you for your interest in working with us and a free audit', "Thank you for your interest in working with us and in a free marketing audit. We will get back to you within 24 hours on business days with the next steps and a time for a short call."],
            'career' => ['Thank you for your interest in working at UPVISION', "Thank you for your application%s. We will review it and get back to you within 7 business days at the latest."],
            'pos' => ' for the %s position',
            'newsletter' => ['Welcome to UPVISION tips', "Thank you for subscribing. From time to time we will send you practical tips on Google Ads, Meta, SEO and websites that we use with our clients.\n\nYou can unsubscribe at any time by replying to this e-mail."],
            'calc' => ['Your result from the ROAS and ACoS calculator', "Here is the result you worked out in our calculator.\n\nWe will get back to you within 24 hours on business days with an offer of a free audit. We will go through your campaigns and tracking and show you where your advertising makes money and where it does not."], 'calc_eb' => 'Your result', 'calc_btn' => 'Open the calculator',
            'quiz' => ['Your marketing health check result', "Here is your result and our recommendations for the areas that scored lowest.\n\nWe will get back to you within 24 hours on business days with an offer of a free audit. We will look directly at your website, advertising and tracking."], 'quiz_btn' => 'Open the health check', 'quiz_tips' => 'What to do first',
            'training' => ['Thank you for signing up for the training', "we have received your training registration. We will confirm it by e-mail within 24 hours, together with further details.\n\nIf you have a question, call me on +421 918 995 516."],
            'sent' => 'What you sent us:', 'bye' => "Kind regards\nThe UPVISION team",
            'labels' => ['Meno' => 'Name', 'E-mail' => 'E-mail', 'Telefón' => 'Phone', 'Web' => 'Website', 'Odvetvie' => 'Industry', 'Cieľ' => 'Goal', 'Pozícia' => 'Position', 'Správa' => 'Message'],
        ],
        'uk' => [
            'cta' => ['Перегляньте наші кейси', '/uk/keisy/'], 'tag' => 'Агенція онлайн-маркетингу та IT',
            'hello' => 'Добрий день, %s,', 'hello0' => 'Добрий день,',
            'contact' => ['Дякуємо, ми отримали ваше повідомлення', "дякуємо, що написали нам. Ми отримали ваше повідомлення і зв'яжемося з вами протягом 24 годин у робочі дні.\n\nЯкщо справа термінова, зателефонуйте нам: +421 918 995 516."],
            'audit' => ['Дякуємо за інтерес до співпраці та безкоштовного аудиту', "дякуємо за інтерес до співпраці та безкоштовного маркетингового аудиту. Ми зв'яжемося з вами протягом 24 годин у робочі дні щодо подальших кроків і часу короткої розмови."],
            'career' => ['Дякуємо за інтерес до роботи в UPVISION', "дякуємо за ваш відгук%s. Ми його розглянемо і зв'яжемося з вами не пізніше ніж за 7 робочих днів."],
            'pos' => ' на вакансію %s',
            'newsletter' => ['Вітаємо серед підписників порад UPVISION', "дякуємо за підписку. Час від часу ми надсилатимемо вам практичні поради щодо Google Ads, Meta, SEO та сайтів, які використовуємо в роботі з клієнтами.\n\nВідписатися можна будь-коли, просто відповівши на цей лист."],
            'calc' => ['Ваш результат із калькулятора ROAS', "надсилаємо результат, який ви розрахували в нашому калькуляторі.\n\nПротягом 24 годин у робочий день ми зв'яжемося з вами з пропозицією безкоштовного аудиту. Ми переглянемо ваші кампанії та вимірювання і покажемо, де реклама заробляє, а де ні."], 'calc_eb' => 'Ваш результат', 'calc_btn' => 'Відкрити калькулятор',
            'quiz' => ['Ваш результат тесту здоров\'я маркетингу', "надсилаємо результат тесту та рекомендації щодо напрямів, які виявилися найслабшими.\n\nПротягом 24 годин у робочий день ми зв'яжемося з вами з пропозицією безкоштовного аудиту. Ми подивимося безпосередньо на ваш сайт, рекламу та вимірювання."], 'quiz_btn' => 'Відкрити тест', 'quiz_tips' => 'Що зробити насамперед',
            'training' => ['Дякуємо за заявку на навчання', "ми отримали вашу заявку на навчання. Протягом 24 годин підтвердимо її електронною поштою разом з іншою інформацією.\n\nЯкщо маєте питання, телефонуйте мені: +421 918 995 516."],
            'sent' => 'Що ви нам надіслали:', 'bye' => "З повагою\nкоманда UPVISION",
            'labels' => ['Meno' => "Ім'я", 'E-mail' => 'E-mail', 'Telefón' => 'Телефон', 'Web' => 'Сайт', 'Odvetvie' => 'Галузь', 'Cieľ' => 'Мета', 'Pozícia' => 'Вакансія', 'Správa' => 'Повідомлення'],
        ],
        'de' => [
            'cta' => ['Unsere Referenzen ansehen', '/de/referenzen/'], 'tag' => 'Online-Marketing- und IT-Agentur',
            'hello' => 'Guten Tag %s,', 'hello0' => 'Guten Tag,',
            'contact' => ['Danke, wir haben Ihre Nachricht erhalten', "danke für Ihre Nachricht. Wir haben sie erhalten und melden uns innerhalb von 24 Stunden an Werktagen bei Ihnen.\n\nWenn es dringend ist, rufen Sie uns an: +421 918 995 516."],
            'audit' => ['Danke für Ihr Interesse an einer Zusammenarbeit und am kostenlosen Audit', "danke für Ihr Interesse an einer Zusammenarbeit und am kostenlosen Marketing-Audit. Wir melden uns innerhalb von 24 Stunden an Werktagen mit den nächsten Schritten und einem Termin für ein kurzes Gespräch."],
            'career' => ['Danke für Ihr Interesse an einer Stelle bei UPVISION', "danke für Ihre Bewerbung%s. Wir sehen sie uns an und melden uns spätestens innerhalb von 7 Werktagen."],
            'pos' => ' als %s',
            'newsletter' => ['Willkommen bei den UPVISION-Tipps', "danke für Ihre Anmeldung. Von Zeit zu Zeit schicken wir Ihnen praktische Tipps zu Google Ads, Meta, SEO und Websites, die wir bei unseren Kunden einsetzen.\n\nSie können sich jederzeit abmelden, indem Sie auf diese E-Mail antworten."],
            'calc' => ['Ihr Ergebnis aus dem ROAS-Rechner', "hier ist das Ergebnis, das Sie in unserem Rechner ermittelt haben.\n\nInnerhalb von 24 Stunden an Werktagen melden wir uns mit dem Angebot eines kostenlosen Audits. Dabei sehen wir uns Ihre Kampagnen und Ihr Tracking an und zeigen, wo Werbung Geld verdient und wo nicht."], 'calc_eb' => 'Ihr Ergebnis', 'calc_btn' => 'Rechner öffnen',
            'quiz' => ['Ihr Ergebnis aus dem Marketing-Check', "hier ist Ihr Ergebnis mit Empfehlungen zu den Bereichen, die am schwächsten abgeschnitten haben.\n\nInnerhalb von 24 Stunden an Werktagen melden wir uns mit dem Angebot eines kostenlosen Audits. Dabei sehen wir uns Ihre Website, Ihre Werbung und Ihr Tracking direkt an."], 'quiz_btn' => 'Check öffnen', 'quiz_tips' => 'Was Sie zuerst tun sollten',
            'training' => ['Danke für Ihre Anmeldung zur Schulung', "wir haben Ihre Anmeldung zur Schulung erhalten. Innerhalb von 24 Stunden bestätigen wir sie per E-Mail, zusammen mit weiteren Informationen.\n\nBei Fragen rufen Sie mich an: +421 918 995 516."],
            'sent' => 'Ihre Angaben:', 'bye' => "Freundliche Grüße\nIhr UPVISION-Team",
            'labels' => ['Meno' => 'Name', 'E-mail' => 'E-Mail', 'Telefón' => 'Telefon', 'Web' => 'Website', 'Odvetvie' => 'Branche', 'Cieľ' => 'Ziel', 'Pozícia' => 'Stelle', 'Správa' => 'Nachricht'],
        ],
    ];
}

/** "About us / references / how we can help" block under the thank-you text (Jan 14 Dec 2026). */
function upv_thanks_more(string $lang): array {
    $M = [
        'sk' => ['Vitajte v UPVISION. Reklama, web, dáta aj AI u nás idú ruka v ruke, takže nemusíte koordinovať päť dodávateľov. Robíme to od roku 2015 pre firmy v Európe.', 'Zakladateľ a majiteľ, stratégia a obchod', 'Váš kontakt v UPVISION', 'Kým sa vám ozveme, môžete sa o nás dozvedieť viac:', ['Viac o nás', '/o-nas/'], ['Naše referencie', '/referencie/'], 'S čím vám vieme pomôcť',
            [['IT a programovanie webov a e-shopov', '/sluzby/weby-a-eshopy/'], ['Reklama na Facebooku a Instagrame (Meta Ads)', '/sluzby/meta-ads/'], ['Reklama vo vyhľadávaní (Google Ads)', '/sluzby/google-ads/'], ['Marketingová stratégia a obsah', '/riesenia/kompletny-marketing-na-kluc/'], ['Zavedenie AI do firmy', '/sluzby/ai-riesenia/']]],
        'cs' => ['Vítejte v UPVISION. Reklama, web, data i AI u nás jdou ruku v ruce, takže nemusíte koordinovat pět dodavatelů. Děláme to od roku 2015 pro firmy v Evropě.', 'Zakladatel a majitel, strategie a obchod', 'Váš kontakt v UPVISION', 'Než se vám ozveme, můžete se o nás dozvědět víc:', ['Více o nás', '/cs/o-nas/'], ['Naše reference', '/cs/reference/'], 'S čím vám umíme pomoct',
            [['IT a programování webů a e-shopů', '/cs/sluzby/weby-a-eshopy/'], ['Reklama na Facebooku a Instagramu (Meta Ads)', '/cs/sluzby/meta-ads/'], ['Reklama ve vyhledávání (Google Ads)', '/cs/sluzby/google-ads/'], ['Marketingová strategie a obsah', '/cs/reseni/kompletni-marketing-na-klic/'], ['Zavedení AI do firmy', '/cs/sluzby/ai-reseni/']]],
        'en' => ['Welcome to UPVISION. Ads, websites, data and AI go hand in hand with us, so you don\'t have to coordinate five different suppliers. We\'ve been doing this for companies across Europe since 2015.', 'Founder and owner, strategy and sales', 'Your contact at UPVISION', 'While you wait for our reply, find out more about us:', ['About us', '/en/about-us/'], ['Our case studies', '/en/references/'], 'How we can help you',
            [['IT and development of websites and e-shops', '/en/services/websites-and-eshops/'], ['Facebook and Instagram advertising (Meta Ads)', '/en/services/meta-ads/'], ['Search advertising (Google Ads)', '/en/services/google-ads/'], ['Marketing strategy and content', '/en/solutions/full-service-marketing/'], ['AI implementation in your company', '/en/services/ai-solutions/']]],
        'uk' => ['Вітаємо в UPVISION. Реклама, сайт, дані та AI у нас ідуть пліч-о-пліч, тож вам не потрібно координувати п\'ятьох підрядників. Ми робимо це для компаній у Європі з 2015 року.', 'Засновник і власник, стратегія та продажі', 'Ваш контакт в UPVISION', 'Поки ми готуємо відповідь, дізнайтеся про нас більше:', ['Про нас', '/uk/pro-nas/'], ['Наші кейси', '/uk/keisy/'], 'З чим ми можемо допомогти',
            [['IT та розробка сайтів і інтернет-магазинів', '/uk/posluhy/saity-ta-internet-mahazyny/'], ['Реклама у Facebook та Instagram (Meta Ads)', '/uk/posluhy/meta-ads/'], ['Пошукова реклама (Google Ads)', '/uk/posluhy/google-ads/'], ['Маркетингова стратегія та контент', '/uk/rishennia/marketynh-pid-kliuch/'], ['Впровадження AI у компанії', '/uk/posluhy/ai-rishennia/']]],
        'de' => ['Willkommen bei UPVISION. Werbung, Website, Daten und KI gehen bei uns Hand in Hand, Sie müssen also nicht fünf Dienstleister koordinieren. Das machen wir seit 2015 für Unternehmen in ganz Europa.', 'Gründer und Inhaber, Strategie und Vertrieb', 'Ihr Ansprechpartner bei UPVISION', 'Bis wir uns melden, können Sie uns hier näher kennenlernen:', ['Über uns', '/de/ueber-uns/'], ['Unsere Referenzen', '/de/referenzen/'], 'Wobei wir Sie unterstützen',
            [['IT und Programmierung von Websites und Onlineshops', '/de/leistungen/websites-und-onlineshops/'], ['Werbung auf Facebook und Instagram (Meta Ads)', '/de/leistungen/meta-ads/'], ['Suchmaschinenwerbung (Google Ads)', '/de/leistungen/google-ads/'], ['Marketingstrategie und Content', '/de/loesungen/marketing-komplettloesung/'], ['KI-Einführung im Unternehmen', '/de/leistungen/ki-loesungen/']]],
    ];
    return $M[$lang] ?? $M['sk'];
}

/** The current training (Jan, 14 Dec 2026): one place for date, venue and price used in the thank-you e-mail. */
function upv_training_info(string $lang = 'sk'): array {
    $I = [
        'sk' => ['Detaily školenia', 'Prídete bez webu, odídete s vlastným', ['Termín' => '21. januára 2027 (štvrtok), 9:00', 'Miesto' => 'UPVISION, Hurbanova 40/2941, 905 01 Senica', 'Cena' => '690 € bez DPH na účastníka'], 'Čo si pripravte', ['Notebook', 'Claude (platená verzia)', 'Lovable (platená verzia)', 'GitHub účet', 'Hosting a doménu (napr. Websupport)'], ['Detail školenia', '/skolenie-tvorba-webu/'], 'Lektor školenia, konateľ UPVISION', ['Firma' => 'Firma', 'Počet účastníkov' => 'Počet účastníkov']],
        'cs' => ['Detaily školení', 'Přijdete bez webu, odejdete s vlastním', ['Termín' => '21. ledna 2027 (čtvrtek), 9:00', 'Místo' => 'UPVISION, Hurbanova 40/2941, 905 01 Senica, Slovensko', 'Cena' => '690 € bez DPH za účastníka'], 'Co si připravte', ['Notebook', 'Claude (placená verze)', 'Lovable (placená verze)', 'Účet na GitHubu', 'Hosting a doménu (např. Websupport)'], ['Detail školení', '/cs/skoleni-tvorba-webu/'], 'Lektor školení, jednatel UPVISION', ['Firma' => 'Firma', 'Počet účastníkov' => 'Počet účastníků']],
        'en' => ['Training details', 'Arrive without a website, leave with your own', ['Date' => '21 January 2027 (Thursday), 9:00', 'Venue' => 'UPVISION, Hurbanova 40/2941, 905 01 Senica, Slovakia', 'Price' => '€690 excl. VAT per participant'], 'What to prepare', ['Laptop', 'Claude (paid plan)', 'Lovable (paid plan)', 'GitHub account', 'Hosting and a domain (e.g. Websupport)'], ['Training details', '/en/web-design-training/'], 'Trainer, managing director of UPVISION', ['Firma' => 'Company', 'Počet účastníkov' => 'Participants']],
        'uk' => ['Деталі навчання', 'Прийдете без сайту, підете з власним', ['Дата' => '21 січня 2027 (четвер), 9:00', 'Місце' => 'UPVISION, Hurbanova 40/2941, 905 01 Senica, Словаччина', 'Ціна' => '690 € без ПДВ за учасника'], 'Що підготувати', ['Ноутбук', 'Claude (платна версія)', 'Lovable (платна версія)', 'Акаунт GitHub', 'Хостинг і домен (наприклад, Websupport)'], ['Деталі навчання', '/uk/navchannia-stvorennia-saitu/'], 'Лектор, директор UPVISION', ['Firma' => 'Компанія', 'Počet účastníkov' => 'Кількість учасників']],
        'de' => ['Details zur Schulung', 'Ohne Website kommen, mit eigener gehen', ['Termin' => '21. Jänner 2027 (Donnerstag), 9:00', 'Ort' => 'UPVISION, Hurbanova 40/2941, 905 01 Senica, Slowakei', 'Preis' => '690 € exkl. USt. pro Person'], 'Was Sie vorbereiten', ['Laptop', 'Claude (kostenpflichtige Version)', 'Lovable (kostenpflichtige Version)', 'GitHub-Konto', 'Hosting und Domain (z. B. Websupport)'], ['Details zur Schulung', '/de/website-schulung/'], 'Trainer, Geschäftsführer von UPVISION', ['Firma' => 'Firma', 'Počet účastníkov' => 'Teilnehmer']],
    ];
    [$eb, $title, $rows, $bringT, $bring, $more, $role, $lbl] = $I[$lang] ?? $I['sk'];
    return compact('title', 'rows', 'bringT', 'bring', 'more', 'role', 'lbl') + ['eyebrow' => $eb];
}

/** Sends the thank-you e-mail; $rows are the stored form fields (Slovak keys). */
function upv_send_thanks(string $type, string $lang, string $email, string $name, array $rows, array $calc = []): bool {
    $all = upv_thanks_texts();
    $lang = strtolower(substr($lang, 0, 2));
    $T = $all[$lang] ?? $all['sk'];
    $kind = in_array($type, ['audit', 'career', 'newsletter', 'training'], true) ? $type : (in_array($type, ['calc', 'quiz'], true) ? ($calc ? $type : 'audit') : 'contact');
    [$subject, $text] = $T[$kind];
    if ($kind === 'career') $text = sprintf($text, !empty($rows['Pozícia']) ? sprintf($T['pos'], $rows['Pozícia']) : '');

    $msg = $text;
    $greet = $name !== '' ? sprintf($T['hello'], $name) : $T['hello0'];
    $sum = [];
    if ($kind !== 'newsletter') foreach ($T['labels'] as $k => $label) if (!empty($rows[$k]) && $k !== 'E-mail') $sum[$label] = $rows[$k];
    $home = rtrim(home_url('/'), '/');
    $L = isset($all[$lang]) ? $lang : 'sk';
    $site = $home . ($L !== 'sk' ? '/' . upv_lang_dir($L) . '/' : '/');
    [$welcome, $role, $contactLbl, $intro, $about, $refs, $helpT, $svcs] = upv_thanks_more($L);
    $X = compact('welcome', 'role', 'contactLbl', 'intro', 'about', 'refs', 'helpT', 'svcs');
    $X['svc'] = !in_array($kind, ['career', 'training'], true);
    if ($kind === 'calc' || $kind === 'quiz') {
        $sum = [];
        $path = (string) ($rows['Stránka'] ?? '');
        $X['calc'] = $calc + ['eyebrow' => $T['calc_eb'], 'btn' => $T[$kind . '_btn'], 'tipsT' => $T['quiz_tips'], 'url' => $home . (preg_match('#^/[A-Za-z0-9/_-]*$#', $path) ? $path : ($kind === 'quiz' ? '/test-zdravia-marketingu/' : '/kalkulacka-roas-pno/'))];
    }
    if ($kind === 'training') {
        $TI = upv_training_info($L);
        $X['training'] = $TI;
        $X['role'] = $TI['role'];
        $sum = $TI['rows'];
        foreach (['Firma', 'Počet účastníkov'] as $k) if (!empty($rows[$k])) $sum[$TI['lbl'][$k]] = $rows[$k];
    }

    $text = $greet . "\n\n" . $msg . "\n\n" . (empty($X['training']) ? $welcome . "\n" : '');
    if (!empty($X['training'])) { $text .= $X['training']['eyebrow'] . ":\n"; foreach ($sum as $k => $v) $text .= $k . ': ' . $v . "\n"; $text .= "\n" . $X['training']['bringT'] . ":\n- " . implode("\n- ", $X['training']['bring']) . "\n" . $X['training']['more'][0] . ': ' . $home . $X['training']['more'][1] . "\n"; }
    if (!empty($X['calc'])) { $text .= "\n" . $X['calc']['eyebrow'] . ":\n" . $calc['lr'] . ': ' . $calc['roas'] . "\n" . $calc['lp'] . ': ' . $calc['pno'] . "\n" . $calc['title'] . ' ' . $calc['text'] . "\n"; foreach ($calc['rows'] as [$k, $v]) $text .= $k . ': ' . $v . "\n"; if (!empty($calc['tips'])) { $text .= "\n" . $X['calc']['tipsT'] . ":\n"; foreach ($calc['tips'] as [$k, $v]) $text .= '- ' . $k . '. ' . $v . "\n"; } $text .= $X['calc']['btn'] . ': ' . $X['calc']['url'] . "\n"; }
    if ($sum && empty($X['training'])) { $text .= "\n" . $T['sent'] . "\n"; foreach ($sum as $k => $v) $text .= $k . ': ' . $v . "\n"; }
    $text .= "\n" . $intro . "\n" . $about[0] . ': ' . $home . $about[1] . "\n" . $refs[0] . ': ' . $home . $refs[1] . "\n";
    if ($X['svc']) { $text .= "\n" . $helpT . ":\n"; foreach ($svcs as [$l, $u]) $text .= '- ' . $l . ': ' . $home . $u . "\n"; }
    $text .= "\n" . $T['bye'] . "\nJán Májek\n" . $role . "\n+421 918 995 516\njan.majek@upvision.sk\n" . preg_replace('#^https?://#', '', $site) . "\n";

    $html = upv_thanks_html($L, $subject, $greet, $msg, $sum, $T, $X, $home, $site);
    $alt = function ($m) use ($text) { $m->AltBody = $text; };
    add_action('phpmailer_init', $alt);
    $ok = wp_mail($email, $subject, $html, ['Content-Type: text/html; charset=UTF-8', 'Reply-To: Ján Májek <' . upv_form_mailbox() . '>']);
    remove_action('phpmailer_init', $alt);
    return $ok;
}

/** HTML e-mail in the look of the website: dark hero, red accents, sharp corners, bordered cards. Table layout for Gmail and Outlook. */
function upv_thanks_html(string $lang, string $subject, string $greet, string $msg, array $sum, array $T, array $X, string $home, string $site): string {
    $e = fn($v) => upv_bind_short(esc_html($v));
    $F = "font-family:'Poppins',Helvetica,Arial,sans-serif;";
    $logo = upv_mail_asset('logo.png');
    $photo = upv_mail_asset('jan.jpg');
    $eyebrow = fn($t, $c = '#EC1B35') => '<p style="margin:0 0 14px;' . $F . 'font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:' . $c . ';">' . $e($t) . '</p>';
    $para = fn($t, $c = '#5B5B5B', $sz = 16) => '<p style="margin:0 0 16px;' . $F . 'font-size:' . $sz . 'px;line-height:1.65;color:' . $c . ';">' . nl2br($e($t)) . '</p>';
    $btn = fn($label, $url, $dark = false) => '<td style="background:' . ($dark ? '#FFFFFF' : '#EC1B35') . ';' . ($dark ? 'border:1px solid #161616;' : '') . '"><a href="' . esc_url($url) . '" style="display:inline-block;padding:15px 26px;' . $F . 'font-size:15px;font-weight:600;color:' . ($dark ? '#161616' : '#FFFFFF') . ';text-decoration:none;">' . $e($label) . '&nbsp;&nbsp;&rarr;</a></td>';
    $pad = 'padding-left:44px;padding-right:44px;';

    $sumRows = '';
    foreach ($sum as $k => $v) $sumRows .= '<tr><td style="padding:14px 0;border-top:1px solid #DEDEDE;' . $F . 'font-size:13px;color:#5B5B5B;width:120px;vertical-align:top;">' . $e($k) . '</td><td style="padding:14px 0;border-top:1px solid #DEDEDE;' . $F . 'font-size:15px;color:#161616;line-height:1.55;font-weight:500;">' . nl2br($e($v)) . '</td></tr>';

    $svc = '';
    if ($X['svc']) {
        $chips = '';
        foreach ($X['svcs'] as [$l, $u]) $chips .= '<a href="' . esc_url($home . $u) . '" style="display:inline-block;margin:0 6px 8px 0;padding:9px 14px;border:1px solid #DEDEDE;' . $F . 'font-size:13px;font-weight:500;color:#161616;text-decoration:none;white-space:nowrap;">' . $e($l) . '</a>';
        $svc = '<tr><td class="upx" style="' . $pad . 'padding-top:36px;">' . $eyebrow($X['helpT']) . '<div style="line-height:1;">' . $chips . '</div></td></tr>';
    }

    $trainBlock = '';
    if (!empty($X['training'])) {
        $TI = $X['training'];
        $li = '';
        foreach ($TI['bring'] as $b) $li .= '<tr><td style="padding:6px 10px 6px 0;vertical-align:top;' . $F . 'font-size:15px;font-weight:700;color:#EC1B35;">&#10003;</td><td style="padding:6px 0;' . $F . 'font-size:15px;color:#161616;">' . $e($b) . '</td></tr>';
        $trainBlock = '<tr><td class="upx" style="' . $pad . 'padding-top:40px;">' . $eyebrow($TI['eyebrow'])
            . '<p class="upw" style="margin:0 0 18px;' . $F . 'font-size:22px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#161616;">' . $e($TI['title']) . '</p>'
            . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-bottom:1px solid #DEDEDE;">' . $sumRows . '</table></td></tr>'
            . '<tr><td class="upx" style="' . $pad . 'padding-top:32px;">' . $eyebrow($TI['bringT'], '#5B5B5B')
            . '<table role="presentation" cellpadding="0" cellspacing="0">' . $li . '</table>'
            . '<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:24px;"><tr><td style="background:#EC1B35;"><a href="' . esc_url($home . $TI['more'][1]) . '" style="display:inline-block;padding:12px 20px;' . $F . 'font-size:14px;font-weight:600;color:#FFFFFF;text-decoration:none;">' . $e($TI['more'][0]) . '&nbsp;&nbsp;&rarr;</a></td></tr></table></td></tr>';
    }
    $calcBlock = '';
    if (!empty($X['calc'])) {
        $C = $X['calc'];
        $tile = fn($k, $v) => '<td class="upt" width="50%" style="background:#171717;padding:22px 24px;vertical-align:top;">'
            . '<p style="margin:0 0 8px;' . $F . 'font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#A4A4A4;">' . $e($k) . '</p>'
            . '<p class="upn" style="margin:0;' . $F . 'font-size:38px;line-height:1.15;font-weight:700;letter-spacing:-.02em;color:#FAFAFA;white-space:nowrap;">' . $e($v) . '</p></td>';
        $bar = ['good' => '#2FB170', 'edge' => '#E8A317', 'bad' => '#EC1B35'][$C['state']] ?? '#5B5B5B';
        $cr = '';
        foreach ($C['rows'] as [$k, $v]) $cr .= '<tr><td style="padding:13px 12px 13px 0;border-top:1px solid #DEDEDE;' . $F . 'font-size:14px;line-height:1.5;color:#5B5B5B;">' . $e($k) . '</td><td align="right" style="padding:13px 0;border-top:1px solid #DEDEDE;' . $F . 'font-size:16px;font-weight:600;color:#161616;white-space:nowrap;">' . $e($v) . '</td></tr>';
        $tips = '';
        foreach ($C['tips'] ?? [] as $i => [$k, $v]) $tips .= '<tr><td width="44" style="padding:16px 0;border-top:1px solid #DEDEDE;vertical-align:top;"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="30" height="30" align="center" style="background:#EC1B35;' . $F . 'font-size:14px;font-weight:700;color:#FFFFFF;">' . ($i + 1) . '</td></tr></table></td>'
            . '<td style="padding:16px 0;border-top:1px solid #DEDEDE;"><p style="margin:0;' . $F . 'font-size:16px;line-height:1.4;font-weight:700;color:#161616;">' . $e($k) . '</p><p style="margin:6px 0 0;' . $F . 'font-size:14px;line-height:1.6;color:#5B5B5B;">' . $e($v) . '</p></td></tr>';
        if ($tips !== '') $tips = '<p style="margin:32px 0 12px;' . $F . 'font-size:19px;line-height:1.35;font-weight:700;color:#161616;">' . $e($C['tipsT']) . '</p><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-bottom:1px solid #DEDEDE;">' . $tips . '</table>';
        $calcBlock = '<tr><td class="upx" style="' . $pad . 'padding-top:40px;">' . $eyebrow($C['eyebrow'])
            . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' . $tile($C['lr'] ?? 'ROAS', $C['roas']) . '<td style="width:8px;font-size:0;">&nbsp;</td>' . $tile($C['lp'] ?? 'PNO', $C['pno']) . '</tr></table>'
            . ($C['title'] !== '' ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:8px;"><tr><td style="background:#F5F5F5;border-left:4px solid ' . $bar . ';padding:18px 20px;">'
                . '<p style="margin:0;' . $F . 'font-size:19px;line-height:1.35;font-weight:700;color:#161616;">' . $e($C['title']) . '</p>'
                . ($C['text'] !== '' ? '<p style="margin:6px 0 0;' . $F . 'font-size:14px;line-height:1.6;color:#5B5B5B;">' . $e($C['text']) . '</p>' : '') . '</td></tr></table>' : '')
            . ($cr !== '' ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;border-bottom:1px solid #DEDEDE;">' . $cr . '</table>' : '')
            . $tips
            . '<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:24px;"><tr><td style="border:1px solid #161616;"><a href="' . esc_url($C['url']) . '" style="display:inline-block;padding:11px 19px;' . $F . 'font-size:14px;font-weight:600;color:#161616;text-decoration:none;">' . $e($C['btn']) . '&nbsp;&nbsp;&rarr;</a></td></tr></table>'
            . '</td></tr>';
    }
    $host = preg_replace('#^https?://#', '', rtrim($site, '/'));
    return '<!DOCTYPE html><html lang="' . esc_attr($lang) . '"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><title>' . $e($subject) . '</title>'
        . '<style>@media (max-width:620px){.upx{padding-left:24px!important;padding-right:24px!important}.uph{font-size:30px!important}.upw{font-size:21px!important}.upc{display:block!important;width:100%!important}.upg{display:none!important}.upt{padding:18px 16px!important}.upn{font-size:27px!important}}</style></head>'
        . '<body style="margin:0;padding:0;background:#EDEDED;">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EDEDED;"><tr><td align="center" style="padding:28px 10px;">'
        . '<table role="presentation" width="640" cellpadding="0" cellspacing="0" style="width:100%;max-width:640px;background:#FFFFFF;">'
        // dark hero
        . '<tr><td class="upx" style="background:#171717;' . $pad . 'padding-top:32px;padding-bottom:40px;">'
        . '<a href="' . esc_url($site) . '" style="text-decoration:none;display:inline-block;">' . ($logo ? '<img src="' . esc_url($logo) . '" width="120" height="37" alt="UPVISION" style="display:block;border:0;width:120px;height:37px;">' : '<span style="' . $F . 'font-size:20px;font-weight:800;color:#FFFFFF;background:#EC1B35;padding:8px 14px;">UPVISION</span>') . '</a>'
        . '<div style="height:40px;line-height:40px;font-size:0;">&nbsp;</div>'
        . '<h1 class="uph" style="margin:0 0 20px;' . $F . 'font-size:32px;line-height:1.18;font-weight:700;letter-spacing:-.02em;color:#FAFAFA;">' . $e($subject) . '<span style="color:#EC1B35;">.</span></h1>'
        . '<p style="margin:0 0 12px;' . $F . 'font-size:17px;line-height:1.6;color:#FAFAFA;">' . $e($greet) . '</p>'
        . implode('', array_map(fn($t) => '<p style="margin:0 0 12px;' . $F . 'font-size:16px;line-height:1.65;color:#A4A4A4;">' . nl2br($e($t)) . '</p>', preg_split("/\n\n+/", trim($msg))))
        . '</td></tr>'
        . $calcBlock
        . (!empty($X['training']) ? $trainBlock : ''
        // welcome statement
        . '<tr><td class="upx" style="' . $pad . 'padding-top:44px;">'
        . '<p class="upw" style="margin:0 0 24px;' . $F . 'font-size:20px;line-height:1.45;font-weight:600;letter-spacing:-.01em;color:#161616;">' . $e($X['welcome']) . '</p>'
        . '<table role="presentation" cellpadding="0" cellspacing="0"><tr>'
        . '<td style="background:#EC1B35;"><a href="' . esc_url($home . $X['about'][1]) . '" style="display:inline-block;padding:12px 20px;' . $F . 'font-size:14px;font-weight:600;color:#FFFFFF;text-decoration:none;">' . $e($X['about'][0]) . '&nbsp;&nbsp;&rarr;</a></td>'
        . '<td style="width:8px;font-size:0;">&nbsp;</td>'
        . '<td style="border:1px solid #161616;"><a href="' . esc_url($home . $X['refs'][1]) . '" style="display:inline-block;padding:11px 19px;' . $F . 'font-size:14px;font-weight:600;color:#161616;text-decoration:none;">' . $e($X['refs'][0]) . '&nbsp;&nbsp;&rarr;</a></td>'
        . '</tr></table></td></tr>')
        . $svc
        // signature
        . '<tr><td class="upx" style="' . $pad . 'padding-top:40px;padding-bottom:44px;">'
        . '<p style="margin:0 0 14px;' . $F . 'font-size:15px;color:#5B5B5B;">' . $e(explode("\n", $T['bye'])[0]) . '</p>'
        . '<table role="presentation" cellpadding="0" cellspacing="0"><tr>'
        . ($photo ? '<td width="64" style="vertical-align:middle;padding-right:16px;"><img src="' . esc_url($photo) . '" width="64" height="64" alt="Ján Májek" style="display:block;border:0;width:64px;height:64px;border-radius:32px;"></td>' : '')
        . '<td style="vertical-align:middle;">'
        . '<p style="margin:0;' . $F . 'font-size:20px;font-weight:700;color:#161616;letter-spacing:-.01em;">Ján Májek</p>'
        . '<p style="margin:2px 0 10px;' . $F . 'font-size:13px;color:#5B5B5B;">' . $e($X['role']) . '</p>'
        . '<p style="margin:0;' . $F . 'font-size:14px;line-height:1.7;"><a href="tel:+421918995516" style="color:#161616;text-decoration:none;font-weight:600;">+421 918 995 516</a><span style="color:#DEDEDE;">&nbsp;&nbsp;/&nbsp;&nbsp;</span><a href="mailto:jan.majek@upvision.sk" style="color:#EC1B35;text-decoration:none;font-weight:600;">jan.majek@upvision.sk</a></p>'
        . '</td></tr></table></td></tr>'
        // footer
        . '<tr><td class="upx" style="background:#0F0F0F;' . $pad . 'padding-top:26px;padding-bottom:26px;">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>'
        . '<td style="' . $F . 'font-size:12px;line-height:1.7;color:#A4A4A4;">upvision.s.r.o. &middot; Hurbanova 40/2941, 905 01 Senica</td>'
        . '<td align="right" style="' . $F . 'font-size:12px;"><a href="' . esc_url($site) . '" style="color:#FAFAFA;text-decoration:none;font-weight:600;">' . $e($host) . '</a></td>'
        . '</tr></table></td></tr>'
        . '</table></td></tr></table></body></html>';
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

/* E-mail images (logo PNG, portrait JPG) stored as-is in uploads/upv-mail/, outside the media library so they are never turned into WebP (Outlook cannot show WebP). */
add_action('rest_api_init', function () {
    register_rest_route('upv/v1', '/mail-asset', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $name = (string) $r->get_param('name');
        if (!in_array($name, ['logo.png', 'jan.jpg'], true)) return new WP_Error('upv_name', 'Bad name', ['status' => 400]);
        $bin = base64_decode((string) $r->get_param('data'), true);
        if ($bin === false || strlen($bin) > 400000 || !@getimagesizefromstring($bin)) return new WP_Error('upv_img', 'Bad image', ['status' => 400]);
        $up = wp_upload_dir();
        $dir = trailingslashit($up['basedir']) . 'upv-mail/';
        wp_mkdir_p($dir);
        file_put_contents($dir . $name, $bin);
        return ['url' => trailingslashit($up['baseurl']) . 'upv-mail/' . $name . '?v=' . time()];
    }]);
    // Admin preview of the thank-you e-mail: /wp-json/upv/v1/mail-preview?type=audit&lang=de
    register_rest_route('upv/v1', '/mail-preview', ['methods' => 'GET', 'permission_callback' => fn() => current_user_can('manage_options'), 'callback' => function (WP_REST_Request $r) {
        $html = '';
        $cap = function ($null, $atts) use (&$html) { $html = $atts['message']; return true; };
        add_filter('pre_wp_mail', $cap, 10, 2);
        upv_send_thanks((string) ($r->get_param('type') ?: 'contact'), (string) ($r->get_param('lang') ?: 'sk'), 'preview@example.com', 'Ján Novák', ['Meno' => 'Ján Novák', 'Telefón' => '+421 900 000 000', 'Web' => 'firma.sk', 'Pozícia' => 'Grafik', 'Firma' => 'Firma s.r.o.', 'Počet účastníkov' => '2', 'Správa' => 'Ukážková správa z formulára.', 'Stránka' => $r->get_param('type') === 'quiz' ? '/test-zdravia-marketingu/' : '/kalkulacka-roas-pno/'], $r->get_param('type') === 'quiz' ? ['roas' => '44 / 100', 'pno' => '2 z 8', 'lr' => 'Skóre', 'lp' => 'V poriadku', 'state' => 'edge', 'title' => 'Marketing funguje, ale peniaze unikajú.', 'text' => 'Základ máte, no niektoré oblasti ťahajú výsledok dole. Ich opravou získate viac z rozpočtu, ktorý už míňate.', 'rows' => [['Ciele a čísla', 'Slabé miesto'], ['Meranie', 'Rezerva'], ['Web', 'V poriadku'], ['Platená reklama', 'Slabé miesto'], ['Google a AI vyhľadávanie', 'Rezerva'], ['Sociálne siete a obsah', 'V poriadku'], ['Existujúci zákazníci', 'Slabé miesto'], ['Stratégia a zodpovednosť', 'Rezerva']], 'tips' => [['Ciele a čísla: Spočítajte si cenu za zákazníka', 'Sčítajte mesačné výdavky na marketing a vydeľte ich počtom nových zákazníkov. Bez tohto čísla sa nedá rozhodnúť, ktorý kanál si zaslúži viac peňazí.'], ['Platená reklama: Vyhodnocujte reklamu podľa zisku', 'Kliky a dosah nestačia. Sledujte cenu za dopyt alebo podiel nákladov na obrate oproti marži a vypínajte kampane, ktoré prerábajú.'], ['Existujúci zákazníci: Vráťte sa k zákazníkom, ktorých už máte', 'Po každej zákazke si vypýtajte recenziu a zákazníkom posielajte pravidelný e-mail s radou alebo ponukou. Opakovaný predaj nestojí nič na reklame.']]] : ['roas' => '500 %', 'pno' => '20 %', 'lr' => 'ROAS', 'lp' => 'PNO', 'state' => 'good', 'title' => 'Reklama zarába.', 'text' => 'PNO 20 % je pod maržou 35 %. Po odrátaní tovaru a reklamy vám ostáva 1 500 € na ostatné náklady a zisk.', 'rows' => [['Hraničné PNO', '35 %'], ['Hraničný ROAS', '286 %'], ['Najvyššie výdavky na reklamu pri týchto tržbách', '3 500 €'], ['Ostáva po tovare a reklame', '1 500 €']]]);
        remove_filter('pre_wp_mail', $cap, 10);
        header('Content-Type: text/html; charset=UTF-8');
        echo $html;
        exit;
    }]);
});
function upv_mail_asset(string $name): string {
    $up = wp_upload_dir();
    $f = trailingslashit($up['basedir']) . 'upv-mail/' . $name;
    return file_exists($f) ? trailingslashit($up['baseurl']) . 'upv-mail/' . $name . '?v=' . filemtime($f) : '';
}
