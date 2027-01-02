// 실행: node render.js  → png/01.png … 07.png (1080×1350)
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1400 } });
  await page.goto('file://' + path.join(__dirname, 'slides.html'));
  await page.evaluate(() => document.fonts.ready);
  const slides = await page.$$('.s');
  for (let i = 0; i < slides.length; i++) {
    const [w, h] = await slides[i].evaluate(e => [e.scrollWidth, e.scrollHeight]);
    if (w > 1080 || h > 1350) console.warn('넘침', i + 1, w, h);
    await slides[i].screenshot({ path: path.join(__dirname, 'png', `0${i + 1}.png`) });
  }
  // 한눈에 검수용 미리보기 (인자로 경로를 줄 때만)
  if (process.argv[2]) {
    await page.setViewportSize({ width: 4560, height: 2900 });
    await page.screenshot({ path: process.argv[2] });
  }
  await browser.close();
})();
