"""ROAS and PNO calculator: the HTML widget (markup, styles, behaviour) and the Slovak texts of its page.
The widget is self-contained, so the page needs nothing from the plugin except the shared form handler (form.upv-form)."""
import json

# Texts of the widget. A translation supplies the same keys.
SK = {
    "locale": "sk-SK", "pct": "\u00a0%", "thou": "", "d_spend": "2 000", "d_rev": "10 000", "u_orders": "ks",
    "in_h": "Vaše čísla",
    "in_note": "Všetky sumy zadajte bez DPH a za rovnaké obdobie, napríklad za posledný mesiac.",
    "spend": "Výdavky na reklamu", "spend_h": "Čo ste zaplatili Googlu, Mete a ďalším systémom.",
    "rev": "Tržby z reklamy", "rev_h": "Hodnota objednávok, ktoré reklama priniesla.",
    "margin": "Hrubá marža", "margin_h": "Čo vám z tržby ostane po odrátaní nákupnej ceny tovaru, dopravy a poplatkov.",
    "more": "Spresniť výpočet (nepovinné)",
    "orders": "Počet objednávok", "orders_h": "Vypočítame cenu za objednávku a jej strop.",
    "fee": "Správa kampaní", "fee_h": "Mesačný poplatok agentúre alebo špecialistovi.",
    "keep": "Koľko z tržieb si chcete ponechať", "keep_h": "Podiel na mzdy, sklad, réžiu a zisk. Vyjde z neho cieľové PNO.",
    "out_h": "Výsledok",
    "roas": "ROAS", "roas_d": "Z 1 € v reklame máte {v} tržieb.",
    "pno": "PNO", "pno_d": "Z každého eura tržieb ide {v} na reklamu.",
    "be_pno": "Hraničné PNO", "be_roas": "Hraničný ROAS", "be_spend": "Najvyššie výdavky na reklamu pri týchto tržbách",
    "left": "Ostáva po tovare a reklame", "left_fee": "Ostáva po tovare, reklame a správe",
    "t_pno": "Cieľové PNO", "t_roas": "Cieľový ROAS", "t_spend": "Rozpočet na reklamu pri cieľovom PNO",
    "aov": "Priemerná hodnota objednávky", "cpo": "Cena za objednávku", "cpo_max": "Najvyššia cena za objednávku",
    "v_empty": "Zadajte výdavky na reklamu a tržby.", "v_empty_d": "Výsledok sa prepočíta hneď, ako čísla doplníte.",
    "v_nomargin": "Doplňte hrubú maržu.", "v_nomargin_d": "ROAS a PNO už vidíte. Až marža ukáže, či reklama zarába.",
    "v_good": "Reklama zarába.", "v_good_d": "PNO {pno} je pod maržou {m}. Po odrátaní tovaru a reklamy vám ostáva {left} na ostatné náklady a zisk.",
    "v_edge": "Reklama je na hranici.", "v_edge_d": "PNO {pno} je takmer rovnaké ako marža {m}. Na ostatné náklady a zisk neostáva nič.",
    "v_bad": "Reklama prerába.", "v_bad_d": "PNO {pno} je nad maržou {m}. Na každých 100 € tržieb z reklamy prerábate {loss}.",
    "v_fee": "Po zarátaní správy kampaní je výsledok {left}.",
    "v_target_ok": "Cieľové PNO {t} spĺňate.", "v_target_no": "Na cieľové PNO {t} treba pri týchto tržbách znížiť výdavky o {d} alebo zvýšiť tržby o {r}.",
    "v_keep_bad": "Podiel, ktorý si chcete ponechať, je vyšší ako marža. Cieľové PNO sa nedá vypočítať.",
    "f_h": "Pošlite si výsledok e-mailom",
    "f_p": "Výpočet vám príde do schránky v prehľadnom e-maile. Pri bezplatnom audite sa k nemu pozrieme na vaše kampane a meranie a povieme, kde reklama zarába a kde nie.",
    "f_name": "Meno", "f_mail": "E-mail", "f_web": "Adresa webu (nepovinné)", "f_web_ph": "www.vasafirma.sk",
    "f_consent": "Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.", "f_btn": "Poslať výsledok e-mailom",
    "f_tips": "Chcem dostávať aj marketingové tipy e-mailom (nepovinné).",
    "f_trap": "Toto pole nevypĺňajte", "f_goal": "Kalkulačka ROAS a PNO",
    "thx_t": "Ďakujeme, výsledok je na ceste", "thx_d": "Poslali sme vám ho e-mailom. Do 24 hodín v pracovný deň sa ozveme s ponukou bezplatného auditu. Ak to ponáhľa, zavolajte na",
    "privacy": "Čísla ostávajú vo vašom prehliadači. K nám sa dostanú, až keď si výsledok sami pošlete.",
    "m_prefix": "Výsledok z kalkulačky ROAS a PNO",
    "gdpr": "/informacna-povinnost-gdpr/",
}

