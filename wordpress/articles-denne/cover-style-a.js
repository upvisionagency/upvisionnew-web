// Style A article covers (1600x900 webp). Run in the built-in browser on www.upvision.sk while logged in to WordPress.
// window.__mkCovers(slugBase, icon, items) -> result in window.__cov. items: [lang, postId, label, shortTitle, altText]
// icon(x): draws a white 24x24 lucide-style line icon with canvas calls (stroke only). Run non-blocking, read window.__cov later.
window.__mkCovers = function (slugBase, icon, items, setOg = true) {
  window.__cov = { state: 'run' };
  (async () => {
    const nonce = await fetch('/wp-admin/admin-ajax.php?action=rest-nonce', { credentials: 'include' }).then(r => r.text());
    const J = { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json' };
    const base = '/wp-content/plugins/upvision-site/assets/fonts/poppins-';
    for (const w of [400, 600]) for (const s of ['latin', 'latin-ext']) { const f = new FontFace('PopC', 'url(' + base + w + '-' + s + '.woff2)', { weight: String(w) }); await f.load(); document.fonts.add(f); }
    const out = {};
    for (const [lang, pid, label, short, alt] of items) {
      const c = document.createElement('canvas'); c.width = 1600; c.height = 900; const x = c.getContext('2d');
      x.fillStyle = '#F1F1F1'; x.fillRect(0, 0, 1600, 900);
      x.fillStyle = '#EC1B35'; x.beginPath(); x.arc(1408, 192, 423, 0, Math.PI * 2); x.fill();
      x.save(); x.translate(1254, 92); x.scale(10.25, 10.25); x.strokeStyle = '#fff'; x.lineWidth = 1.6; x.lineCap = 'round'; x.lineJoin = 'round'; icon(x); x.restore();
      const fam = lang === 'uk' ? '-apple-system, "Helvetica Neue", Arial, sans-serif' : 'PopC';
      const words = []; short.split(' ').forEach(w => { const m = w.match(/^(.{4,}-)(.{3,})$/); if (m) { words.push([m[1], false]); words.push([m[2], true]); } else words.push([w, true]); });
      const RED = ['alebo', 'nebo', 'or', 'oder', 'чи'];
      let fs = 116, lines;
      for (;;) {
        x.font = '600 ' + fs + 'px ' + fam; lines = []; let cur = '';
        words.forEach(([w], i) => { const sep = (cur && (i === 0 || words[i - 1][1])) ? ' ' : ''; const t = cur + sep + w; if (x.measureText(t).width <= 860 || !cur) cur = t; else { lines.push(cur); cur = w; } });
        lines.push(cur);
        if (lines.length <= 4 && lines.every(l => x.measureText(l).width <= 860)) break; fs -= 6;
      }
      const lh = Math.round(fs * 1.04);
      lines.forEach((l, i) => { let px = 92; const y = 808 - (lines.length - 1 - i) * lh; l.split(' ').forEach(w => { x.fillStyle = RED.includes(w) ? '#EC1B35' : '#161616'; x.fillText(w, px, y); px += x.measureText(w + ' ').width; }); });
      const fb = 808 - (lines.length - 1) * lh;
      x.font = '400 44px ' + fam; x.fillStyle = '#666'; try { x.letterSpacing = '7px'; } catch (e) {}
      x.fillText(label.toUpperCase(), 92, Math.round(fb - fs * 0.7 - 30)); try { x.letterSpacing = '0px'; } catch (e) {}
      const blob = await new Promise(r => c.toBlob(r, 'image/webp', 0.92));
      const m = await fetch('/wp-json/wp/v2/media', { method: 'POST', headers: { 'X-WP-Nonce': nonce, 'Content-Type': 'image/webp', 'Content-Disposition': 'attachment; filename="clanok-' + slugBase + '-' + lang + '.webp"' }, body: blob }).then(r => r.json());
      if (!m.id) { out[lang] = ['media fail', m.code, m.message]; continue; }
      await fetch('/wp-json/wp/v2/media/' + m.id, { method: 'POST', headers: J, body: JSON.stringify({ alt_text: alt }) });
      const body = { featured_media: m.id }; if (setOg) body.meta = { '_yoast_wpseo_opengraph-image': m.source_url, '_yoast_wpseo_opengraph-image-id': String(m.id) };
      const p = await fetch('/wp-json/wp/v2/posts/' + pid + '?lang=' + lang, { method: 'POST', headers: J, body: JSON.stringify(body) }).then(r => r.json());
      out[lang] = [m.id, m.source_url, p.featured_media, fs, lines];
    }
    window.__cov = { state: 'done', out };
  })().catch(e => { window.__cov = { state: 'err', e: String(e) }; });
  return 'started';
};
// Icons used so far:
// calculator: x.beginPath();x.roundRect(4,2,16,20,2);x.stroke(); + lines [8,6,16,6],[16,14,16,18] and dots at (16,10),(12,10),(8,10),(12,14),(8,14),(12,18),(8,18)
// instagram:  x.beginPath();x.roundRect(2,2,20,20,5);x.stroke(); x.stroke(new Path2D('M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z')); dot at (17.5,6.5)
