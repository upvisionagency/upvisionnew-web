/* UPVISION – správanie prenesené z Lovable verzie. Nemazať. */
(function(){
if(window.__upv)return;window.__upv=1;
function T(s){return(window.upvT&&window.upvT[s])||s;}function U(p){return(window.upvU&&window.upvU[p])||p;}
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));}
function ready(f){if(document.readyState!=='loading')f();else document.addEventListener('DOMContentLoaded',f);}
ready(function(){
/* typesetting: a preposition or one-letter word never ends a line; e-shop and thousands stay together */
(function(){if(window.upvLang&&window.upvLang!=="sk")return;var W="bez|cez|do|ku|kvôli|medzi|mimo|na|nad|namiesto|napriek|naprieč|okolo|okrem|oproti|od|po|pod|podľa|pomocou|popri|pozdĺž|počas|pred|pre|pri|prostredníctvom|proti|skrz|so|spod|spomedzi|spoza|vedľa|vo|vrátane|vďaka|za|zo|znad".split("|").sort(function(a,b){return b.length-a.length}).join("|");
var re;try{re=new RegExp("(^|[^\\p{L}\\p{N}])("+W+"|\\p{L}) ","giu")}catch(e){return}
function bind(t){var o=t.replace(/\be-(?=shop)/gi,function(p){return p.slice(0,-1)+"\u2011"});if(o.indexOf(" ")<0)return o;o=o.replace(/(\d) (?=\d{3}(?!\d))/g,"$1\u00a0");for(var p="";p!==o;){p=o;o=o.replace(re,"$1$2\u00a0")}return o}
$$('[data-elementor-type]').forEach(function(root){var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var p=n.parentNode;return p&&/^(SCRIPT|STYLE|TEXTAREA|NOSCRIPT)$/.test(p.nodeName)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}}),n,a=[];while(n=w.nextNode())a.push(n);a.forEach(function(n){var v=n.nodeValue;if(v&&v.trim()){var b=bind(v);if(b!==v)n.nodeValue=b}})});})();
/* cursor glow */
$$('.upv-glow').forEach(function(el){
 el.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;var b=el.getBoundingClientRect();el.style.setProperty('--gx',(e.clientX-b.left)+'px');el.style.setProperty('--gy',(e.clientY-b.top)+'px');el.dataset.glow='on';});
 ['pointerleave','pointercancel'].forEach(function(t){el.addEventListener(t,function(){el.removeAttribute('data-glow');});});
});
/* count-up */
var NUM=/(?:\d{1,3}(?: \d{3})+|\d+)(?:[.,]\d+)?/g;
function parse(t){var s=[],last=0,m;NUM.lastIndex=0;while((m=NUM.exec(t))){var raw=m[0];if(m.index>last)s.push({t:t.slice(last,m.index)});var fr=(/[.,](\d+)$/.exec(raw)||[])[1]||'';s.push({n:Number(raw.replace(/\D/g,''))/(fr?Math.pow(10,fr.length):1),sep:raw.indexOf(' ')>-1?' ':'',dec:fr?(raw.indexOf(',')>-1?',':'.'):'',d:fr.length});last=m.index+raw.length;}if(last<t.length)s.push({t:t.slice(last)});return s;}
function fmt(v,g){var f=Math.max(0,v).toFixed(g.d).split('.'),o=f[0];if(g.sep)o=o.replace(/\B(?=(\d{3})+(?!\d))/g,g.sep);if(g.d&&f[1])o+=g.dec+f[1];return o;}
function render(s,p){return s.map(function(g){return g.t!==undefined?g.t:fmt(g.n*p,g);}).join('');}
function textNode(el){var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,null),n;while((n=w.nextNode())){if(/\d/.test(n.nodeValue))return n;}return null;}
var counters=$$('.upv-count').map(function(w){var t=w.querySelector('.elementor-heading-title,.elementor-icon-box-title')||w;return textNode(t);}).filter(Boolean);
if(!RM&&counters.length&&'IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var n=e.target.__n,txt=n.__final,s=parse(txt),t0=performance.now();
  (function tick(now){var p=Math.min(1,(now-t0)/1500);n.nodeValue=render(s,1-Math.pow(1-p,3));if(p<1)requestAnimationFrame(tick);else n.nodeValue=txt;})(t0);});},{threshold:0.1});
 counters.forEach(function(n){n.__final=n.nodeValue;var el=n.parentElement;var r=el.getBoundingClientRect();el.style.minWidth=Math.ceil(r.width)+'px';el.__n=n;n.nodeValue=render(parse(n.__final),0);io.observe(el);});
}
/* hero typing */
$$('.upv-typing').forEach(function(w){
 var h=w.querySelector('.elementor-heading-title');if(!h||RM)return;
 var lines=$$('.upv-line',h);var segs=[];lines.forEach(function(l){var hl=l.querySelector('.upv-hl')||l;var n=hl.firstChild;if(n&&n.nodeType===3){var ends=[],o=0;Array.from(n.nodeValue).forEach(function(c){o+=c.length;ends.push(o);});segs.push({line:l,node:n,ends:ends});}});
 var total=segs.reduce(function(a,s){return a+s.ends.length;},0);if(!total)return;
 var caret=document.createElement('span');caret.className='upv-caret';caret.setAttribute('aria-hidden','true');h.appendChild(caret);
 segs.forEach(function(s){s.line.style.clipPath='inset(0 100% 0 0)';});
 w.classList.add('is-typing');
 var start=function(){var dur=Math.min(1300,Math.max(650,total*24)),prev=-1,b0=performance.now();
  (function paint(now){var c=Math.min(total,Math.floor((now-b0)/dur*total));if(c!==prev){prev=c;var rem=c,cr;segs.forEach(function(s){var v=Math.min(rem,s.ends.length);rem-=v;if(!v){s.line.style.clipPath='inset(0 100% 0 0)';return;}var r=document.createRange();r.setStart(s.node,0);r.setEnd(s.node,s.ends[v-1]);var rs=r.getClientRects(),last=rs[rs.length-1];if(!last)return;cr=last;var bx=s.line.getBoundingClientRect(),top=Math.max(0,last.top-bx.top),bot=Math.min(bx.height,last.bottom-bx.top+2),right=Math.min(bx.width,last.right-bx.left+2);s.line.style.clipPath=v===s.ends.length?'none':'polygon(0 0,100% 0,100% '+top+'px,'+right+'px '+top+'px,'+right+'px '+bot+'px,0 '+bot+'px)';});
   if(cr){var hb=h.getBoundingClientRect();caret.style.left=Math.min(cr.right-hb.left,hb.width-2)+'px';caret.style.top=(cr.top-hb.top)+'px';caret.style.height=cr.height+'px';caret.style.visibility='visible';}}
   if(c<total)requestAnimationFrame(paint);else setTimeout(function(){caret.style.visibility='hidden';setTimeout(function(){w.classList.remove('is-typing');w.classList.add('is-done');},180);},1000);})(b0);};
 (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(function(){setTimeout(start,80);});
});
/* logo marquee from gallery widget */
$$('.upv-logos').forEach(function(w){
 var imgs=$$('img',w);if(!imgs.length)return;
 var mk=function(hidden){var set=document.createElement('div');set.className='upv-logo-set';if(hidden)set.setAttribute('aria-hidden','true');imgs.forEach(function(i){var d=document.createElement('div');d.className='upv-logo-item';var c=document.createElement('img');c.src=i.currentSrc||i.src;c.alt=hidden?'':(i.alt||'');c.loading='lazy';c.draggable=false;d.appendChild(c);set.appendChild(d);});return set;};
 var win=document.createElement('div');win.className='upv-logo-window';var tr=document.createElement('div');tr.className='upv-logo-track';tr.appendChild(mk(false));tr.appendChild(mk(true));win.appendChild(tr);
 var host=w.querySelector('.elementor-widget-container')||w;host.innerHTML='';host.appendChild(win);w.classList.add('is-ready');
 var drag=null;win.addEventListener('pointerdown',function(e){if(e.button!==0)return;var a=tr.getAnimations&&tr.getAnimations()[0];if(!a)return;var dur=a.effect.getComputedTiming().duration,width=tr.scrollWidth/2;drag={x:e.clientX,t:a.currentTime,a:a,mpp:dur/width,dur:dur};a.pause();win.setPointerCapture(e.pointerId);win.dataset.dragging='1';});
 win.addEventListener('pointermove',function(e){if(!drag)return;var t=drag.t-(e.clientX-drag.x)*drag.mpp;drag.a.currentTime=((t%drag.dur)+drag.dur)%drag.dur;});
 var end=function(){if(!drag)return;drag.a.play();drag=null;win.removeAttribute('data-dragging');};win.addEventListener('pointerup',end);win.addEventListener('pointercancel',end);
});
/* reference showcase */
$$('.upv-showcase').forEach(function(root){
 var strips=$$(':scope > .upv-strip',root);root.style.setProperty('--strips',strips.length);
 var open=function(s){strips.forEach(function(x){if(x===s)x.setAttribute('data-open','');else x.removeAttribute('data-open');var d=x.querySelector('.upv-strip-detail');if(d){if(x===s){d.removeAttribute('inert');d.removeAttribute('aria-hidden');}else{d.setAttribute('inert','');d.setAttribute('aria-hidden','true');}}});};
 var measure=function(){var tall=0;strips.forEach(function(s){var d=s.querySelector(':scope > .upv-strip-detail');if(!d)return;var body=d.querySelector('.upv-strip-body')||d.firstElementChild;var cs=getComputedStyle(d);var h=Math.ceil((body?body.offsetHeight:0)+parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom));s.style.setProperty('--detail-h',h+'px');tall=Math.max(tall,h);});root.style.setProperty('--detail-max',tall+'px');};
 strips.forEach(function(s,i){s.setAttribute('tabindex','0');s.setAttribute('role','group');
  s.addEventListener('mouseenter',function(){if(matchMedia('(hover: hover)').matches)open(s);});
  s.addEventListener('click',function(e){if(!s.hasAttribute('data-open')){e.preventDefault();open(s);return;}
   /* an open card is one big link to its case study */
   if(e.target.closest('a'))return;var a=s.querySelector('a[href*="/"]');if(!a)return;
   if(e.metaKey||e.ctrlKey){window.open(a.href,'_blank');}else{location.href=a.href;}});
  s.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target===s){var a=s.querySelector('a[href]');if(a)location.href=a.href;}});
  s.addEventListener('focusin',function(){open(s);});});
 open(strips[0]);measure();if('ResizeObserver' in window){var ro=new ResizeObserver(measure);strips.forEach(function(s){var b=s.querySelector('.upv-strip-body');if(b)ro.observe(b);});}
});
/* solutions tabs */
$$('.upv-sol').forEach(function(root){
 var tabs=$$('.upv-sol-tab',root),panes=$$('.upv-sol-pane',root);
 var act=function(i){tabs.forEach(function(t,j){if(i===j){t.setAttribute('data-active','');t.setAttribute('aria-selected','true');}else{t.removeAttribute('data-active');t.setAttribute('aria-selected','false');}});panes.forEach(function(p,j){p.setAttribute('data-ready','');if(i===j)p.setAttribute('data-active','');else p.removeAttribute('data-active');});};
 tabs.forEach(function(t,i){t.setAttribute('role','tab');t.setAttribute('tabindex','0');t.addEventListener('click',function(){act(i);});t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();act(i);}if(e.key==='ArrowDown'||e.key==='ArrowRight'){e.preventDefault();var n=tabs[(i+1)%tabs.length];n.focus();}if(e.key==='ArrowUp'||e.key==='ArrowLeft'){e.preventDefault();tabs[(i-1+tabs.length)%tabs.length].focus();}});});
 act(0);
});
/* process steps */
$$('.upv-steps').forEach(function(root){
 var steps=$$(':scope > .upv-step',root);if(!steps.length)return;
 var act=function(i){root.style.setProperty('--p',(i+1)/steps.length);steps.forEach(function(s,j){if(j===i)s.setAttribute('data-active','');else s.removeAttribute('data-active');if(j<=i)s.setAttribute('data-complete','');else s.removeAttribute('data-complete');});};
 steps.forEach(function(s,i){s.addEventListener('mouseenter',function(){act(i);});s.addEventListener('click',function(){act(i);});var n=s.querySelector('.upv-step-num .elementor-heading-title');if(n){n.setAttribute('tabindex','0');n.addEventListener('focus',function(){act(i);});}});
 act(0);
});
/* reels: drag scroll, one video at a time */
$$('.upv-reels').forEach(function(tr){
 var d=null,moved=false;tr.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||e.button!==0)return;d={x:e.clientX,l:tr.scrollLeft};moved=false;});
 tr.addEventListener('pointermove',function(e){if(!d)return;var dx=e.clientX-d.x;if(Math.abs(dx)>5){moved=true;tr.dataset.dragging='1';}if(moved)tr.scrollLeft=d.l-dx;});
 var up=function(){d=null;setTimeout(function(){tr.removeAttribute('data-dragging');},0);};tr.addEventListener('pointerup',up);tr.addEventListener('pointerleave',up);
 tr.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false;}},true);
});
document.addEventListener('play',function(e){var v=e.target;if(v.tagName!=='VIDEO')return;$$('.upv-reel video').forEach(function(o){if(o!==v)o.pause();});var r=v.closest('.upv-reel');if(r)r.setAttribute('data-playing','');},true);
/* map: load only after click */
$$('.upv-map-load').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();var box=b.closest('.upv-map');if(!box)return;var q=b.getAttribute('data-q')||'Hurbanova 40, 905 01 Senica';box.innerHTML='<iframe title="'+T('Mapa kancelárie UPVISION v Senici')+'" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" src="https://maps.google.com/maps?q='+encodeURIComponent(q)+'&z=16&hl='+(window.upvLang||'sk')+'&output=embed" allowfullscreen></iframe>';});});
/* form select: own dropdown in the site's style; the native <select> stays hidden and carries the value */
$$('.upv-form select').forEach(function(s,si){
 var w=document.createElement('div');w.className='upv-dd';var id='upv-dd-'+si;
 var b=document.createElement('button');b.type='button';b.className='upv-dd-b';b.setAttribute('aria-haspopup','listbox');b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls',id);
 var lbl=s.closest('label');var lt=lbl&&lbl.querySelector('.upv-lbl');
 var l=document.createElement('div');l.className='upv-dd-l';l.id=id;l.setAttribute('role','listbox');l.tabIndex=-1;l.hidden=true;if(lt)l.setAttribute('aria-label',lt.textContent);
 var opts=[].slice.call(s.options),act=-1;
 opts.forEach(function(o,i){var d=document.createElement('div');d.className='upv-dd-o';d.setAttribute('role','option');d.id=id+'-'+i;d.textContent=o.textContent;d.addEventListener('click',function(e){e.preventDefault();pick(i);close(true);});d.addEventListener('mousemove',function(){if(act!==i)hi(i);});l.appendChild(d);});
 function sync(){var i=s.selectedIndex<0?0:s.selectedIndex;b.textContent=opts[i]?opts[i].textContent:'';b.classList.toggle('upv-empty',!s.value);[].forEach.call(l.children,function(d,k){d.setAttribute('aria-selected',k===i?'true':'false');});}
 function hi(i){act=i;[].forEach.call(l.children,function(d,k){d.classList.toggle('upv-on',k===i);});l.setAttribute('aria-activedescendant',id+'-'+i);}
 function pick(i){if(s.selectedIndex!==i){s.selectedIndex=i;s.dispatchEvent(new Event('change',{bubbles:true}));}sync();}
 function open(){if(!l.hidden)return;l.hidden=false;w.classList.add('upv-open');b.setAttribute('aria-expanded','true');var r=w.getBoundingClientRect();w.classList.toggle('upv-up',innerHeight-r.bottom<l.offsetHeight+12&&r.top>l.offsetHeight+120);hi(s.selectedIndex<0?0:s.selectedIndex);}
 function close(f){if(l.hidden)return;l.hidden=true;w.classList.remove('upv-open','upv-up');b.setAttribute('aria-expanded','false');if(f)b.focus();}
 b.addEventListener('click',function(e){e.preventDefault();if(l.hidden)open();else close();});
 b.addEventListener('keydown',function(e){var k=e.key,n=opts.length;
  if(l.hidden){if(k==='ArrowDown'||k==='ArrowUp'||k==='Enter'||k===' '){e.preventDefault();open();}return;}
  if(k==='ArrowDown'){e.preventDefault();hi(Math.min(n-1,act+1));}else if(k==='ArrowUp'){e.preventDefault();hi(Math.max(0,act-1));}
  else if(k==='Home'){e.preventDefault();hi(0);}else if(k==='End'){e.preventDefault();hi(n-1);}
  else if(k==='Enter'||k===' '){e.preventDefault();pick(act);close(true);}else if(k==='Escape'){e.preventDefault();e.stopPropagation();close(true);}else if(k==='Tab'){close();}});
 document.addEventListener('pointerdown',function(e){if(!w.contains(e.target))close();});
 s.addEventListener('change',sync);if(s.form)s.form.addEventListener('reset',function(){setTimeout(sync,0);});
 w.appendChild(b);w.appendChild(l);s.classList.add('upv-dd-native');s.tabIndex=-1;s.setAttribute('aria-hidden','true');s.parentNode.insertBefore(w,s.nextSibling);
 if(lbl)lbl.addEventListener('click',function(e){if(e.target===lbl||e.target===lt){e.preventDefault();b.focus();}else if(e.target===s){e.preventDefault();}});
 sync();
});
/* FAQ accordion: one open at a time */
$$('.upv-faqs').forEach(function(root){
 var items=$$('.upv-fq',root);
 items.forEach(function(it){var b=it.querySelector('.upv-fq-b');b.addEventListener('click',function(){var open=it.hasAttribute('data-open');items.forEach(function(o){o.removeAttribute('data-open');o.querySelector('.upv-fq-b').setAttribute('aria-expanded','false');});if(!open){it.setAttribute('data-open','');b.setAttribute('aria-expanded','true');}});});
});
/* map loading is decided by the cookie consent (assets/cookie.js) */
/* video ad cards: create the <video> only on play, one at a time */
var upvPlaying=null;
$$('.upv-vc').forEach(function(f){var b=f.querySelector('.upv-vc-btn');if(!b)return;b.addEventListener('click',function(){var v=document.createElement('video');v.src=f.getAttribute('data-src');v.poster=f.getAttribute('data-poster')||'';v.controls=true;v.autoplay=true;v.playsInline=true;v.setAttribute('preload','none');
 v.addEventListener('play',function(){if(upvPlaying&&upvPlaying!==v)upvPlaying.pause();upvPlaying=v;});v.addEventListener('ended',function(){v.remove();b.style.display='';});f.appendChild(v);b.style.display='none';var pr=v.play&&v.play();if(pr&&pr.catch)pr.catch(function(){});});});
