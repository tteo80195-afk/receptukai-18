# Skanaus! – „Kas šaldytuve?“

Lietuviška receptų svetainė: pažymite, ką turite šaldytuve, ir matote, kuriuos iš 797 patiekalų (daugiausia Europos virtuvės) galite pagaminti. Prie kiekvieno patiekalo parašyta, ko trūksta ir kuo tai pakeisti (pvz., grietinė → graikiškas jogurtas). Patiekalai iliustruoti generuojamais SVG piešiniais.

- Gyva versija (Claude artefaktas, privati savininkui): https://claude.ai/artifact/GBeqTEdanEW8uQZspXVvMr
- Perdavimo dokumentas (architektūra, duomenų schema, žinomos klaidos, kas nebaigta): [docs/PERDAVIMAS.md](docs/PERDAVIMAS.md)

## Struktūra

```
data/            šaltiniai: receptai, produktai, skyriai, piešinių specifikacijos (JSON)
site/            svetainė, kaip ji publikuojama artefakte
  index.html     visa programa (HTML + CSS + JS), be <html>/<head> apvalkalo
  draw.js        piešinių generatorius (window.DishArt)
  recipes.js     SUGENERUOTAS iš data/ (window.MENU)
dist/skanaus/    SUGENERUOTA savarankiška statinė svetainė hostingui
build/           surinkimo, patikros ir eksporto skriptai
tests/           duomenų, piešinių ir naršyklės testai
docs/            perdavimo dokumentas ir darbo instrukcijos (briefs)
```

## Reikalavimai

- Python 3.9+ (tik standartinė biblioteka)
- Node.js 18+ (piešinių testui)
- Naršyklės testui: Playwright su Chromium (`npm i playwright && npx playwright install chromium`). Jei Playwright neįdiegtas, `tests/e2e.js` praleidžiamas.

## Surinkimas

```bash
make all
```

Tas pats atskirais žingsniais:

```bash
python3 build/validate.py
```

```bash
python3 build/build.py
```

```bash
python3 build/export.py
```

- `validate.py` tikrina visus receptus, produktų žymes ir piešinių specifikacijas.
- `build.py` iš `data/*.json` sugeneruoja `site/recipes.js`.
- `export.py` sukuria `dist/skanaus/` (pilnas HTML dokumentas + `recipes.js` + `draw.js` + `SKAITYK.txt`); su `--zip` dar ir `dist/skanaus-svetaine.zip`.

Pakeitę ką nors `data/` ar `site/`, visada paleiskite `make all` ir užfiksuokite (commit) sugeneruotus `site/recipes.js` ir `dist/skanaus/`.

## Paleidimas

Vietoje: atsidarykite `dist/skanaus/index.html` naršyklėje arba paleiskite serverį:

```bash
python3 -m http.server 8000 --directory dist/skanaus
```

ir eikite į http://localhost:8000.

Hostingas: `dist/skanaus/` aplanką galima įkelti į Netlify Drop, GitHub Pages, Cloudflare Pages ar bet kurį statinį hostingą.

Claude artefaktas: publikuojamas `site/index.html` su failais `recipes.js` ir `draw.js` (žr. docs/PERDAVIMAS.md, skyrių „Publikavimas“).

## Testai

```bash
make test
```

- `tests/test_data.py`: duomenų patikra, `site/recipes.js` atitinka `data/`, eksportas.
- `tests/test_art.js`: kiekvienam receptui sugeneruojamas SVG be klaidų ir deterministiškai.
- `tests/e2e.js`: naršyklėje tikrinama paieška, šaldytuvo atranka, porcijos, gaminimo režimas, pirkinių sąrašas ir išdėstymas 400 px pločiu.

## Piešinių peržiūra

```bash
node build/render_art.js data/art.json /tmp/lapas
```

Sukuria PNG lapus po 40 patiekalų rankiniam patikrinimui (reikia Playwright).
