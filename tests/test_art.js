// Piešinių generatoriaus testas: kiekvienam receptui sugeneruojamas SVG be klaidų, deterministiškai.
// Paleisti:  node tests/test_art.js
const fs = require('fs'), path = require('path'), vm = require('vm');
const root = path.join(__dirname, '..');
const ctx = { window: {}, Math, JSON, String, Number, Array, Object, parseInt, parseFloat, isNaN };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(root, 'site', 'draw.js'), 'utf8'), ctx);
const draw = ctx.window.DishArt;
if (typeof draw !== 'function') { console.error('FAIL: window.DishArt nerastas'); process.exit(1); }
const art = JSON.parse(fs.readFileSync(path.join(root, 'data', 'art.json'), 'utf8'));
let bad = [];
for (const [id, spec] of Object.entries(art)) {
  try {
    const a = draw(id, spec), b = draw(id, spec);
    if (!a.startsWith('<svg') || !a.endsWith('</svg>')) bad.push(id + ': ne SVG');
    else if (a !== b) bad.push(id + ': nedeterministiškas');
    else if (/NaN|undefined/.test(a)) bad.push(id + ': NaN/undefined SVG kode');
    else if (a.length < 500) bad.push(id + ': per trumpas SVG');
  } catch (e) { bad.push(id + ': ' + e.message); }
}
if (bad.length) { console.error('FAIL (' + bad.length + ')\n' + bad.slice(0, 30).join('\n')); process.exit(1); }
console.log('OK: ' + Object.keys(art).length + ' piešinių sugeneruota be klaidų');