$$('.upv-vtrack').forEach(function(tr){var d=null,moved=false;tr.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||e.button!==0)return;d={x:e.clientX,l:tr.scrollLeft};moved=false;});
 tr.addEventListener('pointermove',function(e){if(!d)return;var dx=e.clientX-d.x;if(Math.abs(dx)>5){moved=true;tr.setAttribute('data-dragging','');}if(moved)tr.scrollLeft=d.l-dx;});
 var up=function(){d=null;setTimeout(function(){tr.removeAttribute('data-dragging');},0);};tr.addEventListener('pointerup',up);tr.addEventListener('pointerleave',up);
 tr.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false;}},true);});
/* PPC calculator */
$$('.upv-calc').forEach(function(c){var f=function(n){return new Intl.NumberFormat('sk-SK',{maximumFractionDigits:0}).format(n);};
 var u=function(){var b=+c.querySelector('[name=budget]').value,r=+c.querySelector('[name=roas]').value,a=+c.querySelector('[name=aov]').value,rev=b*r;
  c.querySelector('[data-o=budget]').textContent=f(b)+' \u20ac';c.querySelector('[data-o=roas]').textContent=String(r).replace('.',',')+'\u00d7';c.querySelector('[data-o=aov]').textContent=f(a)+' \u20ac';
  c.querySelector('[data-o=rev]').textContent=f(rev)+' \u20ac';c.querySelector('[data-o=orders]').textContent=f(a>0?Math.round(rev/a):0);};
 $$('input[type=range]',c).forEach(function(i){i.addEventListener('input',u);});u();});
