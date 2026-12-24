// Style A covers from the cloud (no Mac needed): node make-covers.cjs <fontsDir> <outDir> <job.json>
// job.json: {"slug":"employer-branding","icon":["<svg path d>", ...],"items":[["sk","Label","Short title"], ...]}
// fontsDir holds poppins-{400,600}-latin(-ext).woff2 from /wp-content/plugins/upvision-site/assets/fonts/. Ukrainian uses Inter (system).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [fontsDir, outDir, jobFile] = process.argv.slice(2); const job = JSON.parse(fs.readFileSync(jobFile, 'utf8'));
  const fonts = {}; for (const w of [400, 600]) for (const s of ['latin', 'latin-ext']) fonts[w + '-' + s] = fs.readFileSync(path.join(fontsDir, `poppins-${w}-${s}.woff2`)).toString('base64');
  const b = await chromium.launch(); const p = await b.newPage(); await p.setContent('<canvas id=c width=1600 height=900></canvas>');
  for (const [lang, label, short] of job.items) {
    const data = await p.evaluate(async ({ fonts, lang, label, short, icon }) => {
      for (const k in fonts) { const f = new FontFace('PopC', 'url(data:font/woff2;base64,' + fonts[k] + ')', { weight: k.split('-')[0] }); await f.load(); document.fonts.add(f); }
      const c = document.getElementById('c'); const x = c.getContext('2d');
      x.fillStyle = '#F1F1F1'; x.fillRect(0, 0, 1600, 900);
      x.fillStyle = '#EC1B35'; x.beginPath(); x.arc(1408, 192, 423, 0, Math.PI * 2); x.fill();
      x.save(); x.translate(1254, 92); x.scale(10.25, 10.25); x.strokeStyle = '#fff'; x.lineWidth = 1.6; x.lineCap = 'round'; x.lineJoin = 'round'; icon.forEach(d => x.stroke(new Path2D(d))); x.restore();
      const fam = lang === 'uk' ? 'Inter, Arial, sans-serif' : 'PopC';
      const words = []; short.split(' ').forEach(w => { const m = w.match(/^(.{4,}-)(.{3,})$/); if (m) { words.push([m[1], false]); words.push([m[2], true]); } else words.push([w, true]); });
      const RED = ['alebo', 'nebo', 'or', 'oder', 'чи']; let fs = 116, lines;
      for (;;) {
        x.font = '600 ' + fs + 'px ' + fam; lines = []; let cur = '';
        words.forEach(([w], i) => { const sep = (cur && (i === 0 || words[i - 1][1])) ? ' ' : ''; const t = cur + sep + w; if (x.measureText(t).width <= 860 || !cur) cur = t; else { lines.push(cur); cur = w; } });
        lines.push(cur); if (lines.length <= 4 && lines.every(l => x.measureText(l).width <= 860)) break; fs -= 6;
      }
      const lh = Math.round(fs * 1.04);
      lines.forEach((l, i) => { let px = 92; const y = 808 - (lines.length - 1 - i) * lh; l.split(' ').forEach(w => { x.fillStyle = RED.includes(w) ? '#EC1B35' : '#161616'; x.fillText(w, px, y); px += x.measureText(w + ' ').width; }); });
      const fb = 808 - (lines.length - 1) * lh;
      x.font = '400 44px ' + fam; x.fillStyle = '#666'; x.letterSpacing = '7px'; x.fillText(label.toUpperCase(), 92, Math.round(fb - fs * 0.7 - 30)); x.letterSpacing = '0px';
      return c.toDataURL('image/webp', 0.92);
    }, { fonts, lang, label, short, icon: job.icon });
    fs.writeFileSync(path.join(outDir, `clanok-${job.slug}-${lang}.webp`), Buffer.from(data.split(',')[1], 'base64'));
  }
  await b.close();
})();
