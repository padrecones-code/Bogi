// Reads price_cache/queue.jsonl ({key,site,url}) and saves each public page once, one at a time, at least 60 s after the previous one ended.
// A site that refuses or challenges the visitor (202, 403, 429, captcha) is not visited again. Every visit is logged in price_cache/log.csv.
const {chromium} = require('playwright'), fs = require('fs'), D = __dirname + '/price_cache/';
const GAP = 60000, END = Date.now() + (+process.argv[2] || 110) * 60000, sleep = ms => new Promise(r => setTimeout(r, ms));
const read = f => fs.existsSync(D + f) ? fs.readFileSync(D + f, 'utf8') : '';
(async () => {
  const lock = D + 'lock'; fs.writeFileSync(lock, String(process.pid), {flag: 'wx'}); process.on('exit', () => fs.rmSync(lock, {force: true}));
  for (const s of ['SIGTERM', 'SIGINT']) process.on(s, () => process.exit(1));
  const b = await chromium.launch();
  while (Date.now() < END) {
    const stop = new Set(read('refused.txt').split('\n').filter(Boolean));
    const j = read('queue.jsonl').split('\n').filter(Boolean).map(x => JSON.parse(x)).find(x => !fs.existsSync(D + x.key + '.json') && !stop.has(x.site));
    if (!j) { if (fs.existsSync(D + 'finish')) break; await sleep(3000); continue; }
    const wait = +(read('last_end.txt') || 0) + GAP - Date.now(); if (wait > 0) await sleep(wait + 500);
    const t0 = new Date(), out = {...j, started: t0.toISOString()}, p = await b.newPage({viewport: {width: 1300, height: 1800}, locale: j.locale || 'en-GB'});
    try {
      const r = await p.goto(j.url, {timeout: 45000, waitUntil: 'domcontentloaded'}); out.status = r.status();
      if (j.site == 'ita') { for (let i = 0; i < 40; i++) { await sleep(2000); if (!/Still checking|Finding|Searching/i.test(await p.innerText('body')) && i > 4) break; } }
      else { await sleep(3500); for (let y = 0; y < 5; y++) { await p.mouse.wheel(0, 1800); await sleep(500); } }
      out.final = p.url(); out.title = await p.title(); out.text = await p.innerText('body');
      if (j.html !== false) out.html = await p.content();
    } catch (e) { out.error = e.message.slice(0, 200); try { out.text = await p.innerText('body') } catch (_) {} }
    await p.close();
    const refused = [202, 403, 429].includes(out.status) || /[?&]chal_t=/.test(out.final || "") || /captcha|are you a (human|robot|person)|access denied|unusual traffic/i.test((out.title || '') + (out.final || '') + ((out.text || '').length < 1500 ? out.text || '' : ''));
    if (refused) { out.refused = true; fs.appendFileSync(D + 'refused.txt', j.site + '\n'); }
    fs.writeFileSync(D + j.key + '.json', JSON.stringify(out));
    fs.writeFileSync(D + 'last_end.txt', String(Date.now()));
    fs.appendFileSync(D + 'log.csv', [out.started, new Date().toISOString(), j.site, j.key, out.status || '', refused ? 'REFUSED' : out.error ? 'error' : 'ok', (out.text || '').length].join(',') + '\n');
  }
  await b.close(); console.log('fetcher ended', new Date().toISOString());
})().catch(e => { console.log('ERR', e.message); process.exit(1); });