/* form placeholder until sending is wired */
/* forms: validate, send to the site's own endpoint, show the result next to the button */
var upvTok=null,upvTokAt=0;
function upvToken(){if(upvTok&&Date.now()-upvTokAt<6e5)return upvTok;upvTokAt=Date.now();upvTok=fetch('/wp-json/upv/v1/form-token',{cache:'no-store'}).then(function(r){return r.json();}).catch(function(){upvTok=null;return null;});return upvTok;}
var FAIL=T('Správu sa nepodarilo odoslať. Skúste to znova alebo nám napíšte na jan.majek@upvision.sk.');
$$('.upv-form').forEach(function(f){
 var m=f.querySelector('.upv-msg'),btn=f.querySelector('button[type=submit]'),busy=false;
 var type=(f.elements.formType||{}).value||'contact',nl=type==='newsletter';
 var OK=nl?T('Ďakujeme, ste prihlásený na odber tipov.'):T('Ďakujeme! Ozveme sa vám do 24 hodín.');
 function thanks(){var old=f.querySelector('.upv-thanks');if(old)old.remove();var d=document.createElement('div');d.className='upv-thanks upv-span'+(nl?' upv-thanks-s':'');d.setAttribute('role','status');d.tabIndex=-1;
  d.innerHTML='<span class="upv-thanks-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></span><div><p class="upv-thanks-t">'+(nl?T('Ďakujeme, ste prihlásený na odber tipov.'):(f.dataset.thxT||T('Ďakujeme, správa je odoslaná')))+'</p>'+(nl?'':'<p class="upv-thanks-d">'+(f.dataset.thxD||T('Ozveme sa vám do 24 hodín v pracovný deň. Ak to ponáhľa, zavolajte na'))+' <a href="tel:+421918995516">+421 918 995 516</a>.</p><button type="button" class="upv-thanks-b">'+T('Poslať ďalšiu správu')+'</button>')+'</div>';
  f.classList.add('upv-sent');f.appendChild(d);d.focus({preventScroll:true});var r=d.getBoundingClientRect();if(r.top<110||r.bottom>innerHeight)window.scrollTo({top:r.top+scrollY-140,behavior:'smooth'});
  var bb=d.querySelector('.upv-thanks-b');if(bb)bb.addEventListener('click',function(){d.remove();f.classList.remove('upv-sent');var i=f.querySelector('input[name=name]');if(i)i.focus();});
  if(nl)setTimeout(function(){d.remove();f.classList.remove('upv-sent');},8000);}
 function say(t,bad){if(!m)return;m.textContent=t;m.setAttribute('role',bad?'alert':'status');m.classList.toggle('upv-msg-bad',!!bad);}
 function clear(el){el.classList.remove('upv-bad');el.removeAttribute('aria-invalid');var h=el.closest('label');var x=h&&h.querySelector('.upv-ferr');if(x)x.remove();}
 function bad(el,t){if(!el)return;el.classList.add('upv-bad');el.setAttribute('aria-invalid','true');var h=el.closest('label');if(h&&!h.querySelector('.upv-ferr')){var x=document.createElement('span');x.className='upv-ferr';x.textContent=t;h.appendChild(x);}}
 f.addEventListener('input',function(e){if(e.target.classList)clear(e.target);});f.addEventListener('change',function(e){if(e.target.classList)clear(e.target);});
 f.addEventListener('focusin',function(){upvToken().then(function(t){if(!t||!t.recaptcha||window.grecaptcha||document.getElementById('upv-rc'))return;var sc=document.createElement('script');sc.id='upv-rc';sc.src='https://www.google.com/recaptcha/api.js?render='+encodeURIComponent(t.recaptcha);sc.async=true;document.head.appendChild(sc);});},{once:true});
 function rc(t){return new Promise(function(res){if(!t||!t.recaptcha||!window.grecaptcha||!window.grecaptcha.ready)return res('');var done=false;setTimeout(function(){if(!done)res('');},6000);
  window.grecaptcha.ready(function(){window.grecaptcha.execute(t.recaptcha,{action:'form'}).then(function(k){done=true;res(k);},function(){done=true;res('');});});});}
 f.addEventListener('submit',function(e){e.preventDefault();if(busy)return;
  var E=f.elements,first=null,v=function(n){return E[n]?String(E[n].value||'').trim():'';};
  [].forEach.call(f.querySelectorAll('.upv-bad'),clear);
  function need(el,t){bad(el,t);first=first||el;}
  if(E.name&&E.name.type==='text'&&!v('name'))need(E.name,'Zadajte meno.');
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v('email')))need(E.email,T('Zadajte platný e-mail.'));
  var c=f.querySelector('.upv-consent input');if(c&&!c.checked)need(c,T('Bez súhlasu správu nemôžeme prijať.'));
  [].forEach.call(f.querySelectorAll('[data-x][required]'),function(el){if(!String(el.value||'').trim())need(el,T('Toto pole je povinné.'));});
  if(first){say(T('Skontrolujte prosím označené polia.'),true);first.focus();return;}
  busy=true;btn.disabled=true;btn.setAttribute('aria-busy','true');say('Odosielam…');
  var data={formType:type,fax:v('fax'),name:v('name'),email:v('email'),phone:v('phone'),web:v('web'),industry:v('industry'),goal:v('goal'),position:v('position'),message:v('message'),consent:true,page:location.pathname,lang:document.documentElement.lang.slice(0,2)||'sk'};
  var xx={};[].forEach.call(f.querySelectorAll('[data-x]'),function(el){xx[el.name]=String(el.value||'').trim();});data.x=xx;
  upvToken().then(function(t){data.ts=t?t.ts:'';return rc(t);}).then(function(k){data.recaptcha=k;
   return fetch('/wp-json/upv/v1/form',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});})
  .then(function(r){return r.json().then(function(j){return{s:r.status,j:j};});})
  .then(function(x){if(x.s===200&&x.j&&x.j.ok){f.reset();say('');thanks();upvTok=null;try{localStorage.setItem('upv_exit','s'+Date.now());}catch(_){}(window.dataLayer=window.dataLayer||[]).push({event:'form_submit_success',form_type:f.dataset.ga||type,form_language:(document.documentElement.lang||'sk').slice(0,2),page_path:location.pathname});}
   else if(x.s===422&&x.j.errors){var er=x.j.errors;if(er.name)bad(E.name,er.name);if(er.email)bad(E.email,er.email);if(er.consent)bad(c,er.consent);Object.keys(er).forEach(function(k){if(['name','email','consent'].indexOf(k)<0&&E[k])bad(E[k],er[k]);});say(T('Skontrolujte prosím označené polia.'),true);}
   else say((x.j&&x.j.message&&x.s!==500)?x.j.message:FAIL,true);})
  .catch(function(){say(FAIL,true);})
  .then(function(){busy=false;btn.disabled=false;btn.removeAttribute('aria-busy');});
 });
});
});
})();
document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.upv-hp').forEach(function(i){i.setAttribute('aria-label',(window.upvT&&window.upvT['Toto pole nevypĺňajte'])||'Toto pole nevypĺňajte');});});

