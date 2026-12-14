(function(){if(window.__upvh)return;window.__upvh=1;
function init(){var h=document.querySelector('.upvh');if(!h)return;var bar=h.querySelector('.upvh-bar'),timer=null,panel=null;
var megas={sluzby:h.querySelector('[data-mega=sluzby]'),riesenia:h.querySelector('[data-mega=riesenia]')};
function tone(){if(panel||h.hasAttribute('data-mob')){h.dataset.tone='white';return}
 var y=bar.getBoundingClientRect().bottom+1,secs=[].slice.call(document.querySelectorAll('[class*="upv-tone-"]')),act=null;
 for(var i=secs.length-1;i>=0;i--){var r=secs[i].getBoundingClientRect();if(r.top<=y&&r.bottom>y){act=secs[i];break}}
 if(!act)act=secs[0];var m=act&&act.className.match(/upv-tone-(\w+)/);h.dataset.tone=m?m[1]:'dark'}
function setPanel(p){if(timer){clearTimeout(timer);timer=null}if(panel===p)return;panel=p;
 for(var k in megas){if(!megas[k])continue;if(k===p){megas[k].style.top=bar.getBoundingClientRect().bottom+'px';megas[k].setAttribute('data-open','')}else megas[k].removeAttribute('data-open')}
 h.querySelectorAll('[data-panel]').forEach(function(a){a.setAttribute('aria-expanded',a.dataset.panel===p?'true':'false')});
 document.body.classList.toggle('upvh-lock',!!p);tone()}
function later(){if(timer)clearTimeout(timer);timer=setTimeout(function(){setPanel(null)},140)}
// hover intent: open after a short pause over the item, never for a cursor that was already resting there when the page loaded or that just clicked it
var openT=null;function cancelOpen(){if(openT){clearTimeout(openT);openT=null}}
h.querySelectorAll('[data-panel]').forEach(function(a){var held=a.matches(':hover');a.addEventListener('mouseenter',function(){if(held)return;cancelOpen();if(panel){setPanel(a.dataset.panel);return}openT=setTimeout(function(){openT=null;setPanel(a.dataset.panel)},180)});a.addEventListener('mouseleave',function(){held=false;cancelOpen()});a.addEventListener('click',function(){held=true;cancelOpen();setPanel(null)});a.addEventListener('focus',function(){var fv=true;try{fv=a.matches(':focus-visible')}catch(e){}if(fv&&!held)setPanel(a.dataset.panel)})});
h.querySelectorAll('[data-nopanel]').forEach(function(a){a.addEventListener('mouseenter',function(){cancelOpen();setPanel(null)})});
var nav=h.querySelector('.upvh-nav');nav&&nav.addEventListener('mouseleave',function(){cancelOpen();later()});
for(var k in megas){(function(m,k){if(!m)return;m.addEventListener('mouseenter',function(){if(timer)clearTimeout(timer)});m.addEventListener('click',function(e){if(!(e.target.closest&&e.target.closest('a,button,input,label')))setPanel(null)});m.addEventListener('mouseleave',later);
 m.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;var over=e.target.closest&&e.target.closest('.upvh-mega-in>*');if(!over&&e.clientY>=innerHeight*2/3)setPanel(null);else if(timer){clearTimeout(timer);timer=null}});})(megas[k],k)}
function inHdr(t){return t&&t.nodeType===1&&t.closest&&t.closest('.upvh')}
['wheel','touchmove'].forEach(function(ev){window.addEventListener(ev,function(e){if(panel&&!inHdr(e.target))setPanel(null)},{passive:true})});
window.addEventListener('scroll',function(e){if(panel&&!inHdr(e.target)&&e.target!==document)setPanel(null);tone()},{passive:true,capture:true});
window.addEventListener('resize',function(){if(panel&&innerWidth<1024)setPanel(null);if(innerWidth>=1024)closeMob();tone()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){setPanel(null);closeMob()}});
// services pane switching
var areas=h.querySelectorAll('.upvh-area');areas.forEach(function(a){function act(){areas.forEach(function(b){b.toggleAttribute('data-active',b===a)});h.querySelectorAll('.upvh-pane').forEach(function(p){p.toggleAttribute('data-active',p.dataset.area===a.dataset.area)})}a.addEventListener('mouseenter',act);a.addEventListener('focus',act)});
// language
var lang=h.querySelector('.upvh-lang'),lt=null;if(lang){var lb=lang.querySelector('button');
 lang.addEventListener('pointerenter',function(e){if(e.pointerType!=='mouse')return;clearTimeout(lt);lang.setAttribute('data-open','')});
 lang.addEventListener('pointerleave',function(e){if(e.pointerType!=='mouse')return;clearTimeout(lt);lt=setTimeout(function(){lang.removeAttribute('data-open')},180)});
 lb.addEventListener('click',function(){lang.toggleAttribute('data-open');lb.setAttribute('aria-expanded',lang.hasAttribute('data-open'))});
 document.addEventListener('click',function(e){if(!lang.contains(e.target))lang.removeAttribute('data-open')})}
// mobile
var burger=h.querySelector('.upvh-burger');function closeMob(){if(!h.hasAttribute('data-mob'))return;h.removeAttribute('data-mob');burger.setAttribute('aria-expanded','false');burger.setAttribute('aria-label','Otvoriť menu');burger.innerHTML=burger.dataset.open;document.body.classList.remove('upvh-lock');tone()}
burger&&burger.addEventListener('click',function(){if(h.hasAttribute('data-mob')){closeMob();return}h.setAttribute('data-mob','');burger.setAttribute('aria-expanded','true');burger.setAttribute('aria-label','Zavrieť menu');burger.innerHTML=burger.dataset.close;document.body.classList.add('upvh-lock');tone()});
h.querySelectorAll('.upvh-row[aria-expanded]').forEach(function(b){b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')!=='true';h.querySelectorAll('.upvh-row[aria-expanded]').forEach(function(o){o.setAttribute('aria-expanded','false');document.getElementById(o.getAttribute('aria-controls')).removeAttribute('data-open')});if(open){b.setAttribute('aria-expanded','true');document.getElementById(b.getAttribute('aria-controls')).setAttribute('data-open','')}})});
h.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a){setPanel(null);closeMob()}});
// mark current page
var path=location.pathname.replace(/\/+$/,'')||'/';h.querySelectorAll('.upvh-nav>a.upvh-ni,.upvh-about>a.upvh-ni').forEach(function(a){var p=(a.getAttribute('href')||'').replace(/\/+$/,'');if(p&&p!=='/'&&!a.dataset.panel&&path===p)a.setAttribute('aria-current','page')});
var ro=window.ResizeObserver?new ResizeObserver(tone):null;ro&&ro.observe(document.body);tone()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();