CSS = """
.upv-rp{display:grid;gap:12px;font-family:Poppins,sans-serif;color:#161616}
@media(min-width:1024px){.upv-rp{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
.upv-rp *{box-sizing:border-box}
.upv-rp-in,.upv-rp-out,.upv-rp-mail{padding:28px 24px}
@media(min-width:640px){.upv-rp-in,.upv-rp-out,.upv-rp-mail{padding:40px}}
.upv-rp-in{background:#fff;border:1px solid #DEDEDE}
.upv-rp-out{background:#171717;color:#FAFAFA}
.upv-rp h2,.upv-rp h3{margin:0;font-size:24px;font-weight:600;line-height:1.3;color:inherit}
.upv-rp p{margin:0}
.upv-rp-note{margin-top:8px!important;font-size:14px;line-height:1.6;color:#5B5B5B}
.upv-rp-f{display:block;margin:24px 0 0}
.upv-rp-l{display:block;font-size:15px;font-weight:600;line-height:1.4}
.upv-rp-h{display:block;margin-top:2px;font-size:13px;line-height:1.5;color:#5B5B5B}
.upv-rp-i{position:relative;display:block;margin-top:10px}
.upv-rp-i input{display:block;width:100%;height:52px;margin:0;padding:12px 48px 12px 16px;border:1px solid #BDBDBD;border-radius:0;background:#fff;font:600 18px/1.4 Poppins,sans-serif;color:#161616;font-variant-numeric:tabular-nums;transition:border-color .2s,box-shadow .2s}
.upv-rp-i input:focus{outline:none;border-color:#EC1B35;box-shadow:0 0 0 2px rgba(236,27,53,.25)}
.upv-rp-i span{position:absolute;top:0;right:16px;line-height:52px;font-size:16px;font-weight:500;color:#5B5B5B;pointer-events:none}
.upv-rp details{margin-top:28px;border-top:1px solid #DEDEDE;padding-top:20px}
.upv-rp summary{cursor:pointer;font-size:15px;font-weight:600;color:#161616;list-style:none;display:flex;align-items:center;justify-content:space-between;gap:12px}
.upv-rp summary::-webkit-details-marker{display:none}
.upv-rp summary::after{content:"+";font-size:22px;font-weight:400;line-height:1;color:#EC1B35}
.upv-rp details[open] summary::after{content:"\\2212"}
.upv-rp summary:focus-visible{outline:2px solid #EC1B35;outline-offset:4px}
.upv-rp-priv{margin-top:24px!important;font-size:13px;line-height:1.6;color:#5B5B5B}
.upv-rp-big{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:24px}
.upv-rp-big>div{background:#202020;border:1px solid rgba(255,255,255,.11);padding:20px 16px;min-width:0}
@media(min-width:640px){.upv-rp-big>div{padding:24px}}
.upv-rp-k{font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#A4A4A4}
.upv-rp-n{margin-top:8px!important;font-size:34px;font-weight:600;line-height:1.15;font-variant-numeric:tabular-nums;white-space:nowrap}
@media(min-width:640px){.upv-rp-n{font-size:44px}}
.upv-rp-d{margin-top:10px!important;font-size:13px;line-height:1.55;color:#A4A4A4}
.upv-rp-v{margin-top:12px;padding:20px 16px;border-left:4px solid #5B5B5B;background:#202020}
@media(min-width:640px){.upv-rp-v{padding:20px 24px}}
.upv-rp-v[data-s=good]{border-color:#2FB170}.upv-rp-v[data-s=edge]{border-color:#E8A317}.upv-rp-v[data-s=bad]{border-color:#EC1B35}
.upv-rp-vt{font-size:20px;font-weight:600;line-height:1.35}
.upv-rp-vd{margin-top:6px!important;font-size:14px;line-height:1.6;color:#D4D4D4}
.upv-rp-rows{margin:20px 0 0;padding:0;list-style:none}
.upv-rp-rows li{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.11);font-size:14px;line-height:1.5}
.upv-rp-rows li:last-child{border-bottom:0}
.upv-rp-rows li[hidden]{display:none}
.upv-rp-rows span{color:#A4A4A4}.upv-rp-rows b{flex:none;font-weight:600;font-size:16px;font-variant-numeric:tabular-nums;white-space:nowrap;color:#FAFAFA}
.upv-rp-mail{grid-column:1/-1;background:#F9F9F9;border:1px solid #DEDEDE}
.upv-rp-mail>p{margin-top:10px;max-width:720px;font-size:16px;line-height:1.625;color:#5B5B5B}
.upv-rp-mail .upv-form{margin-top:28px}.upv-rp-mail .upv-rp-tips{margin-top:-8px}
@media(min-width:900px){.upv-rp-mail .upv-form{grid-template-columns:1fr 1fr 1fr}.upv-rp-mail .upv-form .upv-span{grid-column:1/-1}}
.upv-rp-tw{overflow-x:auto}
.upv-page table.upv-rp-tbl{width:100%;min-width:520px;margin:0;border-collapse:collapse;border:0;background:#fff;font-size:16px}
.upv-page table.upv-rp-tbl th,.upv-page table.upv-rp-tbl td{border:0;border-bottom:1px solid #DEDEDE;padding:16px 20px;text-align:right;background:none;font-weight:400;line-height:1.5;color:#161616;font-variant-numeric:tabular-nums;white-space:nowrap}
.upv-page table.upv-rp-tbl thead th{font-size:13px;font-weight:500;letter-spacing:.04em;text-transform:uppercase;color:#5B5B5B}
.upv-page table.upv-rp-tbl th:first-child,.upv-page table.upv-rp-tbl td:first-child{text-align:left}
.upv-page table.upv-rp-tbl tbody tr:last-child>*{border-bottom:0}
.upv-rp-fx{display:grid;gap:12px;margin:0 0 12px}@media(min-width:768px){.upv-rp-fx{grid-template-columns:1fr 1fr}}
.upv-rp-fx>div{background:#fff;padding:28px}
.upv-rp-fx h3{margin:0;font-size:20px;font-weight:600;line-height:1.4;color:#161616}
.upv-rp-fx p{margin:12px 0 0!important;font-size:15px;line-height:1.625;color:#5B5B5B}
.upv-rp-fx .upv-rp-eq{font-size:17px;font-weight:600;color:#161616}
.upv-rp-txt{max-width:768px;margin-top:40px}.upv-rp-txt p{margin:0 0 16px;font-size:16px;line-height:1.7;color:#5B5B5B}.upv-rp-txt a{color:#161616;text-decoration:underline;text-decoration-color:#EC1B35;text-underline-offset:4px}
"""