/* Sticky sign-up bar (training page): shows after the hero, hides while the form is on screen. */
(function(){var b=document.querySelector('.upv-sticky');if(!b)return;b.hidden=false;var f=document.getElementById('prihlaska');
 function u(){var r=f?f.getBoundingClientRect():null,fv=!!(r&&r.top<innerHeight&&r.bottom>0),on=window.scrollY>innerHeight*0.8&&!fv;b.classList.toggle('on',on);document.body.classList.toggle('upv-sticky-on',on);}
 addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();})();

/* Analytics events for GTM / GA4: phone and e-mail clicks, calls to action, language switches. Sent to dataLayer only; tags fire after consent. */
(function(){
  var dl=function(o){o.page_language=(document.documentElement.lang||'sk').slice(0,2);(window.dataLayer=window.dataLayer||[]).push(o);};
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
    var h=a.getAttribute('href')||'',t=(a.textContent||'').replace(/\s+/g,' ').trim().slice(0,80);
    if(/^tel:/i.test(h))return dl({event:'contact_click',contact_method:'phone',link_text:t});
    if(/^mailto:/i.test(h))return dl({event:'contact_click',contact_method:'email',link_text:t});
    if(a.hreflang||a.closest('.upv-lang,.wpml-ls,[data-lang]'))return dl({event:'language_switch',language_to:(a.hreflang||a.getAttribute('data-lang')||t).slice(0,5).toLowerCase(),link_url:a.href});
    if(a.matches('.elementor-button,.upv-btn,.upv-cta,[class*="button"]')||/#audit|kontakt|contact|kontakty|kontaktieren/i.test(h))dl({event:'cta_click',link_text:t,link_url:a.href});
  },true);
})();

