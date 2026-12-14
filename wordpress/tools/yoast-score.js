// Run in a wp-admin tab of the test site. Yoast computes SEO/readability scores only inside the editor, so each post
// is opened in a hidden iframe; once the scores are stable they are written to _yoast_wpseo_linkdex / content_score.
// __score([ids], concurrency, restBase, maxTicks) -> results in window.__sres, progress in window.__sprog, window.__sdone when finished.
// A hidden browser tab throttles setInterval to about once a minute, so the polling clock runs in a Web Worker.
window.__score = async function (ids, conc = 3, rest = 'posts', maxTicks = 120) {
  const W = new Worker(URL.createObjectURL(new Blob(['setInterval(()=>postMessage(0),1000)'], { type: 'text/javascript' })));
  const ticks = new Set(); W.onmessage = () => ticks.forEach(f => f());
  const H = { 'X-WP-Nonce': wpApiSettings.nonce, 'Content-Type': 'application/json' };
  window.__sres = window.__sres || {};
  const one = id => new Promise(res => {
    const f = document.createElement('iframe');
    f.style.cssText = 'position:fixed;left:-3000px;top:0;width:1400px;height:900px';
    f.src = '/wp-admin/post.php?post=' + id + '&action=edit';
    let done = false, last = '', same = 0;
    const fin = async v => {
      if (done) return; done = true; ticks.delete(tick); f.remove();
      if (v) {
        const r = await fetch('/wp-json/wp/v2/' + rest + '/' + id, { method: 'POST', headers: H, body: JSON.stringify({ meta: v }) });
        window.__sres[id] = [r.status, v._yoast_wpseo_linkdex, v._yoast_wpseo_content_score];
      } else window.__sres[id] = 'timeout';
      res();
    };
    let n = 0;
    const tick = () => {
      if (++n > maxTicks) return fin(null);
      try {
        const w = f.contentWindow, st = w.wp.data.select('yoast-seo/editor');
        const s = st.getResultsForKeyword(st.getFocusKeyphrase())?.overallScore, rd = st.getReadabilityResults()?.overallScore;
        if (!s || !rd) return;
        const k = s + '/' + rd; if (k === last) same++; else { same = 0; last = k; }
        if (same >= 3) {
          const q = n => f.contentDocument.querySelector(`input[name="yoast_wpseo_${n}"]`)?.value;
          fin({ _yoast_wpseo_linkdex: String(s), _yoast_wpseo_content_score: String(rd), '_yoast_wpseo_estimated-reading-time-minutes': q('estimated-reading-time-minutes') || '' });
        }
      } catch (e) {}
    };
    ticks.add(tick);
    document.body.appendChild(f);
  });
  const q = [...ids];
  await Promise.all(Array.from({ length: conc }, async () => { while (q.length) { await one(q.shift()); window.__sprog = Object.keys(window.__sres).length; } }));
  W.terminate(); window.__sdone = true;
};
