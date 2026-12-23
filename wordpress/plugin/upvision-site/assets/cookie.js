/* UPVISION cookie consent: one banner, three purposes, Google Consent Mode v2 signals. Mirrors the Lovable version. */
(function(){
if(window.__upvCookie)return;window.__upvCookie=1;
function T(s){return(window.upvT&&window.upvT[s])||s;}function U(p){return(window.upvU&&window.upvU[p])||p;}
var SIG={analytics:['analytics_storage'],advertising:['ad_storage','ad_user_data','ad_personalization']};
var ALL=['analytics','advertising'],DAY=864e5,AGE={denied:183,granted:365},mem={};
function gtag(){(window.dataLayer=window.dataLayer||[]).push(arguments);}
function gpc(){return navigator.globalPrivacyControl===true;}
function answer(p){if(mem[p])return{choice:mem[p],stale:false};try{var s=JSON.parse(localStorage.getItem('cookie_consent_'+p)||'null');if(!s||(s.choice!=='granted'&&s.choice!=='denied')||typeof s.at!=='number')return null;return{choice:s.choice,stale:Date.now()-s.at>=AGE[s.choice]*DAY};}catch(e){return null;}}
function read(p){if(gpc())return'denied';var a=answer(p);return a&&!(a.stale&&a.choice==='granted')?a.choice:null;}
function signal(p,c){if(gpc())c='denied';if(!SIG[p].length)return;var u={};SIG[p].forEach(function(s){u[s]=c;});gtag('consent','update',u);}
function save(ch){Object.keys(ch).forEach(function(p){try{localStorage.setItem('cookie_consent_'+p,JSON.stringify({choice:ch[p],at:Date.now()}));delete mem[p];}catch(e){mem[p]=ch[p];}signal(p,read(p)||ch[p]);});
 (window.dataLayer=window.dataLayer||[]).push({event:'cookie_consent_update'});window.dispatchEvent(new Event('consent-change'));}
function needs(){return!gpc()&&ALL.some(function(p){var a=answer(p);return a?a.stale:true;});}
window.upvConsent={read:read,save:save,open:function(){show('settings');}};

var box=null,view=null,lastFocus=null,prevOverflow='';
var policy=/^(\/en)?\/(cookies|informacna-povinnost-gdpr|privacy-policy)\/?$/.test(location.pathname);
function sw(id,label,text,on,dis){return'<div class="upvc-row"><div class="upvc-row-h"><label for="'+id+'">'+label+'</label><span class="upvc-sw"><input type="checkbox" role="switch" id="'+id+'"'+(on?' checked':'')+(dis?' disabled':'')+'><span aria-hidden="true"></span></span></div><p>'+text+'</p></div>';}
function html(v){
 if(v==='banner')return'<div class="upvc-banner"><div><h2 id="upvc-title">'+T('Cookies a meranie návštevnosti')+'</h2><p>'+T('Cookies používame na meranie návštevnosti a reklamy, len s vaším súhlasom.')+' <a href="'+U('/cookies/')+'">'+T('Viac o cookies')+'</a> · <a href="'+U('/informacna-povinnost-gdpr/')+'">'+T('Ochrana osobných údajov')+'</a></p></div>'
  +'<div class="upvc-acts"><div class="upvc-two"><button type="button" class="upvc-btn" data-a="deny">'+T('Odmietnuť všetko')+'</button><button type="button" class="upvc-btn" data-a="accept">'+T('Prijať všetko')+'</button></div><button type="button" class="upvc-ghost" data-a="settings">'+T('Nastavenia cookies')+'</button></div></div>';
 var g=gpc();
 return'<h2 id="upvc-title">'+T('Nastavenia cookies')+'</h2>'+(g?'<p class="upvc-note">'+T('Váš prehliadač posiela signál ochrany súkromia (Global Privacy Control), preto meranie ani reklamné cookies nezapíname a súhlas nemožno zapnúť.')+'</p>':'')
  +'<div class="upvc-row"><div class="upvc-row-h"><p class="upvc-b">'+T('Nevyhnutné')+'</p><p class="upvc-always">'+T('Vždy zapnuté')+'</p></div><p>'+T('Potrebné na fungovanie webu a zapamätanie vašich nastavení.')+'</p></div>'
  +sw('upvc-analytics',T('Analytika, poskytuje Google'),T('Meranie návštevnosti a správania na webe (Google Analytics). Pomáha nám zistiť, čo na webe funguje. Súhlas môžete kedykoľvek zmeniť v päte webu.'),read('analytics')==='granted',g)
  +sw('upvc-ads',T('Marketing, poskytuje Google a Meta'),T('Vyhodnocovanie reklamných kampaní a remarketing (Google Ads, Meta). Bez povolenia vám nebudeme zobrazovať reklamu podľa návštevy tohto webu.'),read('advertising')==='granted',g)
  +'<div class="upvc-foot"><button type="button" class="upvc-out" data-a="back">'+T('Späť')+'</button><button type="button" class="upvc-btn" data-a="save">'+T('Uložiť nastavenia')+'</button></div>';
}
function pageNodes(){return Array.prototype.filter.call(document.body.children,function(n){return n!==box&&n.nodeName!=='SCRIPT'&&n.nodeName!=='STYLE';});}
function lock(on){pageNodes().forEach(function(n){if(on)n.setAttribute('inert','');else n.removeAttribute('inert');});
 if(on){prevOverflow=document.body.style.overflow;document.body.style.overflow='hidden';}else document.body.style.overflow=prevOverflow;}
function close(){if(!box)return;var modal=box.classList.contains('upvc-modal');box.remove();box=null;view=null;if(modal)lock(false);document.body.style.paddingBottom='';if(lastFocus&&lastFocus.isConnected)lastFocus.focus();}
function show(v){
 if(box)close();
 view=v;lastFocus=document.activeElement;
 var modal=!policy&&v!=='banner';
 box=document.createElement('div');box.className='upvc '+(modal?'upvc-modal ':'upvc-panel ')+'upvc-'+v;
 box.innerHTML='<div class="upvc-box" tabindex="-1" role="'+(modal?'dialog':'region')+'"'+(modal?' aria-modal="true"':'')+' aria-labelledby="upvc-title"><div class="upvc-in">'+html(v)+'</div></div>';
 document.body.appendChild(box);
 var panel=box.firstChild;
 if(modal){lock(true);panel.focus();}else{var pad=function(){if(!box)return;var bar=document.querySelector('.upv-bar');document.body.style.paddingBottom=(panel.offsetHeight+(bar&&getComputedStyle(bar).display!=='none'?bar.offsetHeight:0))+'px';};pad();if('ResizeObserver'in window)new ResizeObserver(pad).observe(panel);}
 box.addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;var a=b.getAttribute('data-a');
  if(a==='accept'||a==='deny'){var c=a==='accept'?'granted':'denied';close();save({analytics:c,advertising:c});}
  else if(a==='settings')show('settings');
  else if(a==='back'){if(needs())show('banner');else close();}
  else if(a==='save'){var on=function(id){var i=document.getElementById(id);return i&&i.checked&&!gpc()?'granted':'denied';};var ch={analytics:on('upvc-analytics'),advertising:on('upvc-ads')};close();save(ch);}});
 box.addEventListener('keydown',function(e){if(!modal)return;if(e.key==='Escape'){e.preventDefault();return;}if(e.key!=='Tab')return;
  var c=Array.prototype.slice.call(panel.querySelectorAll('a[href],button:not([disabled]),input:not([disabled])'));var f=c[0],l=c[c.length-1];if(!f){e.preventDefault();return;}
  if(e.shiftKey&&(document.activeElement===f||document.activeElement===panel)){e.preventDefault();l.focus();}else if(!e.shiftKey&&document.activeElement===l){e.preventDefault();f.focus();}});
}
/* Google map: always shown (owner's decision, 12 Dec 2026); the iframe is lazy, so it loads only near the viewport. */
function maps(){Array.prototype.forEach.call(document.querySelectorAll('.upv-map'),function(m){if(m.querySelector('iframe'))return;
 m.innerHTML='<iframe title="'+T('Mapa kancelárie UPVISION v Senici')+'" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" src="https://maps.google.com/maps?q='+encodeURIComponent('Hurbanova 40, 905 01 Senica')+'&z=16&hl='+(window.upvLang||'sk')+'&output=embed" allowfullscreen></iframe>';});}
document.addEventListener('click',function(e){var t=e.target.closest('.upvf-cookie,.upv-cookie-settings,.upv-cookie-settings a,a[href$="#nastavenia-cookies"]');if(!t)return;e.preventDefault();e.stopPropagation();show('settings');},true);
window.addEventListener('storage',function(e){if(!e.key||e.key.indexOf('cookie_consent_')===0){ALL.forEach(function(p){var c=read(p);if(c)signal(p,c);});}});
function init(){maps();if(needs())show('banner');}
if(document.readyState!=='loading')init();else document.addEventListener('DOMContentLoaded',init);
})();