/* Bottom bar on phones: "free audit" scrolls to the form of the current page (else it opens the contact page); the bar steps aside while a form is on screen or being filled in. */
(function(){var b=document.querySelector('.upv-bar');if(!b)return;var a=b.querySelector('.upv-bar-a');
 var fs=Array.prototype.filter.call(document.querySelectorAll('form.upv-form'),function(f){var t=(f.elements.formType||{}).value;return t!=='newsletter'&&t!=='career'&&!f.closest('.upv-exit');});
 var q=document.getElementById('upv-quick'),f=q?q.querySelector('form'):fs[0],box=q||(f&&(f.closest('[id]')||f));
 if(f&&a){var sb=f.querySelector('button[type=submit]'),st=sb?(sb.textContent||'').replace(/\s+/g,' ').trim():'';
  if(f.dataset.thxT&&!q&&st&&st.length<=22)a.textContent=st;
  a.setAttribute('href','#'+(f.id||box.id||''));
  a.addEventListener('click',function(e){e.preventDefault();var bt=box.getBoundingClientRect().top,ft=f.getBoundingClientRect().top,y=(ft-bt>420?ft-16:bt)+window.scrollY-88;window.scrollTo({top:Math.max(0,y),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});var i=f.querySelector('input:not([type=hidden]):not(.upv-hp)');if(i)setTimeout(function(){try{i.focus({preventScroll:true});}catch(_){}} ,450);});}
 var typing=false;
 function u(){var seen=fs.some(function(x){var r=x.getBoundingClientRect();return r.top<innerHeight-80&&r.bottom>80;});b.classList.toggle('upv-bar-off',seen||typing);}
 document.addEventListener('focusin',function(e){typing=!!(e.target.matches&&e.target.matches('input:not([type=checkbox]):not([type=radio]),textarea,select'));u();});
 document.addEventListener('focusout',function(){typing=false;setTimeout(u,60);});
 addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();})();

