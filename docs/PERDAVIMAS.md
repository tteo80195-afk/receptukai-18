# Perdavimas: „Kas šaldytuve?“

Būsena 2026-12-21. Dokumentas skirtas kitai Claude Code sesijai ar žmogui, kuris tęs projektą.

## 1. Kas tai

Lietuviška receptų svetainė. Vartotojas pažymi turimus produktus, ir svetainė rodo patiekalus, kuriems jis turi bent 2 produktus ir netrūksta nė vieno pagrindinio (core) produkto. Prie patiekalo rodoma, kokių nebūtinų produktų trūksta ir kuo galima pakeisti. Iš viso 797 patiekalai 13 skyrių, ~85 % Europos virtuvė.

Gyva versija: https://claude.ai/artifact/GBeqTEdanEW8uQZspXVvMr. Artefaktas privatus savininkui, dalijamasi per „Share“ meniu. Paskutinė publikuota versija: 1796027553-63c5.

Funkcijos:
- šaldytuvo produktų pasirinkimas (≈230 produktų, paieška), „bazinės atsargos“ (druska, pipirai, cukrus, aliejus, miltai, actas, kepimo milteliai) laikomos turimomis, galima išjungti;
- atranka ir rikiavimas (tinkamiausi / greičiausi / lengviausi / A–Ž), filtrai (netrūksta nieko, iki 30 min, vegetariški, lengvi), skyriai, paieška pagal pavadinimą;
- recepto puslapis: „Jūsų produktai šiam patiekalui“ (turite / pakeisite / būtina / nebūtina), ingredientai su varnelėmis, porcijų keitiklis, žingsniai, patarimas, šaltiniai;
- gaminimo režimas žingsnis po žingsnio su laikmačiais (atpažįsta „35–40 min.“, „1,5 val.“) ir Wake Lock;
- pirkinių sąrašas: trūkstami produktai iš recepto, savi įrašai, kopijavimas, nupirktų perkėlimas į šaldytuvą;
- mėgstami;
- sinchronizacija tarp įrenginių per Claude artefakto `db` galimybę (žr. 4 skyrių), kitaip naršyklės `localStorage`.

## 2. Architektūra

Visa programa yra statinė, be serverio ir be priklausomybių (išskyrus Google Fonts šriftus).

- **site/index.html**: viena programa (CSS + JS, ~625 eilutės). Rašyta Claude artefakto formatu: be `<!doctype>`, `<html>`, `<head>`, `<body>`, nes artefaktas apgaubia pats. `build/export.py` apgaubia ją pilnu dokumentu `dist/skanaus/index.html`.
  - Spalvos ir šriftai – CSS kintamieji `:root` (šviesus ir tamsus režimas per `prefers-color-scheme` ir `[data-theme]`).
  - JS sekcijos (komentarai `/* ---------- ... ---------- */`): produktų skydelis, atranka (`evaluate`, `filtered`), kortelės, sinchronizacija (`sync`), pirkinių sąrašas, porcijos (`scaleLine`), gaminimo režimas (`openCook`, `stepTimes`), recepto lapas (`renderRecipe`), maršrutizavimas per `location.hash` (`#<recepto-id>`, `#pirkiniai`).