# Behaviour. L is the texts object; numbers are formatted in the page language.
JS = r"""
(function(){var root=document.currentScript.closest('.upv-rp-w').querySelector('.upv-rp');if(!root)return;
var L=JSON.parse(root.getAttribute('data-l'));
function q(s){return root.querySelector(s)}
function num(n){var el=q('[name='+n+']');if(!el)return NaN;var s=String(el.value||'').replace(/[\s\u00a0\u202f€%]/g,'');if(L.thou)s=s.replace(new RegExp('\\'+L.thou+'(?=\\d{3}(\\D|$))','g'),'');s=s.replace(',','.');if(s==='')return NaN;var v=Number(s);return isFinite(v)&&v>=0?v:NaN}
function nf(v,d){return new Intl.NumberFormat(L.locale,{minimumFractionDigits:d,maximumFractionDigits:d}).format(v)}
function eur(v,d){var r=Math.abs(v)>=100&&d===undefined?0:(d===undefined?2:d);return (v<0?'\u2212':'')+nf(Math.abs(v),r)+'\u00a0€'}
function pct(v){return nf(v,v>=100||Math.abs(v-Math.round(v))<0.05?0:1)+L.pct}
function set(k,t){var el=q('[data-o='+k+']');if(el)el.textContent=t}
var out=[];function row(k,t){var el=q('[data-r='+k+']');if(!el)return;if(t===null){el.hidden=true}else{el.hidden=false;el.querySelector('b').textContent=t;out.push([el.querySelector('span').textContent,t])}}
function clean(t){return String(t).replace(/\u00a0/g,' ')}
function fill(s,o){return s.replace(/\{(\w+)\}/g,function(_,k){return o[k]})}
var used=false;
function calc(){
 var S=num('spend'),R=num('rev'),M=num('margin'),N=num('orders'),F=num('fee'),K=num('keep');
 var v=q('.upv-rp-v'),ok=S>0&&R>0,X=q('[name=calc]');
 ['be_pno','be_roas','be_spend','left','t_pno','t_roas','t_spend','aov','cpo','cpo_max'].forEach(function(k){row(k,null)});out=[];
 if(!ok){set('roas','–');set('pno','–');set('roas_d','');set('pno_d','');v.setAttribute('data-s','none');set('vt',L.v_empty);set('vd',L.v_empty_d);X.value='';return}
 var roas=R/S*100,pno=S/R*100;
 set('roas',pct(roas));set('pno',pct(pno));set('roas_d',fill(L.roas_d,{v:eur(R/S,2)}));set('pno_d',fill(L.pno_d,{v:eur(S/R,2)}));
 var hasM=M>0&&M<=100,fee=F>0?F:0;
 if(!hasM){v.setAttribute('data-s','none');set('vt',L.v_nomargin);set('vd',L.v_nomargin_d)}
 else{
  var left=R*M/100-S,d=[];
  row('be_pno',pct(M));row('be_roas',pct(10000/M));row('be_spend',eur(R*M/100));
  q('[data-r=left] span').textContent=fee?L.left_fee:L.left;row('left',eur(left-fee));
  var st=Math.abs(pno-M)<0.5?'edge':(pno<M?'good':'bad');
  v.setAttribute('data-s',st);set('vt',L['v_'+st]);
  d.push(fill(L['v_'+st+'_d'],{pno:pct(pno),m:pct(M),left:eur(left),loss:eur(pno-M,2)}));
  if(fee&&st!=='bad')d.push(fill(L.v_fee,{left:eur(left-fee)}));
  if(K>0){
   if(K>=M)d.push(L.v_keep_bad);
   else{var tp=M-K;row('t_pno',pct(tp));row('t_roas',pct(10000/tp));row('t_spend',eur(R*tp/100));
    d.push(pno<=tp+0.05?fill(L.v_target_ok,{t:pct(tp)}):fill(L.v_target_no,{t:pct(tp),d:eur(S-R*tp/100),r:eur(S/tp*100-R)}));}
  }
  set('vd',d.join(' '));
 }
 if(N>0){row('aov',eur(R/N,2));row('cpo',eur(S/N,2));if(hasM)row('cpo_max',eur(R/N*M/100,2))}
 var rows=[[L.spend,eur(S)],[L.rev,eur(R)]];if(hasM)rows.push([L.margin,pct(M)]);if(fee)rows.push([L.fee,eur(fee)]);rows=rows.concat(out).map(function(r){return[clean(r[0]),clean(r[1])]});
 X.value=JSON.stringify({roas:clean(pct(roas)),pno:clean(pct(pno)),lr:L.roas,lp:L.pno_s||L.pno,state:v.getAttribute('data-s'),vt:hasM?q('[data-o=vt]').textContent:'',vd:hasM?clean(q('[data-o=vd]').textContent):'',rows:rows});
}
root.addEventListener('input',function(e){if(!e.target.closest('.upv-rp-in'))return;calc();if(!used){used=true;(window.dataLayer=window.dataLayer||[]).push({event:'calculator_use',calculator:'roas_pno',page_language:(document.documentElement.lang||'sk').slice(0,2)})}});
var form=q('form');if(form)form.addEventListener('submit',function(){calc();q('[name=newsletter]').value=form.elements.tips.checked?'1':''},true);
calc();
})();
"""


