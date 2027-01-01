// 실행: node .claude/skills/news-carousel/render.js <slides.html> [출력폴더]
// 슬라이드(.s)마다 1080×1350 PNG 한 장과 전체를 모은 preview.png를 만든다.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const src = path.resolve(process.argv[2]);
  const out = path.resolve(process.argv[3] || path.join(path.dirname(src), 'png'));
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1400 } });
  page.on('requestfailed', r => { console.warn('파일 없음:', r.url()); process.exitCode = 1; });
  await page.goto('file://' + src);
  await page.evaluate(() => document.fonts.ready);
  const slides = await page.$$('.s');
  for (let i = 0; i < slides.length; i++) {
    // 카드 밖으로 나가거나 서로 겹치는 글자를 찾는다
    const bad = await slides[i].evaluate(s => {
      const box = s.getBoundingClientRect();
      const msgs = [];
      const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
      while (walker.nextNode()) {
        const n = walker.currentNode;
        if (!n.data.trim()) continue;
        const r = document.createRange();
        r.selectNodeContents(n);
        const b = r.getBoundingClientRect();
        if (b.left < box.left + 40 || b.right > box.right - 40 || b.bottom > box.bottom - 30) msgs.push('여백 침범: ' + n.data.trim().slice(0, 20));
      }
      const kids = [...s.children].filter(k => getComputedStyle(k).position !== 'absolute').map(k => [k, k.getBoundingClientRect()]);
      for (let a = 1; a < kids.length; a++) {
        const [p, c] = [kids[a - 1], kids[a]];
        if (c[1].top < p[1].bottom - 1 && c[1].left < p[1].right - 1) msgs.push('겹침: ' + c[0].textContent.trim().slice(0, 20));
      }
      return msgs;
    });
    for (const m of bad) { console.warn(`${i + 1}번 카드 ${m}`); process.exitCode = 1; }
    await slides[i].screenshot({ path: path.join(out, String(i + 1).padStart(2, '0') + '.png') });
  }
  const cols = Math.min(slides.length, 4);
  await page.setViewportSize({ width: cols * 1120 + 40, height: Math.ceil(slides.length / cols) * 1390 + 40 });
  await page.screenshot({ path: path.join(out, 'preview.png') });
  await browser.close();
  console.log(`${slides.length}장 완료: ${out}`);
})();
