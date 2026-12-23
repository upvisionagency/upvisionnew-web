const { chromium } = require('playwright'); const fs = require('fs');
const F = '/home/user/upvisionnew-web/wordpress/plugin/upvision-site/assets/fonts/poppins-';
const b64 = p => fs.readFileSync(p).toString('base64');
const ICON = {
 bot: "x.stroke(new Path2D('M12 8V4H8'));x.beginPath();x.roundRect(4,8,16,12,2);x.stroke();x.stroke(new Path2D('M2 14h2M20 14h2M15 13v2M9 13v2'));",
 search: "x.beginPath();x.arc(11,11,8,0,Math.PI*2);x.stroke();x.stroke(new Path2D('m21 21-4.3-4.3'));",
 cap: "x.stroke(new Path2D('M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z'));x.stroke(new Path2D('M22 10v6'));x.stroke(new Path2D('M6 12.5V16a6 3 0 0 0 12 0v-3.5'));"};
const ITEMS = [
 ['bot','en','Pricing','AI chatbot for business','ai-chatbot-for-business'],['bot','cs','Ceny','AI chatbot pro firmu','ai-chatbot-pro-firmu'],['bot','de','Preise','KI-Chatbot für Unternehmen','ki-chatbot-fuer-unternehmen'],['bot','uk','Ціни','AI-чат-бот для бізнесу','ai-chat-bot-dlia-biznesu'],
 ['search','en','Guide','Do ChatGPT and Google AI recommend you?','does-chatgpt-and-google-ai-recommend-your-company'],['search','cs','Návod','Doporučuje vás ChatGPT a Google AI?','jak-zjistit-jestli-vasi-firmu-doporucuje-chatgpt-a-google-ai'],['search','de','Anleitung','Empfehlen Sie ChatGPT und Google AI?','empfehlen-chatgpt-und-google-ai-ihr-unternehmen'],['search','uk','Інструкція','Чи рекомендують вас ChatGPT і Google AI?','chy-rekomenduiut-vashu-kompaniiu-chatgpt-i-google-ai'],
 ['cap','en','Pricing','AI training for employees','ai-training-for-employees'],['cap','cs','Ceny','AI školení pro zaměstnance','ai-skoleni-pro-zamestnance'],['cap','de','Preise','KI-Schulung für Mitarbeitende','ki-schulung-fuer-mitarbeitende'],['cap','uk','Ціни','AI-навчання для працівників','ai-navchannia-dlia-pratsivnykiv']];
(async () => {
  const br = await chromium.launch(); const pg = await br.newPage();
  await pg.setContent('<html><body></body></html>');
  const fonts = {}; for (const w of [400, 600]) for (const s of ['latin', 'latin-ext']) fonts[w + s] = b64(F + w + '-' + s + '.woff2');
  for (const [ic, lang, label, short, slug] of ITEMS) {
    const data = await pg.evaluate(async ({ fonts, icon, lang, label, short }) => {
      if (!window.__f) { for (const k in fonts) { const f = new FontFace('PopC', 'url(data:font/woff2;base64,' + fonts[k] + ')', { weight: k.slice(0, 3) }); await f.load(); document.fonts.add(f); } window.__f = 1; }
      const c = document.createElement('canvas'); c.width = 1600; c.height = 900; const x = c.getContext('2d');
      x.fillStyle = '#F1F1F1'; x.fillRect(0, 0, 1600, 900);
      x.fillStyle = '#EC1B35'; x.beginPath(); x.arc(1408, 192, 423, 0, Math.PI * 2); x.fill();
      x.save(); x.translate(1254, 92); x.scale(10.25, 10.25); x.strokeStyle = '#fff'; x.lineWidth = 1.6; x.lineCap = 'round'; x.lineJoin = 'round'; eval(icon); x.restore();
      const fam = lang === 'uk' ? '"DejaVu Sans", Arial, sans-serif' : 'PopC', wt = lang === 'uk' ? '700 ' : '600 ';
      const words = []; short.split(' ').forEach(w => { const m = w.match(/^(.{4,}-)(.{3,})$/); if (m) { words.push([m[1], false]); words.push([m[2], true]); } else words.push([w, true]); });
      let fs = lang === 'uk' ? 104 : 116, lines;
      for (;;) {
        x.font = wt + fs + 'px ' + fam; lines = []; let cur = '';
        words.forEach(([w], i) => { const sep = (cur && (i === 0 || words[i - 1][1])) ? ' ' : ''; const t = cur + sep + w; if (x.measureText(t).width <= 860 || !cur) cur = t; else { lines.push(cur); cur = w; } });
        lines.push(cur);
        if (lines.length <= 4 && lines.every(l => x.measureText(l).width <= 860)) break; fs -= 6;
      }
      const lh = Math.round(fs * 1.04);
      lines.forEach((l, i) => { x.fillStyle = '#161616'; x.fillText(l, 92, 808 - (lines.length - 1 - i) * lh); });
      const fb = 808 - (lines.length - 1) * lh;
      x.font = '400 44px ' + fam; x.fillStyle = '#666'; try { x.letterSpacing = '7px'; } catch (e) {}
      x.fillText(label.toUpperCase(), 92, Math.round(fb - fs * 0.7 - 30));
      return c.toDataURL('image/webp', 0.92);
    }, { fonts, icon: ICON[ic], lang, label, short });
    fs.writeFileSync('/home/user/upvisionnew-web/wordpress/articles-ai/clanok-' + slug + '-' + lang + '.webp', Buffer.from(data.split(',')[1], 'base64'));
  }
  await br.close(); console.log('ok');
})();
