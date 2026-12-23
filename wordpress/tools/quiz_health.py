"""Marketing health test: the HTML widget (markup, styles, behaviour) and the Slovak texts.
Eight questions with three answers each (0, 1 or 2 points). The result is shown on the page; the recommendations for the
weakest areas go to the visitor by e-mail through the shared form handler (form.upv-form, formType quiz)."""
import json

# Texts of the widget. A translation supplies the same keys. Each question: area name, question, three answers from worst to best,
# and the recommendation (title, text) that is e-mailed when the area is among the weakest.
SK = {
    "step": "Otázka {n} z {t}", "back": "Späť", "again": "Vyplniť test znova",
    "legend": "Vyberte jednu odpoveď",
    "q": [
        {"a": "Ciele a čísla", "q": "Viete, koľko vás stojí získanie jedného nového zákazníka?",
         "o": ["Nie, toto číslo nepoznáme", "Približne, presne ho nepočítame", "Áno, sledujeme ho pravidelne"],
         "tt": "Spočítajte si cenu za zákazníka",
         "td": "Sčítajte mesačné výdavky na marketing a vydeľte ich počtom nových zákazníkov. Bez tohto čísla sa nedá rozhodnúť, ktorý kanál si zaslúži viac peňazí."},
        {"a": "Meranie", "q": "Viete pri dopyte alebo objednávke povedať, z ktorého kanála prišli?",
         "o": ["Nie, nevieme to", "Len pri časti, napríklad z reklamy", "Áno, meriame všetky kanály vrátane telefonátov a formulárov"],
         "tt": "Nastavte meranie dopytov a objednávok",
         "td": "V Google Analytics 4 označte formuláre, telefonáty a objednávky ako kľúčové udalosti a prepojte ich s reklamnými účtami. Až potom uvidíte, ktorý kanál zarába."},
        {"a": "Web", "q": "Ako pravidelne vám web prináša dopyty alebo objednávky?",
         "o": ["Takmer vôbec", "Občas, nepravidelne", "Pravidelne, každý týždeň"],
         "tt": "Urobte z webu obchodníka",
         "td": "Na každú stránku dajte jednu jasnú výzvu, krátky formulár a telefón hneď hore. Skontrolujte rýchlosť a čitateľnosť na mobile, z ktorého dnes chodí väčšina návštev."},
        {"a": "Platená reklama", "q": "Viete, či vaša platená reklama na Googli, Facebooku alebo Instagrame zarába?",
         "o": ["Reklamu nerobíme alebo jej výsledok nepoznáme", "Vidíme kliky a dosah, zisk nie", "Áno, poznáme návratnosť každej kampane"],
         "tt": "Vyhodnocujte reklamu podľa zisku",
         "td": "Kliky a dosah nestačia. Sledujte cenu za dopyt alebo podiel nákladov na obrate oproti marži a vypínajte kampane, ktoré prerábajú."},
        {"a": "Google a AI vyhľadávanie", "q": "Nájdu vás ľudia na Googli, keď hľadajú vašu službu alebo produkt, a nie názov firmy?",
         "o": ["Nie alebo to nevieme", "Na pár fráz, väčšinou mimo prvej strany", "Áno, na hlavné frázy sme na prvej strane"],
         "tt": "Získajte miesto na prvej strane",
         "td": "Vyberte 5 až 10 fráz, ktoré zákazníci naozaj hľadajú, a pre každú pripravte samostatnú stránku s jasnou odpoveďou. Z rovnakého obsahu čerpajú aj AI nástroje ako ChatGPT."},
        {"a": "Sociálne siete a obsah", "q": "Ako u vás vzniká obsah na sociálne siete a web?",
         "o": ["Nepravidelne, keď ostane čas", "Pravidelne, ale bez plánu a cieľa", "Podľa plánu, s cieľom a vyhodnotením"],
         "tt": "Dajte obsahu plán",
         "td": "Stačí mesačný plán s tromi druhmi príspevkov: dôkaz (výsledky a recenzie), odbornosť (rady) a ponuka. Každý príspevok má mať cieľ, ktorý sa dá zmerať."},
        {"a": "Existujúci zákazníci", "q": "Pracujete so zákazníkmi, ktorí u vás už nakúpili (e-maily, recenzie, opakovaný predaj)?",
         "o": ["Nie, po predaji sa im neozývame", "Občas, bez systému", "Áno, systematicky"],
         "tt": "Vráťte sa k zákazníkom, ktorých už máte",
         "td": "Po každej zákazke si vypýtajte recenziu a zákazníkom posielajte pravidelný e-mail s radou alebo ponukou. Opakovaný predaj nestojí nič na reklame."},
        {"a": "Stratégia a zodpovednosť", "q": "Má váš marketing plán a človeka, ktorý zaň zodpovedá?",
         "o": ["Nie, rieši sa popri inej práci", "Niekto ho rieši, ale bez plánu a rozpočtu", "Áno, máme plán, rozpočet aj zodpovedného človeka"],
         "tt": "Určte plán, rozpočet a zodpovednosť",
         "td": "Spíšte ciele na 12 mesiacov, rozpočet po kanáloch a jedno meno, ktoré zodpovedá za výsledok. Bez toho sa marketing robí len vtedy, keď ostane čas."},
    ],
    "rate": ["Slabé miesto", "Rezerva", "V poriadku"],
    "out_h": "Váš výsledok", "score": "Skóre", "strong": "V poriadku", "of": "{n} z {t}",
    "lv": [
        {"t": "Marketing stojí na náhode.", "d": "Zákazníci k vám chodia skôr vďaka odporúčaniam než vďaka marketingu. Dobrá správa: práve prvé kroky prinášajú najväčší rozdiel."},
        {"t": "Marketing funguje, ale peniaze unikajú.", "d": "Základ máte, no niektoré oblasti ťahajú výsledok dole. Ich opravou získate viac z rozpočtu, ktorý už míňate."},
        {"t": "Marketing je v dobrej kondícii.", "d": "Väčšinu dôležitých vecí máte pod kontrolou. Ďalší rast príde z doladenia detailov a z vyšších rozpočtov tam, kde reklama zarába."},
    ],
    "pri_h": "Vaše priority", "pri_none": "Slabé miesto sme nenašli. V e-maile vám pošleme tip, ako rásť ďalej.",
    "all_tt": "Pridajte tam, kde to už zarába",
    "all_td": "Základy máte zvládnuté. Zvyšujte rozpočet v kanáloch s najlepšou návratnosťou po malých krokoch a testujte jeden nový kanál za štvrťrok.",
    "f_h": "Pošlite si výsledok a odporúčania e-mailom",
    "f_p": "Ku každej priorite vám pošleme konkrétne odporúčanie, čo urobiť ako prvé. Pri bezplatnom audite sa potom pozrieme priamo na váš web, reklamu a meranie.",
    "f_name": "Meno", "f_mail": "E-mail", "f_web": "Adresa webu (nepovinné)", "f_web_ph": "www.vasafirma.sk",
    "f_consent": "Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.", "f_btn": "Poslať výsledok e-mailom",
    "f_tips": "Chcem dostávať aj marketingové tipy e-mailom (nepovinné).",
    "f_trap": "Toto pole nevypĺňajte", "f_goal": "Test zdravia marketingu",
    "thx_t": "Ďakujeme, výsledok je na ceste", "thx_d": "Poslali sme vám ho e-mailom aj s odporúčaniami. Do 24 hodín v pracovný deň sa ozveme s ponukou bezplatného auditu. Ak to ponáhľa, zavolajte na",
    "privacy": "Odpovede ostávajú vo vašom prehliadači. K nám sa dostanú, až keď si výsledok sami pošlete.",
    "gdpr": "/informacna-povinnost-gdpr/",
}