def _field(L, name, val, unit, mode="decimal"):
    return (f'<label class="upv-rp-f"><span class="upv-rp-l">{L[name]}</span><span class="upv-rp-h">{L[name+"_h"]}</span>'
            f'<span class="upv-rp-i"><input type="text" inputmode="{mode}" name="{name}" value="{val}" autocomplete="off"><span aria-hidden="true">{unit}</span></span></label>')


def calc_html(L=SK):
    """The calculator: inputs, live result, and a short form that e-mails the result (shared audit form)."""
    rows = "".join(f'<li data-r="{k}" hidden><span>{L[k]}</span><b></b></li>' for k in
                   ("be_pno", "be_roas", "be_spend", "left", "t_pno", "t_roas", "t_spend", "aov", "cpo", "cpo_max"))
    data = json.dumps(L, ensure_ascii=False, separators=(",", ":")).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
    form = (f'<form class="upv-form" id="vysledok-emailom" method="post" novalidate data-thx-t="{L["thx_t"]}" data-thx-d="{L["thx_d"]}">'
            f'<input type="hidden" name="formType" value="calc"><input type="hidden" name="goal" value="{L["f_goal"]}"><input type="hidden" name="calc" data-x value=""><input type="hidden" name="newsletter" data-x value="">'
            f'<input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="{L["f_trap"]}">'
            f'<label><span class="upv-lbl">{L["f_name"]}</span><input required name="name" autocomplete="name" type="text"></label>'
            f'<label><span class="upv-lbl">{L["f_mail"]}</span><input required type="email" name="email" autocomplete="email"></label>'
            f'<label><span class="upv-lbl">{L["f_web"]}</span><input name="web" type="text" placeholder="{L["f_web_ph"]}"></label>'
            f'<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="{L["gdpr"]}" target="_blank">{L["f_consent"]}</a></span></label>'
            f'<label class="upv-consent upv-span upv-rp-tips"><input type="checkbox" name="tips"><span>{L["f_tips"]}</span></label>'
            f'<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">{L["f_btn"]}</button><p class="upv-msg" role="status" style="margin:0"></p></div>'
            '</form>')
    return (f'<div class="upv-rp-w"><style>{CSS.strip()}</style><div class="upv-rp" data-l="{data}">'
            f'<div class="upv-rp-in"><h2>{L["in_h"]}</h2><p class="upv-rp-note">{L["in_note"]}</p>'
            + _field(L, "spend", L["d_spend"], "€") + _field(L, "rev", L["d_rev"], "€") + _field(L, "margin", "35", "%")
            + f'<details><summary>{L["more"]}</summary>' + _field(L, "orders", "", L["u_orders"], "numeric") + _field(L, "fee", "", "€") + _field(L, "keep", "", "%") + '</details>'
            + f'<p class="upv-rp-priv">{L["privacy"]}</p></div>'
            f'<div class="upv-rp-out" aria-live="polite"><h2>{L["out_h"]}</h2>'
            f'<div class="upv-rp-big"><div><p class="upv-rp-k">{L["roas"]}</p><p class="upv-rp-n" data-o="roas"></p><p class="upv-rp-d" data-o="roas_d"></p></div>'
            f'<div><p class="upv-rp-k">{L["pno"]}</p><p class="upv-rp-n" data-o="pno"></p><p class="upv-rp-d" data-o="pno_d"></p></div></div>'
            f'<div class="upv-rp-v" data-s="none"><p class="upv-rp-vt" data-o="vt"></p><p class="upv-rp-vd" data-o="vd"></p></div>'
            f'<ul class="upv-rp-rows">{rows}</ul></div>'
            f'<div class="upv-rp-mail upv-form-light"><h2>{L["f_h"]}</h2><p>{L["f_p"]}</p>{form}</div>'
            f'</div><script>{JS.strip()}</script></div>')
