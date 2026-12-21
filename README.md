# Skanaus! – „Kas šaldytuve?“

Lietuviška receptų svetainė: pažymite, ką turite šaldytuve, ir matote, kuriuos iš 859 patiekalų (daugiausia Europos virtuvės) galite pagaminti. Prie kiekvieno patiekalo parašyta, ko trūksta ir kuo tai pakeisti (pvz., grietinė → graikiškas jogurtas). Patiekalai iliustruoti generuojamais SVG piešiniais.

Taip pat: recepto patikrinimo būsena (541 sulyginti su ≥2 šaltiniais), maisto saugos langelis (vidinės temperatūros, žali kiaušiniai, pupelės, konservavimas), 14 ES alergenų žymės ir filtras, savaitės planas iš šaldytuvo produktų (ne daugiau kaip 2 dienos iš tos pačios virtuvės ir skyriaus) su bendru pirkinių sąrašu, „Sunaudok pirma“, sezoniniai Lietuvos produktai, paieška be lietuviškų raidžių. Telefone – apatinė navigacija; statinė versija veikia ir be interneto.

- Gyva versija (Claude artefaktas, privati savininkui): https://claude.ai/artifact/GBeqTEdanEW8uQZspXVvMr
- Perdavimo dokumentas (architektūra, duomenų schema, žinomos klaidos, kas nebaigta): [docs/PERDAVIMAS.md](docs/PERDAVIMAS.md)
- Darbų planas ir eiga: [docs/PLANAS.md](docs/PLANAS.md); automatinės patikros ataskaita: [docs/AUDITAS.md](docs/AUDITAS.md); sulyginimas su šaltiniais: [docs/SULYGINIMAS.md](docs/SULYGINIMAS.md)

## Struktūra

```
data/            šaltiniai: receptai, produktai, skyriai, piešinių specifikacijos, alergenai, sauga,
                 sezonai, produktų galiojimas, automatinės patikros rezultatai (JSON)
site/            svetainė
  index.html     visa programa (HTML + CSS + JS), be <html>/<head> apvalkalo
  draw.js        piešinių generatorius (window.DishArt)
  recipes.js     SUGENERUOTAS iš data/ (window.MENU): sąrašui, paieškai, planui reikalingi duomenys
  details.js     SUGENERUOTAS iš data/ (window.MENU_DETAILS): receptų tekstas, kraunamas fone
  fonts/         Abril Fatface ir Onest (SIL OFL), kad nereikėtų Google Fonts
  icon.svg       piktograma (statinei versijai)
dist/skanaus/    SUGENERUOTA savarankiška statinė svetainė hostingui
build/           surinkimo, patikros ir eksporto skriptai
tests/           duomenų, piešinių ir naršyklės testai
docs/            perdavimo dokumentas ir darbo instrukcijos (briefs)
```

## Reikalavimai

- Python 3.9+ (tik standartinė biblioteka)
- Node.js 18+ (piešinių testui)
- Naršyklės testui: Playwright su Chromium (`npm i playwright && npx playwright install chromium`). Jei Playwright neįdiegtas, `tests/e2e.js` praleidžiamas.
- Prieinamumo patikrai: `npm i` (axe-core iš package.json). Be jo ši testų dalis praleidžiama.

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
- `build.py` iš `data/*.json` sugeneruoja `site/recipes.js` ir `site/details.js` (alergenus ir saugos įspėjimus apskaičiuoja `enrich.py`).
- `export.py` sukuria `dist/skanaus/` (pilnas HTML dokumentas, duomenys, šriftai, `manifest.webmanifest`, `sw.js` darbui be interneto, `SKAITYK.txt`); su `--zip` dar ir `dist/skanaus-svetaine.zip`.
- `make audit` (`build/audit.py --write`) – automatinė receptų patikra: `docs/AUDITAS.md`, `docs/SULYGINIMAS.md`, `data/audit.json`.
- `build/add_recipes.py` – prideda naujus, jau sulygintus receptus su piešiniais ir produktais (`docs/briefs/NEW_BRIEF.md`).
- `build/apply.py` – pritaiko sulyginimo su šaltiniais ar redaktorių pataisų rezultatus (`docs/briefs/VERIFY_BRIEF.md`).

Pakeitę ką nors `data/` ar `site/`, visada paleiskite `make all` ir užfiksuokite (commit) sugeneruotus `site/recipes.js` ir `dist/skanaus/`.

## Paleidimas

Vietoje: atsidarykite `dist/skanaus/index.html` naršyklėje arba paleiskite serverį:

```bash
python3 -m http.server 8000 --directory dist/skanaus
```

ir eikite į http://localhost:8000.

Hostingas: `dist/skanaus/` aplanką galima įkelti į Netlify Drop, GitHub Pages, Cloudflare Pages ar bet kurį statinį hostingą.

Claude artefaktas: publikuojami `dist/skanaus/` failai (žr. docs/PERDAVIMAS.md, skyrių „Publikavimas“).

## Testai

```bash
make test
```

- `tests/test_data.py`: duomenų patikra, `site/recipes.js` ir `details.js` atitinka `data/`, eksportas.
- `tests/test_audit.py`: automatinė patikra pagauna sąmoningai blogus receptus; tikruose duomenyse nėra kritinių radinių.
- `tests/test_safety.py`: alergenų ir saugos įspėjimų priskyrimas.
- `tests/test_art.js`: kiekvienam receptui sugeneruojamas SVG be klaidų ir deterministiškai.
- `tests/e2e.js` (~80 patikrinimų): paieška (be lietuviškų raidžių, linksniai, klaidos), šaldytuvo atranka, patikrinimo būsena, sauga, alergenų filtras, „Sunaudok pirma“, sezonas, savaitės planas ir bendras pirkinių sąrašas, porcijos, gaminimo režimas, seno formato vartotojo duomenų išlikimas, darbas be interneto, užsikrovimo greitis, prieinamumas (axe-core, šviesus ir tamsus režimas), telefono plotis.

## Piešinių peržiūra

```bash
node build/render_art.js data/art.json /tmp/lapas
```

Sukuria PNG lapus po 40 patiekalų rankiniam patikrinimui (reikia Playwright).
