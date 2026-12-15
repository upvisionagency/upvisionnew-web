const { chromium } = require('playwright'); const fs=require('fs');
const b64=f=>fs.readFileSync(f).toString('base64');
const F='/tmp/font/package/files/';
const items=[
 ['01','Výkonnostná reklama','Koľko stojí reklama','na Googli?','Rozpočet, cena za klik a správa kampaní'],
 ['02','Výkonnostná reklama','Koľko stojí reklama','na Facebooku a Instagrame?','Rozpočet, aukcia a správa Meta Ads'],
 ['03','Web a IT','Koľko stojí','webstránka?','Ceny tvorby webu a čo ich ovplyvňuje'],
 ['04','Web a IT','Koľko stojí','e-shop?','Shoptet, Shopify alebo WooCommerce'],
 ['05','SEO','Koľko stojí SEO','a kedy prinesie výsledky?','Ceny auditu, obsahu a linkbuildingu'],
 ['06','Sociálne siete','Správa sociálnych sietí:','cena a čo zahŕňa','Príspevky, video, reklama a report'],
 ['07','Marketing','Ako vybrať','marketingovú agentúru','10 otázok pred podpisom zmluvy'],
 ['08','Výkonnostná reklama','Reklama na TikToku:','cena a ako začať','Minimálny rozpočet, videá a správa'],
 ['09','AI','Čo je SEO a GEO','a ako sa dostať do ChatGPT','7 krokov k odporúčaniam od AI'],
 ['10','Marketing','Marketingový rozpočet','2027','Postup výpočtu a vzor rozpočtu'],
];
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1200,height:675},deviceScaleFactor:1});
for(const [n,cat,l1,l2,sub] of items){
await p.setContent(`<style>
@font-face{font-family:P;font-weight:400;src:url(data:font/woff2;base64,${b64(F+'poppins-latin-ext-400-normal.woff2')}) format('woff2');unicode-range:U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20CF}
@font-face{font-family:P;font-weight:400;src:url(data:font/woff2;base64,${b64(F+'poppins-latin-400-normal.woff2')}) format('woff2')}
@font-face{font-family:P;font-weight:600;src:url(data:font/woff2;base64,${b64(F+'poppins-latin-ext-600-normal.woff2')}) format('woff2');unicode-range:U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20CF}
@font-face{font-family:P;font-weight:600;src:url(data:font/woff2;base64,${b64(F+'poppins-latin-600-normal.woff2')}) format('woff2')}
body{margin:0;width:1200px;height:675px;background:#171717;font-family:P;color:#fff;position:relative;overflow:hidden}
.logo{position:absolute;left:80px;top:72px}.cat{position:absolute;right:80px;top:96px;font-size:22px;color:#a3a3a3;letter-spacing:.04em;text-transform:uppercase}
.t{position:absolute;left:80px;top:250px;font-weight:600;font-size:${Math.max(l1.length,l2.length)>24?62:74}px;line-height:1.18}
.hl{display:inline-block;background:#383838;padding:2px 16px 4px;margin-left:-16px;margin-top:10px;white-space:nowrap}
.s{position:absolute;left:80px;bottom:84px;font-size:26px;color:#a3a3a3}
.bar{position:absolute;left:0;bottom:0;height:10px;width:100%;background:#ed1c3a}
</style><img class=logo src="data:image/png;base64,${b64('/tmp/covers/logo.png')}"><div class=cat>${cat}</div><div class=t>${l1}<br><span class=hl>${l2}</span></div><div class=s>${sub}</div><div class=bar></div>`);
await p.waitForTimeout(150);await p.screenshot({path:`/tmp/covers/${n}.png`});}
await br.close()})();
