// Run in a wp-admin tab of the test site (needs window.__arts from the posts REST export and the raw GitHub base).
// __pushArt(id, RAW, lang) applies wordpress/i18n/articles[-<lang>]/<id>.json to the Slovak post and saves the translation
// (lang 'en' reads i18n/articles/, other languages i18n/articles-<lang>/).
window.__pushArt = async function (id, RAW, lang = 'en') {
  const H = { 'X-WP-Nonce': wpApiSettings.nonce, 'Content-Type': 'application/json' };
  const en = await fetch(RAW + 'i18n/articles' + (lang === 'en' ? '' : '-' + lang) + '/' + id + '.json').then(r => { if (!r.ok) throw new Error('no file ' + id); return r.json(); });
  const sk = window.__arts.find(a => a.id === id);
  const d = new DOMParser().parseFromString('<body>' + sk.content + '</body>', 'text/html');
  const sel = 'p,h1,h2,h3,h4,h5,h6,li,td,th,figcaption,dt,dd';
  const slots = [];
  d.body.querySelectorAll(sel).forEach(e => { if (e.querySelector(sel)) return; const h = e.innerHTML.trim(); if (h && /[A-Za-zÀ-ž]/.test(e.textContent)) slots.push(v => { e.innerHTML = v; }); });
  d.body.querySelectorAll('img[alt]').forEach(i => { const a = i.getAttribute('alt').trim(); if (a && /[A-Za-zÀ-ž]/.test(a)) slots.push(v => { i.setAttribute('alt', v.replace(/^@alt:/, '')); }); });
  if (slots.length !== en.seg.length) return [id, 'COUNT', slots.length, en.seg.length];
  en.seg.forEach((v, i) => { if (v !== '@same') slots[i](v); });
  let html = d.body.innerHTML;
  html = html.replace(/("alt":")([^"]*)(")/g, (m, a, b, c) => m); // block comment attrs stay valid JSON
  const cats = (await fetch('/wp-json/wp/v2/posts/' + id + '?_fields=categories,tags', { headers: H }).then(r => r.json()));
  const body = { source: id, lang, title: en.title, slug: en.slug, excerpt: en.excerpt, content: html,
    seo: { title: en.seo_title, desc: en.seo_desc, focuskw: en.focuskw }, terms: { category: cats.categories || [], post_tag: cats.tags || [] } };
  const r = await fetch('/wp-json/upv/v1/translate', { method: 'POST', headers: H, body: JSON.stringify(body) });
  const j = await r.json();
  return [id, r.status, j.id || j.code, j.link || j.message];
};
