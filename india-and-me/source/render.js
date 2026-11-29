const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const k of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
    await p.goto('file://' + process.cwd() + `/book_${k}.html`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const ov = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
      const R = pg.getBoundingClientRect(); const bad = [];
      pg.querySelectorAll('*').forEach(e => {
        const r = e.getBoundingClientRect();
        if (r.bottom > R.bottom + 1 || r.right > R.right + 1) bad.push(typeof e.className === 'string' ? e.className : (e.className.baseVal || e.tagName));
      });
      return bad.length ? (i + 1) + ':' + [...new Set(bad)].slice(0, 3).join(',') : null;
    }).filter(Boolean));
    console.log(k, 'overflow', JSON.stringify(ov));
    await p.pdf({ path: `book_${k}.pdf`, preferCSSPageSize: true, printBackground: true });
    const pages = await p.$$('.page');
    for (const i of (process.env.SHOTS || '1,4').split(',').map(Number)) {
      if (i > pages.length) continue;
      await pages[i - 1].screenshot({ path: `shot_${k}_${i}.png` });
    }
    console.log(k, 'pages', pages.length);
  }
  await b.close();
})();
