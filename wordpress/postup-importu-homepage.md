# Import homepage do WordPressu (Elementor)

Súbor: `upvision-homepage-elementor.json`

## Pred importom
1. Aktívna téma **Hello Elementor**, pluginy **Elementor** a **Elementor Pro** (formulár a blok s posledným článkom sú z Pro).
2. Elementor > Nastavenia > Funkcie: zapnuté **Flexbox Container**, **Grid Container** a **Nested Elements** (na nových inštaláciách sú zapnuté).

## Import
1. wp-admin > **Šablóny > Uložené šablóny** > tlačidlo **Importovať šablóny** > vybrať JSON > **Importovať teraz**.
   (Elementor pri importe stiahne obrázky do Knižnice médií, chvíľu to trvá.)
2. **Stránky > Pridať novú**, názov „Domov“, **Upraviť s Elementorom**.
3. Ikona priečinka (Pridať šablónu) > **Moje šablóny** > „UPVISION – Homepage (SK)“ > **Vložiť**. Uložiť (Publikovať).
4. **Nastavenia > Čítanie** > „Stránka ako úvodná“ = Domov.
5. Elementor > Nastavenia > Štýl: predvolené písmo Poppins (len kontrola, písmo je nastavené priamo v prvkoch).

## Čo treba dorobiť ručne
- **Hero video** a 5 videí reklám sa zatiaľ načítavajú z Lovable. Nahrať MP4 do Knižnice médií a vymeniť odkaz (sekcia Hero > Pozadie > Video; Video widgety).
- **Animácie** (písanie nadpisu, počítanie čísel, „sklenené“ rozmazanie, plynulý pás log, progres krokov) Elementor natívne nemá. Pás log je carousel s autoplay.
- **Riešenia** sú Elementor Taby (vertikálne). Na mobile sa ukážu ako záložky nad obsahom.
- **Mapa** je zámerne len adresa s odkazom (Google mapa by bez súhlasu s cookies porušovala GDPR).
- **Hlavička, pätička, prepínač jazykov** (WPML) prídu v ďalšom kroku.
- Formulár posiela e-maily na jan.majek@upvision.sk cez WordPress. Na Websupporte odporúčame SMTP plugin, aby maily nepadali do spamu.