CSS = """
.upv-qz{font-family:Poppins,sans-serif;color:#161616;max-width:880px;margin:0 auto}
.upv-qz *{box-sizing:border-box}
.upv-qz p{margin:0}
.upv-qz h2,.upv-qz h3{margin:0;font-size:24px;font-weight:600;line-height:1.3;color:inherit}
.upv-qz-card{background:#fff;border:1px solid #DEDEDE;padding:28px 24px}
@media(min-width:640px){.upv-qz-card{padding:40px}}
.upv-qz-top{display:flex;align-items:center;justify-content:space-between;gap:16px;font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#5B5B5B}
.upv-qz-top b{font-weight:600;color:#EC1B35}
.upv-qz-bar{height:4px;margin-top:14px;background:#EDEDED}
.upv-qz-bar i{display:block;height:100%;width:0;background:#EC1B35;transition:width .3s}
.upv-qz fieldset{margin:28px 0 0;padding:0;border:0;min-width:0}
.upv-qz fieldset[hidden]{display:none}
.upv-qz legend{padding:0;font-size:22px;font-weight:600;line-height:1.35;color:#161616}
@media(min-width:640px){.upv-qz legend{font-size:26px}}
.upv-qz-o{position:relative;display:flex;align-items:center;gap:14px;margin-top:10px;padding:16px;border:1px solid #BDBDBD;background:#fff;font-size:16px;font-weight:500;line-height:1.45;cursor:pointer;transition:border-color .2s,background .2s}
.upv-qz legend+.upv-qz-o{margin-top:24px}
.upv-qz-o:hover{border-color:#161616}
.upv-qz-o input{position:absolute;opacity:0;width:1px;height:1px}
.upv-qz-o span:first-of-type{flex:none;width:22px;height:22px;border:2px solid #BDBDBD;border-radius:50%;transition:border-color .2s,box-shadow .2s}
.upv-qz-o:has(input:checked){border-color:#EC1B35;background:#FFF5F6}
.upv-qz-o:has(input:checked) span:first-of-type{border-color:#EC1B35;box-shadow:inset 0 0 0 4px #fff,inset 0 0 0 11px #EC1B35}
.upv-qz-o:has(input:focus-visible){outline:2px solid #EC1B35;outline-offset:2px}
.upv-qz-nav{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 24px;margin-top:24px;min-height:24px}
.upv-qz-nav button,.upv-qz-again{padding:0;border:0;background:none;font:600 15px/1.4 Poppins,sans-serif;color:#161616;text-decoration:underline;text-decoration-color:#EC1B35;text-underline-offset:4px;white-space:nowrap;cursor:pointer}
.upv-qz-nav button[hidden]{display:none}
.upv-qz-nav button:hover,.upv-qz-again:hover{background:none;color:#EC1B35}
.upv-qz-priv{flex:1 1 260px;font-size:13px;line-height:1.6;color:#5B5B5B}
.upv-qz-res{display:grid;gap:12px}
.upv-qz-res[hidden]{display:none}
.upv-qz-out{background:#171717;color:#FAFAFA;padding:28px 24px}
.upv-qz-mail{background:#F9F9F9;border:1px solid #DEDEDE;padding:28px 24px}
@media(min-width:640px){.upv-qz-out,.upv-qz-mail{padding:40px}}
.upv-qz-big{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:24px}
.upv-qz-big>div{background:#202020;border:1px solid rgba(255,255,255,.11);padding:20px 16px;min-width:0}
@media(min-width:640px){.upv-qz-big>div{padding:24px}}
.upv-qz-k{font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#A4A4A4}
.upv-qz-n{margin-top:8px!important;font-size:34px;font-weight:600;line-height:1.15;font-variant-numeric:tabular-nums;white-space:nowrap!important}
.upv-qz-n small{font-size:16px;font-weight:500;color:#A4A4A4}
@media(min-width:640px){.upv-qz-n{font-size:44px}}
.upv-qz-v{margin-top:12px;padding:20px 16px;border-left:4px solid #5B5B5B;background:#202020}
@media(min-width:640px){.upv-qz-v{padding:20px 24px}}
.upv-qz-v[data-s=good]{border-color:#2FB170}.upv-qz-v[data-s=edge]{border-color:#E8A317}.upv-qz-v[data-s=bad]{border-color:#EC1B35}
.upv-qz-vt{font-size:20px;font-weight:600;line-height:1.35}
.upv-qz-vd{margin-top:6px!important;font-size:14px;line-height:1.6;color:#D4D4D4}
.upv-qz-rows{margin:20px 0 0;padding:0;list-style:none}
.upv-qz-rows li{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.11);font-size:15px;line-height:1.5}
.upv-qz-rows li:last-child{border-bottom:0}
.upv-qz-rows b{flex:none;font-weight:600;font-size:14px;white-space:nowrap}
.upv-qz-rows b::before{content:"";display:inline-block;width:8px;height:8px;margin-right:8px;border-radius:50%;background:currentColor;vertical-align:1px}
.upv-qz-rows b[data-r="0"]{color:#FF6B7E}.upv-qz-rows b[data-r="1"]{color:#F2B84B}.upv-qz-rows b[data-r="2"]{color:#4FCB8D}
.upv-qz-again{margin-top:20px;color:#FAFAFA}.upv-qz-again:hover{color:#fff}
.upv-qz-pri{margin:20px 0 0;padding:0;list-style:none;counter-reset:p}
.upv-qz-pri li{display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid #DEDEDE;font-size:17px;font-weight:600;line-height:1.4;counter-increment:p}
.upv-qz-pri li::before{content:counter(p);flex:none;width:32px;height:32px;background:#EC1B35;color:#fff;font-size:15px;line-height:32px;text-align:center}
.upv-qz-none{margin-top:16px!important;font-size:16px;line-height:1.625;color:#5B5B5B}
.upv-qz-mail h3{margin-top:36px}
.upv-qz-mail>p.upv-qz-fp{margin-top:10px;font-size:16px;line-height:1.625;color:#5B5B5B}
.upv-qz-mail .upv-form{margin-top:28px}.upv-qz-mail .upv-qz-tips{margin-top:-8px}
@media(min-width:900px){.upv-qz-mail .upv-form{grid-template-columns:1fr 1fr 1fr}.upv-qz-mail .upv-form .upv-span{grid-column:1/-1}}
.upv-qz-ar{display:grid;gap:12px}@media(min-width:768px){.upv-qz-ar{grid-template-columns:1fr 1fr}}
.upv-qz-ar>div{background:#fff;padding:28px}
.upv-qz-ar h3{margin:0;font-size:20px;font-weight:600;line-height:1.4;color:#161616}
.upv-qz-ar p{margin:12px 0 0!important;font-size:15px;line-height:1.625;color:#5B5B5B}
.upv-qz-ar a,.upv-qz-txt a{color:#161616;text-decoration:underline;text-decoration-color:#EC1B35;text-underline-offset:4px}
.upv-qz-txt{max-width:768px;margin-top:40px}.upv-qz-txt p{margin:0 0 16px;font-size:16px;line-height:1.7;color:#5B5B5B}
"""

