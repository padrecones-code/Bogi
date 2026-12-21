// Usage: node fa_fetch.js pairs.txt [concurrency]
// pairs.txt lines: ORIG_ICAO DEST_ICAO TAG   -> saves fa_cache/TAG.html (TAG = ORIGIATA-DESTIATA)
const { chromium } = require('playwright');
const fs = require('fs');
const pairs = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map(l => l.trim().split(/\s+/)).filter(p=>p.length===3);
const N = parseInt(process.argv[3] || '3');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({userAgent:'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'});
  await ctx.route('**/*', r => ['image','font','media'].includes(r.request().resourceType()) ? r.abort() : r.continue());
  let i = 0;
  async function worker() {
    const p = await ctx.newPage();
    while (i < pairs.length) {
      const [o, d, tag] = pairs[i++];
      const f = `fa_cache/${tag}.html`;
      if (fs.existsSync(f)) continue;
      for (let attempt = 0; attempt < 2; attempt++) {
        try {
          await p.goto(`https://www.flightaware.com/live/findflight?origin=${o}&destination=${d}`, {timeout: 45000, waitUntil: 'domcontentloaded'});
          await p.waitForFunction(() => document.querySelector('#Results tbody tr') || /no (flights|results)|could not find|No flights/i.test(document.body.innerText) || document.querySelector('#ffinder-content'), {timeout: 30000}).catch(()=>{});
          await p.waitForTimeout(1500);
          const html = await p.content();
          fs.writeFileSync(f, `<!-- fetched ${new Date().toISOString()} ${o}->${d} -->\n` + html);
          console.log('ok', tag, html.length);
          break;
        } catch (e) { console.log('err', tag, e.message.slice(0,80)); await p.waitForTimeout(3000); }
      }
      await p.waitForTimeout(800);
    }
  }
  await Promise.all(Array.from({length: N}, worker));
  await b.close();
})();
