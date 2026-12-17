const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(process.argv[2]));
  console.log('보고서 탭 폭', await p.evaluate(() => document.documentElement.scrollWidth));
  await p.evaluate(() => showTab('questions'));
  console.log('질문지 탭 폭', await p.evaluate(() => document.documentElement.scrollWidth));
  await b.close();
})();
