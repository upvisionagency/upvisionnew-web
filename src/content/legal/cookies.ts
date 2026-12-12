import type { ArticleBlock } from "@/content/articles";

/** Describes what this site really stores and measures; update it whenever a measuring or advertising tool is added. */
export const cookiesPolicy: ArticleBlock[] = [
  { t: "p", text: "Na tejto stránke vysvetľujeme, čo web upvision.sk ukladá vo vašom prehliadači, čo o návštevách meriame a ako môžete svoju voľbu kedykoľvek zmeniť." },
  { t: "h2", text: "Čo sú cookies" },
  { t: "p", text: "Cookies sú malé textové súbory, ktoré si web ukladá vo vašom prehliadači. Podobne funguje aj úložisko prehliadača, do ktorého si web odkladá jednoduché nastavenia. Niektoré sú potrebné na to, aby web fungoval, iné slúžia na meranie návštevnosti." },
  { t: "h2", text: "Nevyhnutné cookies a nastavenia" },
  { t: "p", text: "Náš poskytovateľ hostingu nastavuje jeden nevyhnutný súbor cookie. Zabezpečuje, že každá stránka, ktorú si otvoríte, pochádza z rovnakej verzie webu. Neobsahuje žiadne informácie o vás a jeho platnosť vyprší do 7 dní." },
  { t: "p", text: "Vo vašom prehliadači si okrem toho ukladáme dve nastavenia: jazyk, ktorý ste si na webe zvolili, a vašu voľbu z cookie lišty. Voľba z cookie lišty je vo vašom prehliadači uložená 6 mesiacov po odmietnutí a 12 mesiacov po prijatí." },
  { t: "h2", text: "Meranie návštevnosti" },
  { t: "p", text: "Návštevnosť webu meriame nástrojom od spoločnosti Lovable. Toto meranie nepoužíva cookies, neukladá nič vo vašom zariadení, neuchováva IP adresy a neidentifikuje návštevníkov." },
  { t: "p", text: "Tieto údaje pre nás zbiera Lovable. Ako s nimi narába, vysvetľujú zásady ochrany súkromia spoločnosti Lovable.", html: "Tieto údaje pre nás zbiera Lovable. Ako s nimi narába, vysvetľujú <a href=\"https://lovable.dev/privacy\" target=\"_blank\" rel=\"noopener noreferrer\">zásady ochrany súkromia spoločnosti Lovable</a>." },
  { t: "p", text: "Zaznamenáva sa:" },
  { t: "ul", items: ["navštívené stránky a odkiaľ ste na web prišli,", "krajina, prehliadač, operačný systém a typ zariadenia,", "ako dlho na stránke zostanete a ako rýchlo sa stránky načítajú,", "chyby, ktoré na webe nastanú,", "kliknutia na tlačidlá a odkazy."] },
  { t: "p", text: "Podrobné údaje sa uchovávajú 90 dní a denné súhrny jeden rok." },
  { t: "p", text: "Tam, kde sa najprv pýtame na súhlas, zaznamenávame kliknutia až po tom, ako ich prijmete. Inde ich zaznamenávame, kým ich neodmietnete. Ak váš prehliadač posiela signál Global Privacy Control, nezaznamenávame ich nikdy." },
  { t: "p", text: "Základné štatistiky návštev počítame pri každom návštevníkovi bez ohľadu na to, čo zvolíte v cookie lište: navštívené stránky, čas na stránke, rýchlosť načítania a chyby. Nepoužíva to cookies a neidentifikuje vás to." },
  { t: "h2", text: "Služby tretích strán" },
  { t: "ul", items: [
    "Mapa Google na úvodnej stránke a na stránke Kontakt sa načíta iba po povolení externých médií. Tento súhlas je oddelený od analytiky. Google pri načítaní dostane vašu IP adresu a môže si vo vašom prehliadači uložiť vlastné cookies. Povolenie môžete kedykoľvek odvolať cez Nastavenia cookies; mapa sa potom odstráni. Už uložené cookies Google môžete zmazať v prehliadači. Spracúvanie údajov spoločnosťou Google vysvetľujú jej zásady ochrany súkromia na https://policies.google.com/privacy.",
    "Písma Google Fonts. Písmo webu sa načítava zo serverov spoločnosti Google, ktorá pri tom dostane vašu IP adresu.",
    "Odkazy na iné weby a sociálne siete. Po kliknutí sa riadite pravidlami daného webu.",
  ] },
  { t: "h2", text: "Ako zmeniť svoju voľbu" },
  { t: "p", text: "Svoju voľbu môžete kedykoľvek zmeniť cez odkaz „Nastavenia cookies“ v päte každej stránky. Cookies môžete zmazať alebo zablokovať aj v nastaveniach svojho prehliadača; bez nevyhnutného súboru cookie však web nemusí fungovať správne." },
  { t: "h2", text: "Kontakt" },
  { t: "p", text: "Ako spracúvame osobné údaje, popisujú Zásady ochrany osobných údajov. S otázkami nám napíšte na upvision@upvision.sk.", html: "Ako spracúvame osobné údaje, popisujú <a href=\"/informacna-povinnost-gdpr\">Zásady ochrany osobných údajov</a>. S otázkami nám napíšte na <a href=\"mailto:upvision@upvision.sk\">upvision@upvision.sk</a>." },
];