# Behaviour. L is the texts object. The payload uses the same shape as the calculator result (two headline tiles, verdict, rows) plus tips.
JS = r"""
(function(){var root=document.currentScript.closest('.upv-qz-w').querySelector('.upv-qz');if(!root)return;
var L=JSON.parse(root.getAttribute('data-l')),Q=L.q,T=Q.length,cur=0,started=false;
function q(s){return root.querySelector(s)}
function fill(s,o){return s.replace(/\{(\w+)\}/g,function(_,k){return o[k]})}
var sets=[].slice.call(root.querySelectorAll('fieldset')),card=q('.upv-qz-card'),res=q('.upv-qz-res'),back=q('.upv-qz-back');
function lang(){return(document.documentElement.lang||'sk').slice(0,2)}
function push(o){o.page_language=lang();(window.dataLayer=window.dataLayer||[]).push(o)}
function show(i,focus){cur=i;sets.forEach(function(f,k){f.hidden=k!==i});q('.upv-qz-step').textContent=fill(L.step,{n:i+1,t:T});q('.upv-qz-bar i').style.width=(i/T*100)+'%';back.hidden=i===0;
 if(focus){var c=sets[i].querySelector('input:checked')||sets[i].querySelector('input');if(c)c.focus({preventScroll:true})}}
function val(i){var c=sets[i].querySelector('input:checked');return c?Number(c.value):-1}
function top(el){var r=el.getBoundingClientRect();if(r.top<90||r.top>innerHeight*0.5)window.scrollTo({top:r.top+scrollY-110,behavior:'smooth'})}
function result(){
 var a=Q.map(function(_,i){return val(i)}),sum=0,ok=0;a.forEach(function(v){sum+=v;if(v===2)ok++});
 var score=Math.round(sum/(T*2)*100),li=score>=70?2:(score>=40?1:0),st=['bad','edge','good'][li];
 q('[data-o=score]').textContent=score;q('[data-o=strong]').textContent=fill(L.of,{n:ok,t:T});
 var v=q('.upv-qz-v');v.setAttribute('data-s',st);q('[data-o=vt]').textContent=L.lv[li].t;q('[data-o=vd]').textContent=L.lv[li].d;
 var rows=q('.upv-qz-rows');rows.textContent='';
 Q.forEach(function(x,i){var l=document.createElement('li'),s=document.createElement('span'),b=document.createElement('b');s.textContent=x.a;b.textContent=L.rate[a[i]];b.setAttribute('data-r',a[i]);l.appendChild(s);l.appendChild(b);rows.appendChild(l)});
 var weak=Q.map(function(x,i){return{x:x,v:a[i],i:i}}).filter(function(w){return w.v<2}).sort(function(m,n){return m.v-n.v||m.i-n.i}).slice(0,3);
 var pri=q('.upv-qz-pri'),none=q('.upv-qz-none');pri.textContent='';pri.hidden=!weak.length;none.hidden=!!weak.length;
 weak.forEach(function(w){var l=document.createElement('li');l.textContent=w.x.a;pri.appendChild(l)});
 var tips=weak.length?weak.map(function(w){return[w.x.a+': '+w.x.tt,w.x.td]}):[[L.all_tt,L.all_td]];
 q('[name=calc]').value=JSON.stringify({roas:score+' / 100',pno:fill(L.of,{n:ok,t:T}),lr:L.score,lp:L.strong,state:st,vt:L.lv[li].t,vd:L.lv[li].d,rows:Q.map(function(x,i){return[x.a,L.rate[a[i]]]}),tips:tips});
 card.hidden=true;res.hidden=false;top(res);
 push({event:'quiz_complete',quiz:'marketing_health',quiz_score:score});
}
root.addEventListener('change',function(e){var t=e.target;if(!t.closest||!t.closest('fieldset'))return;
 if(!started){started=true;push({event:'quiz_start',quiz:'marketing_health'})}
 var i=cur;setTimeout(function(){if(cur!==i||val(i)<0)return;if(i<T-1){show(i+1,true);top(card)}else result()},260)});
// Arrow keys move the selection inside a radio group and would jump to the next question; only Enter, Space or a click confirm.
root.addEventListener('keydown',function(e){var t=e.target;if(t.type==='radio'&&/^Arrow/.test(e.key)){e.preventDefault();var r=[].slice.call(sets[cur].querySelectorAll('input')),k=r.indexOf(t)+(/Down|Right/.test(e.key)?1:-1);r[(k+r.length)%r.length].focus()}
 if(t.type==='radio'&&(e.key==='Enter'||e.key===' ')){e.preventDefault();t.checked=true;t.dispatchEvent(new Event('change',{bubbles:true}))}});
root.addEventListener('click',function(e){var o=e.target.closest&&e.target.closest('.upv-qz-o');if(o&&o.querySelector('input').checked&&e.target.tagName!=='INPUT'){o.querySelector('input').dispatchEvent(new Event('change',{bubbles:true}))}});
back.addEventListener('click',function(){if(cur>0)show(cur-1,true)});
q('.upv-qz-again').addEventListener('click',function(){sets.forEach(function(f){[].forEach.call(f.querySelectorAll('input'),function(c){c.checked=false})});res.hidden=true;card.hidden=false;show(0,true);top(card)});
var form=q('form');if(form)form.addEventListener('submit',function(){q('[name=newsletter]').value=form.elements.tips.checked?'1':''},true);
show(0,false);
})();
"""


