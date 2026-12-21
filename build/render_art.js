// Piešinių peržiūros lapai (8 stulpeliai, 40 patiekalų lape) – rankiniam patikrinimui.
// Paleisti:  node build/render_art.js data/art.json /kelias/lapas   -> /kelias/lapas-1.png, -2.png ...
// Pasirinktinai tik dalis: node build/render_art.js data/art.json out kugelis cepelinai
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const root = path.join(__dirname, '..');
const all = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const pre = process.argv[3];
const only = process.argv.slice(4); const specs = only.length ? Object.fromEntries(only.map(i => [i, all[i]])) : all;
const names = Object.fromEntries(JSON.parse(fs.readFileSync(path.join(root, 'data', 'recipes.json'), 'utf8')).map(r => [r.id, r.name]));
const draw = fs.readFileSync(path.join(root, 'site', 'draw.js'), 'utf8'); const ids = Object.keys(specs);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 900 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  for (let s = 0; s * 40 < ids.length; s++) { const part = ids.slice(s * 40, s * 40 + 40);
    const html = '<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#FBF7F8;font:11px sans-serif}.g{display:grid;grid-template-columns:repeat(8,196px);gap:4px;padding:4px}.c{background:#fff}.c svg{width:196px;height:147px;display:block}.c div{padding:2px 4px;height:28px;overflow:hidden}</style><div class="g" id="g"></div><script>' + draw + '</script><script>var S=' + JSON.stringify(Object.fromEntries(part.map(i => [i, specs[i]]))) + ',N=' + JSON.stringify(names) + ';var h="";for(var k in S){var svg;try{svg=DishArt(k,S[k])}catch(e){svg="<b style=color:red>ERROR "+e.message+"</b>"}h+=\'<div class="c">\'+svg+"<div>"+k+(N[k]?" – "+N[k]:"")+"</div></div>"}document.getElementById("g").innerHTML=h;</script>';
    await p.setContent(html); await p.waitForTimeout(200); await p.screenshot({ path: `${pre}-${s + 1}.png`, fullPage: true }); console.log(`${pre}-${s + 1}.png`); }
  console.log('errors:', JSON.stringify(errs)); await b.close(); })();