- **site/draw.js**: piešinių generatorius `window.DishArt(id, spec)` → SVG eilutė. Ploni juodi kontūrai, maisto spalvos šiek tiek pastumtos („riso“ efektas). Atsitiktinumas sėklinamas pagal recepto id, todėl piešinys visada vienodas. Indai, faktūros, gabaliukai ir papuošimai aprašyti 5 skyriuje.
- **site/recipes.js**: sugeneruotas `window.MENU = {cats, recipes, products, verified}`. Nekeiskite rankomis, keiskite `data/` ir paleiskite `make build`.
- **build/**: `validate.py` (patikra), `build.py` (data → recipes.js), `export.py` (→ dist/), `render_art.js` (piešinių peržiūros lapai).

Atrankos algoritmas (`evaluate` index.html):
1. `owned(k)` = produktas pažymėtas arba (įjungtos bazinės atsargos ir produktas bazinis).
2. Kiekvienam `need` elementui: turimas → gerai; neturimas, bet turimas pakaitalas iš `alt` → „pakeisite“; neturimas core → patiekalas atmetamas; neturimas nebūtinas → „trūksta (nebūtina)“.
3. Rodoma, jei vartotojo pažymėtų nebazinių produktų (arba jų pakaitalų) ≥ 2.
4. Rikiuojama: mažiausiai trūkstamų, didžiausia turimų dalis, daugiausia turimų, mažiausiai pakeitimų, trumpiausias laikas.

## 3. Duomenų schema

### data/recipes.json – receptų sąrašas
| laukas | tipas | aprašas |
|---|---|---|
| id | string | kebab-case ascii, unikalus, naudojamas nuorodoje `#id` ir piešinio sėklai |
| name | string | pavadinimas lietuviškai |
| en | string | angliškas pavadinimas (buvo naudotas nuotraukų paieškai) |
| cat | string | skyriaus raktas iš categories.json |
| desc | string | 1–2 sakiniai |
| origin | string | kilmės šalis lietuviškai |
| prep, total | int | aktyvaus darbo ir bendras laikas minutėmis (prep ≤ total) |
| serves | string | išeiga, pvz. „4 porcijos“; pirmas skaičius naudojamas porcijų keitikliui |
| level | 1–3 | lengvas / vidutinis / sudėtingas |
| veg | bool | true tik jei nėra mėsos, žuvies, jūros gėrybių, želatinos, mėsos sultinio |
| ing | [{t, i[]}] | ingredientų grupės: t – pavadinimas (gali būti tuščias), i – eilutės |
| steps | string[] | 3–12 žingsnių |
| tip | string | patarimas |
| src | string[] | domenai, su kuriais receptas sulygintas (gali būti tuščias) |
| need | [[key, core, alts?]] | produktų žymės: `key` iš products.json, `core` 1 = būtinas, 0 = nebūtinas, `alts` – pakaitalų raktai |

### data/products.json
`{k: raktas, n: pavadinimas, c: grupė, s: bazinė atsarga true/false}` – 240 produktų (tik naudojami receptuose ir baziniai).

### data/categories.json
`{key, label}` – 13 skyrių: sriubos, užkandžiai, salotos, mėsa, paukštiena, žuvis, makaronai (ir ryžiai), vegetariški, garnyrai, pusryčiai, desertai, kepiniai, gėrimai.

### data/art.json – piešinių specifikacijos `{id: spec}`
- `v` indas: bowl, plate, skillet, dish, board, glass, mug, cake, pie, loaf, jar, cup
- `t` faktūra: liquid, creamy, noodles, grains, chunks, leaves, crumb, plain, ice, bits, layers
- `p` gabaliukas: ball, oval, patty, steak, fillet, crescent, roll, slice, wedge, triangle, drumstick, square, cube, leaf, bun, stack, blob
- `n` kiekis 0–9 (cake – sluoksniai, loaf – įpjovos)
- `c` 1–3 spalvos `#rrggbb`: pagrindinė, antra, akcentas
- `g` iki 3 papuošimų: herb, dill, dollop, cream, lemon, egg, cheese, berries, powder, nuts, chili, mint, sauce, bread, onion
- `s` 1 = garai; `bowl` indo spalva; `lattice` grotelės ant pyrago; `drip` false – be glajaus; `straw` false – be šiaudelio

Išsamiau – docs/briefs/ART_BRIEF.md.

### Vartotojo duomenys
- `localStorage` raktai (prefiksas `skanaus.`): `fridge` (produktų raktai), `fav` (receptų id), `staples` (bool), `shop` ([{k, t, from, done}]), `chk.<id>` (pažymėti ingredientai).
- Claude artefakto `db` (galimybės `db` ir `user`): dokumentas `data/users/<user.id()>/state` = `{fridge, fav, shop, staples, v:1}`. Privatus kiekvienam vartotojui. Rašoma ne dažniau kaip kas 1,2 s po pakeitimo, vienas įrašymas vienu metu. Įkėlus: jei dokumentas yra – jo duomenys perrašo vietinius; jei nėra – įrašomi vietiniai.

## 4. Publikavimas

### Claude artefaktas
Claude sesijoje su Artifact įrankiu: publish `file_path` = site/index.html, `root` = site, `files` = recipes.js ir draw.js, `url` = https://claude.ai/artifact/GBeqTEdanEW8uQZspXVvMr. `capabilities` nenurodyti (išsaugomos `db` ir `user`). Prieš publikuojant iš naujos sesijos reikia artefaktą perskaityti (action read).

Artefakte dar liko 298 senos nuotraukos `img/*.webp` iš ankstesnės versijos (Wikimedia Commons ir Flickr, CC BY / CC BY-SA licencijos). Dabartinis puslapis jų nenaudoja, į repozitoriją jos neįkeltos. Jei reikia, galima pašalinti publikuojant su `files: {"img/<vardas>.webp": null}`.

### Statinis hostingas
`make export` → `dist/skanaus/`. Įkelti į Netlify Drop, GitHub Pages ar pan. Ten veikia viskas, išskyrus sinchronizaciją tarp įrenginių (lieka `localStorage`).

## 5. Kaip atsirado turinys (istorija)

1. 300 receptų (v1): 10 agentų, kiekvienam patiekalui lygino bent 3 internetinius receptus. Paieškos limitas baigėsi: 149 receptai sulyginti su ≥3 šaltiniais, 16 – su 1–2, likę parašyti pagal kulinarines žinias. Instrukcija: docs/briefs/BRIEF.md.
2. Nuotraukos (vėliau atsisakyta, pakeista piešiniais).
3. v2 „šaldytuvas“: produktų žodynas, 24 agentai pažymėjo esamus 300 receptų (`need`) ir parašė 499 naujus Europos patiekalus be šaltinių lyginimo. Instrukcija: docs/briefs/BRIEF2.md.
4. Piešiniai: draw.js + 5 agentų paketai art specifikacijų su vizualia peržiūra. Instrukcija: docs/briefs/ART_BRIEF.md.
5. Redaktorių peržiūra: 8 agentai perskaitė visus 797 receptus ir pataisė 184 (laikai, trūkstami žingsniai, kiekiai, formos dydžiai, `need` klaidos, lietuvių kalba). Instrukcija: docs/briefs/REVIEW_BRIEF.md. Pataisos jau įrašytos į data/recipes.json.
6. Platformos funkcijos: sinchronizacija, pirkinių sąrašas, porcijos, gaminimo režimas, rikiavimas, statinis eksportas.

Instrukcijos (docs/briefs/) atkurtos iš pokalbio. Jose minimi seni keliai (`/home/user/receptai/...`) ir failai, kurių nebėra; naudokite jas kaip turinio taisykles, ne kaip veikiančius scenarijus.

## 6. Kas prarasta ir kaip atkurta

Ankstesnės darbo aplinkos diskas nebeprieinamas. Iš paskelbto artefakto atkurta: `site/index.html`, `site/draw.js`, `site/recipes.js`. Iš `recipes.js` išskaidyti `data/*.json`; `build/build.py` iš jų atkuria `recipes.js` baitas į baitą (tai tikrina testas).

Nebeatkurta (nėra jokios kopijos):
- pirminiai receptų failai pagal agentus (`data/recipes/chunk-*.json`, `data/v2/out-*.json`), pradinis patiekalų sąrašas (`dishes.py`) ir pilnas 219 produktų žodynas (`products.py`); liko tik galutinis sujungtas variantas ir 240 naudojamų produktų;
- redaktorių pataisų failai atskirai (`data/review/out-*.json`): pataisos jau pritaikytos duomenims, bet jų sąrašo „prieš / po“ nebėra;
- piešinių specifikacijų paketai atskirai (jie sujungti į data/art.json);
- senieji skriptai: v1/v2 validatoriai, užduočių skirstymas agentams, nuotraukų paieškos ir atsisiuntimo grandinė (Wikimedia, Openverse) – pakeisti naujais `build/validate.py`, `build/build.py`, `build/export.py`;
- ZIP archyvas – sugeneruojamas iš naujo `make zip`.

## 7. Žinomos klaidos ir trūkumai

- **Receptų patikimumas.** Tik 149 iš 797 sulyginti su ≥3 šaltiniais, 16 – su 1–2, 632 – be šaltinių (parašyti pagal kulinarines žinias ir peržiūrėti redaktorių). Tai parašyta kiekvieno recepto apačioje.
- **Sinchronizacija nepatikrinta su tikra paskyra.** Kodas veikia per `claude.use("db")`, bet testuotas tik `localStorage` kelias. Patikrinti: claude.ai atidaryti artefaktą telefone ir kompiuteryje, pažymėti produktą, perkrauti kitame įrenginyje. Jei du įrenginiai keičia vienu metu, laimi paskutinis įrašas (nėra sujungimo).
- **Porcijų keitiklis paprastas.** Daugina visus skaičius eilutėje (išskyrus %, °, cm, mm); linksniai nesikeičia („2 kiaušinis“), trupmenos (½) nedauginamos, kepimo laikas ir formos dydis nesikeičia (tai parašyta prie keitiklio). Jei `serves` neturi skaičiaus, keitiklio nėra.
- **Laikmatis** veikia tik kol puslapis atidarytas; garsas – po pirmo paspaudimo; sisteminių pranešimų nėra.
- **Produktų žodyno spragos.** Kai kurie ingredientai neturi raktų ir nėra `need` (citrinžolė, pankolis, žvaigždanyžis, kombu, šafranas kai kur ir kt.). `krabu-pyrageliai` žymimas `krabu-lazdeles`, nors receptas sako „ne krabų lazdelės“.
- **Keisti pakaitalai** kai kur, pvz. žagarėliuose „romas → actas“ (tešlai tinka abu, bet vartotojui atrodo keistai).
- **Piešiniai** apytiksliai: panašūs patiekalai gali atrodyti panašiai; kai kurių vaizdas tik užuomina.
- **~15 % patiekalų ne Europos** (iš pirmųjų 300: azijietiški, meksikietiški).
- **Pirmą kartą atidarius** šaldytuve pažymėtas pavyzdys (8 produktai), apie tai parašyta skydelyje.
- **Galerijos paveikslėlio nėra**: artefaktai su `db` negauna automatinės ekrano kopijos; galima nustatyti per „Share“ meniu arba pridėti `<link rel="artifact-thumbnail">`.
- Šriftai kraunami iš Google Fonts; be interneto naudojami atsarginiai.

## 8. Kas nebaigta / siūlomi kiti žingsniai

1. Sulyginti 632 receptus be šaltinių ir 16 su 1–2 šaltiniais su ≥3 internetiniais receptais, užpildyti `src`, pataisyti kiekius (docs/briefs/BRIEF.md taisyklės).
2. Patikrinti sinchronizaciją su tikra paskyra dviejuose įrenginiuose.
3. Papildyti produktų žodyną trūkstamais produktais ir atitinkamai `need`.
4. Pagerinti porcijų keitiklį (linksniai, trupmenos).
5. Peržiūrėti piešinius, kurie mažai panašūs į patiekalą (`node build/render_art.js`).
6. Pašalinti senas nuotraukas iš artefakto.