def _esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def quiz_html(L=SK):
    """The test: one question per step, the result panel, and a short form that e-mails the result with recommendations."""
    n = len(L["q"])
    sets = ""
    for i, x in enumerate(L["q"]):
        opts = "".join(f'<label class="upv-qz-o"><input type="radio" name="q{i}" value="{v}"><span aria-hidden="true"></span><span>{_esc(o)}</span></label>' for v, o in enumerate(x["o"]))
        sets += f'<fieldset{"" if i == 0 else " hidden"}><legend>{_esc(x["q"])}</legend>{opts}</fieldset>'
    data = json.dumps(L, ensure_ascii=False, separators=(",", ":")).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
    form = (f'<form class="upv-form" id="vysledok-emailom" method="post" novalidate data-thx-t="{L["thx_t"]}" data-thx-d="{L["thx_d"]}">'
            f'<input type="hidden" name="formType" value="quiz"><input type="hidden" name="goal" value="{L["f_goal"]}"><input type="hidden" name="calc" data-x value=""><input type="hidden" name="newsletter" data-x value="">'
            f'<input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="{L["f_trap"]}">'
            f'<label><span class="upv-lbl">{L["f_name"]}</span><input required name="name" autocomplete="name" type="text"></label>'
            f'<label><span class="upv-lbl">{L["f_mail"]}</span><input required type="email" name="email" autocomplete="email"></label>'
            f'<label><span class="upv-lbl">{L["f_web"]}</span><input name="web" type="text" placeholder="{L["f_web_ph"]}"></label>'
            f'<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="{L["gdpr"]}" target="_blank">{L["f_consent"]}</a></span></label>'
            f'<label class="upv-consent upv-span upv-qz-tips"><input type="checkbox" name="tips"><span>{L["f_tips"]}</span></label>'
            f'<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">{L["f_btn"]}</button><p class="upv-msg" role="status" style="margin:0"></p></div>'
            '</form>')
    step = L["step"].replace("{n}", "1").replace("{t}", str(n))
    return (f'<div class="upv-qz-w"><style>{CSS.strip()}</style><div class="upv-qz" data-l="{data}">'
            f'<div class="upv-qz-card"><div class="upv-qz-top"><span class="upv-qz-step" aria-live="polite">{step}</span></div><div class="upv-qz-bar" aria-hidden="true"><i></i></div>'
            f'{sets}<div class="upv-qz-nav"><button type="button" class="upv-qz-back" hidden>&larr; {L["back"]}</button><p class="upv-qz-priv">{L["privacy"]}</p></div></div>'
            f'<div class="upv-qz-res" hidden><div class="upv-qz-out" aria-live="polite"><h2>{L["out_h"]}</h2>'
            f'<div class="upv-qz-big"><div><p class="upv-qz-k">{L["score"]}</p><p class="upv-qz-n"><span data-o="score"></span><small> / 100</small></p></div>'
            f'<div><p class="upv-qz-k">{L["strong"]}</p><p class="upv-qz-n" data-o="strong"></p></div></div>'
            f'<div class="upv-qz-v" data-s="none"><p class="upv-qz-vt" data-o="vt"></p><p class="upv-qz-vd" data-o="vd"></p></div>'
            f'<ul class="upv-qz-rows"></ul><button type="button" class="upv-qz-again">{L["again"]}</button></div>'
            f'<div class="upv-qz-mail upv-form-light"><h2>{L["pri_h"]}</h2><ol class="upv-qz-pri"></ol><p class="upv-qz-none" hidden>{L["pri_none"]}</p>'
            f'<h3>{L["f_h"]}</h3><p class="upv-qz-fp">{L["f_p"]}</p>{form}</div></div>'
            f'</div><script>{JS.strip()}</script></div>')