/* Exit popup with the free audit offer (markup from includes/quick.php). Desktop with a mouse only: it opens once when the pointer
   leaves through the top edge, after 3 s on the page, never over the cookie settings, another dialog or a form being filled in.
   Closed without sending it stays away for 7 days, after any sent enquiry for 90 days.
   With ?upv_exit_test=1 in the address it ignores the memory and the 3 s wait and sends no analytics (for checking); the exit itself still has to happen. */
(function(){var d=document.getElementById('upv-exit');if(!d||!d.showModal)return;
 var DAY=864e5,t0=Date.now(),shown=false,sent=false,test=/[?&]upv_exit_test=1\b/.test(location.search);
 function quiet(){try{var v=localStorage.getItem('upv_exit')||'';if(!v)return false;return Date.now()-(+v.slice(1)||0)<(v.charAt(0)==='s'?90:7)*DAY;}catch(_){return false;}}
 function dl(a){if(test)return;(window.dataLayer=window.dataLayer||[]).push({event:'exit_popup_'+a,page_language:(document.documentElement.lang||'sk').slice(0,2),page_path:location.pathname});}
 function busy(){if(document.querySelector('.upvc-modal,dialog[open],[aria-modal=true]:not(#upv-exit),[data-mob],.upv-dd.upv-open'))return true;
  var a=document.activeElement;if(a&&a.matches&&a.matches('input,textarea,select,[contenteditable]'))return true;
  return Array.prototype.some.call(document.querySelectorAll('form.upv-form'),function(f){if(f.classList.contains('upv-sent'))return true;
   return Array.prototype.some.call(f.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not(.upv-hp),textarea'),function(i){return !!i.value;});});}
 function show(){shown=true;d.showModal();var n=d.querySelector('input[name=name]');if(n)n.focus();dl('view');}
 function open(){if(shown||quiet()||busy()||Date.now()-t0<3000)return;
  try{localStorage.setItem('upv_exit','c'+Date.now());}catch(_){}
  show();}
 d.addEventListener('click',function(e){if(e.target===d||(e.target.closest&&e.target.closest('[data-exit-close]')))d.close();});
 d.addEventListener('close',function(){if(!sent)dl('close');});
 var f=d.querySelector('form');if(f)new MutationObserver(function(){if(f.classList.contains('upv-sent'))sent=true;}).observe(f,{attributes:true,attributeFilter:['class']});
 if(!matchMedia('(hover:hover) and (pointer:fine)').matches||(!test&&quiet()))return;
 /* Only a real exit counts: the pointer was first seen well inside the page, then left the window through its top edge. */
 var inside=false;
 document.addEventListener('mousemove',function(e){if(e.clientY>120)inside=true;},{passive:true});
 document.documentElement.addEventListener('mouseleave',function(e){if(e.target!==document.documentElement||e.relatedTarget||e.clientY>0||!inside||innerWidth<1024)return;inside=false;if(test){if(!shown&&!d.open)show();}else open();});
})();
