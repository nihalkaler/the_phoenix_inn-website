// Our menus (option 3, the printed menu): screenshots at 390 and 1280, plus checks of the motion, keyboard,
// reduced motion and links. Needs the preview server on http://localhost:8765 (out/preview) and, once:
//   npm install && npm install --no-save playwright-core
// Run from qa/:  node shot_menus_c.mjs
import { chromium } from 'playwright-core';
import { readFileSync } from 'node:fs';

const PAGE = 'http://localhost:8765/index.html';
const UPLOAD = new URL('../out/upload/', import.meta.url);
const wait = ms => new Promise(r => setTimeout(r, ms));
const out = [];
const log = (k, v) => { out.push([k, v]); console.log(k.padEnd(34), JSON.stringify(v)); };

const browser = await chromium.launch({ channel: 'chrome' });
async function page(w, h, opts = {}) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, ...opts });
  const pg = await ctx.newPage();
  // the pattern, logo and sprig live in the WordPress media library; serve the local copies instead
  await pg.route('**/wp-content/uploads/2026/12/phoenix-*.png', r =>
    r.fulfill({ status: 200, contentType: 'image/png', body: readFileSync(new URL(r.request().url().split('/').pop(), UPLOAD)) }));
  const errs = []; pg.on('pageerror', e => errs.push(String(e)));
  pg.errs = errs;
  return pg;
}
// on phones a menu sits under its group's tab (Food, Drinks, Christmas): open the tab first
const tapMenu = async (pg, id) => { const l = pg.locator(`.phx-ilink[data-menu="${id}"]`); if (!(await l.isVisible())) await pg.locator(`.phx-ilink[data-menu="${id}"]`).locator('xpath=preceding-sibling::button[contains(@class,"phx-ilabel")]').click(); await l.click(); };
const sheetTop = pg => pg.evaluate(() => Math.round(document.querySelector('.phx-sheet').getBoundingClientRect().top));
const shown = pg => pg.evaluate(() => [...document.querySelectorAll('.phx-m:not([hidden])')].map(m => m.dataset.menu).join());
const toSheet = (pg, extra = 0) => pg.evaluate(x => { const s = document.querySelector('.phx-sheet'); scrollTo({ top: s.getBoundingClientRect().top + scrollY - parseFloat(s.style.getPropertyValue('--toph')) + x, behavior: 'instant' }); }, extra);

for (const [w, h, tag] of [[1280, 800, 'd'], [390, 844, 'm']]) {
  const pg = await page(w, h);
  await pg.goto(PAGE, { waitUntil: 'load' }); await wait(500);
  await toSheet(pg); await wait(300);
  await pg.screenshot({ path: `c-${tag}-main.png` });
  // reading lower down: the list of menus stays under the header
  await toSheet(pg, 1200); await wait(300);
  log(`${w} list of menus while reading`, await pg.evaluate(() => Math.round(document.querySelector('.phx-index').getBoundingClientRect().top)));
  await pg.screenshot({ path: `c-${tag}-reading.png` });
  // the motion really runs: mid-fade, then settled
  await tapMenu(pg, 'wine');
  await wait(60); const mid = await pg.evaluate(() => getComputedStyle(document.querySelector('.phx-mbody')).opacity);
  await wait(450); const end = await pg.evaluate(() => getComputedStyle(document.querySelector('.phx-mbody')).opacity);
  log(`${w} fade opacity 60ms / 510ms`, [Number(mid).toFixed(2), end]);
  log(`${w} after tap: menu, sheet top`, [await shown(pg), await sheetTop(pg)]);
  await pg.screenshot({ path: `c-${tag}-wine.png` });
  // What's on: See the menu
  await pg.evaluate(() => scrollTo({ top: 0, behavior: 'instant' }));
  await pg.click('.phx-daylink[data-open="steak"]'); await wait(1400);
  log(`${w} What's on link: menu, sheet top`, [await shown(pg), await sheetTop(pg), await pg.evaluate(() => location.hash)]);
  await pg.screenshot({ path: `c-${tag}-steak.png` });
  // a Christmas menu
  await tapMenu(pg, 'xmasday'); await wait(600);
  log(`${w} Christmas Day claret`, await pg.evaluate(() => document.querySelector('.phx-sheet').classList.contains('is-xmas')));
  await pg.screenshot({ path: `c-${tag}-xmasday.png` });
  log(`${w} tabs: enabled, visible menus, list height`, await pg.evaluate(() => [[...document.querySelectorAll('.phx-ilabel')].filter(t => !t.disabled).length, [...document.querySelectorAll('.phx-ilink')].filter(a => a.offsetWidth).length, Math.round(document.querySelector('.phx-index').offsetHeight)]));
  log(`${w} sideways overflow`, await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth));
  log(`${w} page errors`, pg.errs);
  await pg.context().close();
}

// arriving on a menu's address lines the sheet up under the header, after the page has loaded
{
  const pg = await page(1280, 800);
  await pg.goto(PAGE + '#phx-menu-cocktails', { waitUntil: 'load' }); await wait(1200);
  log('arrive #phx-menu-cocktails', [await shown(pg), await sheetTop(pg)]);
  await pg.context().close();
}
// reduced motion: no fade, the new menu is there at once
{
  const pg = await page(1280, 800, { reducedMotion: 'reduce' });
  await pg.goto(PAGE, { waitUntil: 'load' }); await wait(400); await toSheet(pg);
  await tapMenu(pg, 'gin'); await wait(20);
  log('reduced motion: menu after 20ms', [await shown(pg), await pg.evaluate(() => getComputedStyle(document.querySelector('.phx-mbody')).opacity)]);
  await pg.context().close();
}
// keyboard on a phone: Tab from the list of menus into the menu; focus never hides under the header and the list
{
  const pg = await page(390, 844, { hasTouch: true, isMobile: true });
  await pg.goto(PAGE, { waitUntil: 'load' }); await wait(400); await toSheet(pg, 2000);
  await pg.focus('.phx-ilink[data-menu="main"]');
  const seen = [];
  for (let i = 0; i < 26; i++) {
    await pg.keyboard.press('Tab'); await wait(900);
    seen.push(await pg.evaluate(() => {
      const a = document.activeElement, r = a.getBoundingClientRect(), idx = document.querySelector('.phx-index').getBoundingClientRect();
      return { el: (a.className || a.tagName) + ':' + a.textContent.trim().slice(0, 18), top: Math.round(r.top), hidden: r.top < idx.bottom - 1 && a.closest('.phx-mbody') !== null };
    }));
  }
  log('keyboard: focus hidden under list', seen.filter(s => s.hidden));
  log('keyboard: order', seen.map(s => s.el).slice(0, 26));
  // phones: tap a course heading to open it
  const before = await pg.evaluate(() => document.querySelectorAll('#phx-menu-main .phx-fold[aria-expanded="true"]').length);
  await pg.evaluate(() => document.querySelectorAll('#phx-menu-main .phx-fold')[2].scrollIntoView({ block: 'center' }));
  await pg.tap('#phx-menu-main .phx-sec:nth-of-type(3) .phx-fold'); await wait(300);
  log('phone: courses open before / after tap', [before, await pg.evaluate(() => document.querySelectorAll('#phx-menu-main .phx-fold[aria-expanded="true"]').length)]);
  await pg.context().close();
}
await browser.close();
