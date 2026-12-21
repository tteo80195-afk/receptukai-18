// Naršyklės testas (Playwright + Chromium): paieška, šaldytuvo atranka, porcijos, gaminimo režimas,
// pirkinių sąrašas, išdėstymas telefono pločiu. Paleisti:  node tests/e2e.js
// Reikia: npm i playwright && npx playwright install chromium   (jei dar neįdiegta)
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { console.log('SKIP: playwright neįdiegtas'); process.exit(0); }
const fs = require('fs'), path = require('path'), http = require('http');
const dist = path.join(__dirname, '..', 'dist', 'skanaus');
if (!fs.existsSync(path.join(dist, 'index.html'))) { console.error('FAIL: nėra dist/skanaus – paleiskite python3 build/export.py'); process.exit(1); }
const srv = http.createServer((q, r) => {
  let u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') u = '/index.html';
  const f = path.join(dist, u); if (!f.startsWith(dist) || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', ({ '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.woff2': 'font/woff2', '.txt': 'text/plain; charset=utf-8', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml' })[path.extname(f)] || 'application/octet-stream'); r.end(fs.readFileSync(f));
}).listen(0);
const base = 'http://localhost:' + srv.address().port + '/';
const fails = [];
function check(cond, msg) { if (!cond) fails.push(msg); else console.log('  ok  ' + msg); }
(async () => {
  const b = await chromium.launch(); const errs = [];
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  p.on('pageerror', e => errs.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto(base); await p.waitForTimeout(400);
  const total = await p.locator('#total').innerText();
  check(+total >= 790, 'meniu turi ~800 receptų (' + total + ')');
  check(await p.locator('#grid .dish').count() > 0, 'pavyzdinis šaldytuvas rodo patiekalų');
  check(await p.locator('#grid .dish svg').count() > 0, 'kortelėse yra piešiniai');
  await p.click('#clearP'); await p.waitForTimeout(100);
  check(/Visas meniu/.test(await p.locator('#res-h').innerText()), 'išvalius šaldytuvą rodomas visas meniu');
  await p.locator('.pc[data-k="kiausiniai"]').first().click(); await p.locator('.pc[data-k="pienas"]').first().click(); await p.waitForTimeout(100);
  const n = await p.locator('#grid .dish').count();
  check(n > 0, 'su kiaušiniais ir pienu randama patiekalų (' + n + ')');
  await p.fill('#q', 'kugelis'); await p.waitForTimeout(300);
  await p.click('#clearP'); await p.waitForTimeout(100);
  check(await p.locator('.dish[data-id="kugelis"]').count() === 1, 'paieška pagal pavadinimą randa kugelį');
  await p.goto(base + '#kugelis'); await p.waitForTimeout(300);
  check(await p.locator('#r-title').innerText() === 'Kugelis', 'recepto puslapis atsidaro pagal nuorodą');
  const before = await p.locator('#inglist li').first().innerText();
  await p.click('[data-act=pplus]'); await p.click('[data-act=pplus]');
  const after = await p.locator('#inglist li').first().innerText();
  check(before !== after, 'porcijų keitiklis perskaičiuoja kiekius (' + before + ' → ' + after + ')');
  await p.click('[data-act=cook]'); await p.waitForTimeout(100);
  check(await p.locator('#cook').count() === 1, 'gaminimo režimas atsidaro');
  await p.click('[data-c=next]');
  check(/^2/.test(await p.locator('#cook .num').innerText()), 'gaminimo režime pereinama į kitą žingsnį');
  await p.click('[data-c=x]');
  await p.goto(base + '#pirkiniai'); await p.waitForTimeout(200);
  await p.fill('#shopIn', 'Citrina'); await p.press('#shopIn', 'Enter');
  check(await p.locator('#shopCount').innerText() !== '0', 'į pirkinių sąrašą pridedamas produktas');
  // patikrinimo būsena
  await p.goto(base + '#mesainis'); await p.waitForTimeout(200);
  check(/Sulygintas su 3 šaltiniais/.test(await p.locator('#r-status').innerText()), 'sulyginto recepto būsena rodoma');
  const unv = await p.evaluate(() => MENU.recipes.find(r => !r.src.length).id);
  await p.goto(base + '#' + unv); await p.waitForTimeout(200);
  check(/Nesulygintas su šaltiniais/.test(await p.locator('#r-status').innerText()), 'nesulygintas receptas nevadinamas sulygintu');
  // sauga
  await p.goto(base + '#keptas-kalakutas'); await p.waitForTimeout(200);
  const safe = await p.locator('.safety').innerText();
  check(/75 °C/.test(safe) && /Paukštiena/.test(safe), 'paukštienos recepte rodoma vidinė temperatūra');
  await p.goto(base + '#tiramisu'); await p.waitForTimeout(200);
  check(/Žali ar mažai apdoroti kiaušiniai/.test(await p.locator('.safety').innerText()), 'tiramisu – įspėjimas dėl žalių kiaušinių');
  check(/Pienas/.test(await p.locator('.algs').innerText()), 'recepte rodomi alergenai');
  await p.goto(base + '#keptas-kalakutas'); await p.waitForTimeout(200);
  await p.click('[data-act=cook]'); await p.waitForTimeout(100);
  let seen = false;
  for (let i = 0; i < 12 && !seen; i++) { seen = await p.locator('#cook .cook-safe').count() > 0; if (!seen) await p.click('[data-c=next]').catch(() => {}); }
  check(seen, 'gaminimo režime primenama vidinė temperatūra');
  await p.keyboard.press('Escape');
  // alergenų filtras
  await p.goto(base); await p.waitForTimeout(200);
  if (await p.locator('#clearP').isVisible()) await p.click('#clearP');
  await p.fill('#q', 'kugelis'); await p.waitForTimeout(300);
  check(await p.locator('.dish[data-id="kugelis"]').count() === 1, 'kugelis rodomas be alergenų filtro');
  await p.click('#f-alg'); await p.click('[data-al="pienas"]'); await p.waitForTimeout(150);
  check(await p.locator('.dish[data-id="kugelis"]').count() === 0, 'alergenų filtras „Pienas“ paslepia kugelį');
  check(JSON.parse(await p.evaluate(() => localStorage.getItem('skanaus.allergy'))).includes('pienas'), 'alergenų pasirinkimas išsaugomas');
  await p.click('[data-al="pienas"]'); await p.fill('#q', ''); await p.waitForTimeout(200);
  // paieška be lietuviškų raidžių, su linksniais ir klaidomis
  await p.goto(base); await p.waitForTimeout(200);
  if (await p.locator('#clearP').isVisible()) await p.click('#clearP');
  const search = async q => { await p.fill('#q', q); await p.waitForTimeout(250); return p.locator('#grid .dish').evaluateAll(a => a.map(x => x.dataset.id)); };
  check((await search('cepelinu'))[0] === 'cepelinai', 'paieška „cepelinu“ randa cepelinus pirmus');
  check((await search('saltibarsciai'))[0] === 'saltibarsciai', 'paieška be lietuviškų raidžių („saltibarsciai“)');
  check((await search('kgelis')).includes('kugelis') && await p.locator('#qhint').isVisible(), 'paieška su rašybos klaida („kgelis“) ir užuomina');
  const mol = await search('moliugai');
  check(mol.length > 3 && mol.includes('moliugu-sriuba'), 'paieška pagal ingredientą („moliugai“: ' + mol.length + ')');
  await search('');
  // sezonas
  const sc = p.locator('#season [data-ing]').first();
  if (await sc.count()) {
    const k = await sc.getAttribute('data-ing'); await sc.click(); await p.waitForTimeout(150);
    const ok = await p.evaluate(k => [...document.querySelectorAll('#grid .dish')].every(d => MENU.recipes.find(r => r.id === d.dataset.id).need.some(n => n[0] === k || (n[2] || []).includes(k))), k);
    check(ok && await p.locator('.pfilter').count() === 1, 'sezoninio produkto mygtukas rodo patiekalus su ' + k);
    await p.click('[data-clearing]'); await p.waitForTimeout(100);
  } else check(false, 'sezoninių produktų juosta rodoma');
  await p.click('#f-season'); await p.waitForTimeout(120);
  check(await p.locator('#grid .dish').count() > 0, 'filtras „Sezoniniai“ rodo patiekalų'); await p.click('#f-season');
  // sunaudok pirma
  for (const k of ['vistienos-krutinele', 'svogunai', 'grietine', 'bulves']) await p.locator('.pc[data-k="' + k + '"]').first().click();
  await p.waitForTimeout(150);
  check(await p.locator('#firstBox [data-first="vistienos-krutinele"]').count() === 1, 'greitai gendantis produktas pasiūlomas sunaudoti pirma');
  await p.click('#firstBox [data-first="vistienos-krutinele"]'); await p.waitForTimeout(150);
  check(/Sunaudosite/.test(await p.locator('#grid .dish').first().innerText()), 'patiekalai su „sunaudok pirma“ produktu rodomi viršuje');
  // savaitės planas ir bendras pirkinių sąrašas
  await p.goto(base + '#planas'); await p.waitForTimeout(200);
  await p.click('[data-act=plan]'); await p.waitForTimeout(250);
  const days = await p.locator('.day').count();
  check(days === 5, 'sudaromas 5 dienų planas (' + days + ')');
  const ids = await p.locator('.day a.nm').evaluateAll(a => a.map(x => x.getAttribute('href')));
  check(new Set(ids).size === ids.length, 'plane patiekalai nesikartoja');
  check(/vist/i.test(ids[0] + ids[1]), 'greitai gendantis produktas (vištiena) sunaudojamas pirmomis dienomis');
  await p.click('[data-plock="1"]'); const locked = ids[1];
  await p.click('[data-pswap="0"]'); await p.waitForTimeout(100);
  const ids2 = await p.locator('.day a.nm').evaluateAll(a => a.map(x => x.getAttribute('href')));
  check(ids2[0] !== ids[0] && ids2[1] === locked, 'dieną galima pakeisti, užrakinta išlieka');
  await p.click('[data-act=plan]'); await p.waitForTimeout(150);
  check((await p.locator('.day a.nm').evaluateAll(a => a.map(x => x.getAttribute('href'))))[1] === locked, 'sudarant iš naujo užrakinta diena nekinta');
  const before2 = +(await p.locator('#shopCount').innerText());
  if (await p.locator('[data-act=planshop]').count()) {
    await p.click('[data-act=planshop]'); await p.waitForTimeout(100);
    check(+(await p.locator('#shopCount').innerText()) > before2, 'bendras plano pirkinių sąrašas įdedamas į pirkinius');
  } else check(true, 'planui nieko pirkti nereikia');
  await p.reload(); await p.waitForTimeout(300);
  check(await p.locator('.day').count() === 5, 'planas išsaugomas perkrovus puslapį');
  // senos versijos vartotojo duomenys turi išlikti (raktai ir formatas nekeičiami)
  const ctx2 = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const old = await ctx2.newPage(); old.on('pageerror', e => errs.push(e.message));
  await old.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await old.goto(base + 'SKAITYK.txt');
  const OLD = { fridge: ['bulves', 'morkos', 'neegzistuoja'], fav: ['kugelis', 'cepelinai'], staples: false,
    shop: [{ k: 'citrinos', t: 'Citrinos', from: 'Kugelis', done: false }, { k: '', t: 'Duona', from: '', done: true }], 'chk.kugelis': [0, 2] };
  await old.evaluate(o => { for (const k in o) localStorage.setItem('skanaus.' + k, JSON.stringify(o[k])) }, OLD);
  await old.goto(base); await old.waitForTimeout(400);
  const tags = await old.locator('#mine .tag').allInnerTexts();
  check(tags.length === 2 && tags.some(t => /Bulvės/.test(t)), 'seni šaldytuvo produktai rodomi (' + tags.length + ')');
  check(await old.locator('#favCount').innerText() === '2', 'seni mėgstami rodomi');
  check(await old.locator('#shopCount').innerText() === '1', 'senas pirkinių sąrašas rodomas');
  check(!(await old.locator('#staples').isChecked()), 'senas bazinių atsargų nustatymas išlieka');
  await old.goto(base + '#kugelis'); await old.waitForTimeout(200);
  check(await old.locator('#inglist input:checked').count() === 2, 'seni pažymėti ingredientai išlieka');
  await old.reload(); await old.waitForTimeout(300);
  const kept = await old.evaluate(() => ({ fridge: localStorage.getItem('skanaus.fridge'), fav: localStorage.getItem('skanaus.fav'),
    shop: localStorage.getItem('skanaus.shop'), staples: localStorage.getItem('skanaus.staples') }));
  check(JSON.parse(kept.fav).length === 2 && JSON.parse(kept.shop).length === 2 && kept.staples === "false" && JSON.parse(kept.fridge).includes('bulves'),
    'po naujos versijos įkėlimo seni duomenys nepradingsta');
  await ctx2.close();
  const m = await b.newPage({ viewport: { width: 400, height: 860 } });
  await m.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await m.goto(base); await m.waitForTimeout(300);
  const ov = await m.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  check(ov <= 0, 'telefono pločiu nėra horizontalaus slinkimo');
  check(await m.locator('#tabbar').isVisible(), 'telefone rodoma apatinė navigacija');
  await m.click('#tabbar [data-tab=planas]'); await m.waitForTimeout(200);
  check(await m.locator('.plan h1').count() === 1, 'apatinė navigacija atidaro savaitės planą');
  for (const h of ['#planas', '#pirkiniai', '#kugelis']) {
    await m.goto(base + h); await m.waitForTimeout(200);
    const o2 = await m.evaluate(() => { const s = document.getElementById('sheet'); return Math.max(document.documentElement.scrollWidth - document.documentElement.clientWidth, s.scrollWidth - s.clientWidth) });
    check(o2 <= 0, 'telefono pločiu be horizontalaus slinkimo: ' + h);
  }
  check(errs.length === 0, 'nėra JS klaidų ' + (errs.length ? JSON.stringify(errs) : ''));
  await b.close(); srv.close();
  if (fails.length) { console.error('FAIL:\n' + fails.join('\n')); process.exit(1); }
  console.log('OK: naršyklės testai praėjo');
})().catch(e => { console.error('FAIL', e); srv.close(); process.exit(1); });
