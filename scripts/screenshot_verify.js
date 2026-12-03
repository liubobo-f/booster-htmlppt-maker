// 截图验证课件页：检查裂图/文字，输出截图到 <输出目录>。
// 用法：
//   node screenshot_verify.js <html绝对路径或file://URL> [输出目录] [页索引，逗号分隔，如 0,5,8]
// 默认截第 0 页（封面）。
// 说明：翻页函数 goTo 在 IIFE 闭包内非全局，翻页用 page.keyboard.press('ArrowRight') 模拟。
import pw from 'file:///C:/Users/15227/.workbuddy/binaries/node/workspace/node_modules/playwright-core/index.js';
const { chromium } = pw;

const html = process.argv[2];
const outDir = process.argv[3] || 'C:/Users/15227/AppData/Local/Temp/shots';
const pageIdxs = (process.argv[4] || '0').split(',').map(Number);

import fs from 'node:fs';
fs.mkdirSync(outDir, { recursive: true });

const browser = await chromium.launch({
  executablePath: 'C:/Users/15227/.agent-browser/browsers/chrome-153.0.8010.52/chrome.exe',
  args: ['--no-sandbox']
});
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const failed = [];
page.on('requestfailed', r => failed.push(r.url()));

await page.goto(html, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(400);

const current = await page.evaluate(() => {
  return Array.from(document.querySelectorAll('.slide')).findIndex(s => s.classList.contains('active'));
});
let idx = current; // 从当前激活页开始

for (const target of pageIdxs) {
  while (idx < target) { await page.keyboard.press('ArrowRight'); idx++; }
  while (idx > target) { await page.keyboard.press('ArrowLeft'); idx--; }
  await page.waitForTimeout(400);
  await page.screenshot({ path: `${outDir}/p${target}.png` });
  console.log(`已截第 ${target} 页 -> ${outDir}/p${target}.png`);
}

const broken = await page.evaluate(() =>
  Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).length
);
console.log('图片加载失败数:', broken);
console.log('requestfailed 数:', failed.length);
if (failed.length) console.log('failed urls:', failed.slice(0, 5));

await browser.close();
