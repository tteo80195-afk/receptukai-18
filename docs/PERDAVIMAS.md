# Perdavimas: „Kas šaldytuve?“

Būsena 2026-12-21 (atnaujinta „receptai 18“ sesijoje, žr. docs/PLANAS.md). Dokumentas skirtas kitai Claude Code sesijai ar žmogui, kuris tęs projektą.

## 1. Kas tai

Lietuviška receptų svetainė. Vartotojas pažymi turimus produktus, ir svetainė rodo patiekalus, kuriems jis turi bent 2 produktus ir netrūksta nė vieno pagrindinio (core) produkto. Prie patiekalo rodoma, kokių nebūtinų produktų trūksta ir kuo galima pakeisti. Iš viso 859 patiekalai 13 skyrių, daugiausia Europos virtuvė; 62 naujausi – iš Kinijos, Vietnamo, Tailando, Indijos, Libano, Maroko, Korėjos, Latvijos, Estijos ir kt. virtuvių.

Gyva versija: https://claude.ai/artifact/GBeqTEdanEW8uQZspXVvMr (slug 7af5d5a0-c313-486e-a2b8-b8cd6cda754d). Artefaktas privatus savininkui, dalijamasi per „Share“ meniu. Paskutinę versiją rodo `get_artifact`; senos nuotraukos `img/*.webp` pašalintos.

Funkcijos:
- šaldytuvo produktų pasirinkimas (≈230 produktų, paieška), „bazinės atsargos“ (druska, pipirai, cukrus, aliejus, miltai, actas, kepimo milteliai) laikomos turimomis, galima išjungti;
- atranka ir rikiavimas (tinkamiausi / greičiausi / lengviausi / A–Ž), filtrai (netrūksta nieko, iki 30 min, vegetariški, lengvi), skyriai, paieška pagal pavadinimą;
- recepto puslapis: „Jūsų produktai šiam patiekalui“ (turite / pakeisite / būtina / nebūtina), ingredientai su varnelėmis, porcijų keitiklis, žingsniai, patarimas, šaltiniai;
- gaminimo režimas žingsnis po žingsnio su laikmačiais (atpažįsta „35–40 min.“, „1,5 val.“) ir Wake Lock;
- pirkinių sąrašas: trūkstami produktai iš recepto, savi įrašai, kopijavimas, nupirktų perkėlimas į šaldytuvą;
- mėgstami;
- recepto patikrinimo būsena (sulygintas su ≥2 šaltiniais / 1 šaltinis / nesulygintas) kortelėje ir recepte, filtras „Tik sulyginti“;
- „Saugiai gaminti“: vidinės temperatūros (paukštiena 75 °C, malta mėsa 71 °C, kepenėlės, kiauliena, jautiena, žuvis),
  įspėjimai (žali kiaušiniai, sausos pupelės, konservavimas, žalia žuvis / mėsa, medus kūdikiams, ryžiai, grybai, alkoholis,
  parmezanas vegetarams); gaminimo režime – temperatūros priminimas prie kepimo žingsnio;
- 14 ES alergenų žymės („yra“ ir „gali būti“) ir filtras „Be alergenų“;
- savaitės planas (#planas) iš šaldytuvo produktų ir bendras pirkinių sąrašas visam planui su kiekiais;
- „Sunaudok pirma“: greitai gendantys produktai pažymimi ir patiekalai su jais iškeliami;
- sezoniniai Lietuvos produktai (juosta ir filtras), paieška be lietuviškų raidžių, su linksniais, klaidomis ir pagal ingredientus;
- telefone apatinė navigacija; statinė versija veikia be interneto (service worker);
- sinchronizacija tarp įrenginių per Claude artefakto `db` galimybę (žr. 4 skyrių), kitaip naršyklės `localStorage`.

## 2. Architektūra

Visa programa yra statinė, be serverio ir be išorinių priklausomybių (šriftai – site/fonts/, SIL OFL).

- **site/index.html**: viena programa (CSS + JS, ~625 eilutės). Rašyta Claude artefakto formatu: be `<!doctype>`, `<html>`, `<head>`, `<body>`, nes artefaktas apgaubia pats. `build/export.py` apgaubia ją pilnu dokumentu `dist/skanaus/index.html`.
  - Spalvos ir šriftai – CSS kintamieji `:root` (šviesus ir tamsus režimas per `prefers-color-scheme` ir `[data-theme]`).
  - JS sekcijos (komentarai `/* ---------- ... ---------- */`): produktų skydelis, atranka (`evaluate`, `filtered`), kortelės, sinchronizacija (`sync`), pirkinių sąrašas, porcijos (`scaleLine`), gaminimo režimas (`openCook`, `stepTimes`), recepto lapas (`renderRecipe`), maršrutizavimas per `location.hash` (`#<recepto-id>`, `#pirkiniai`).
- **site/draw.js**: piešinių generatorius `window.DishArt(id, spec)` → SVG eilutė. Ploni juodi kontūrai, maisto spalvos šiek tiek pastumtos („riso“ efektas). Atsitiktinumas sėklinamas pagal recepto id, todėl piešinys visada vienodas. Indai, faktūros, gabaliukai ir papuošimai aprašyti 5 skyriuje.
- **site/recipes.js**: sugeneruotas `window.MENU = {cats, recipes, products, verified, checked, allergens, season, shelf, safety}`;
  receptuose be teksto laukų, bet su `al`, `alm` (alergenai), `sf` (saugos kodai). **site/details.js**: `window.MENU_DETAILS =
  {id: [desc, ing, steps, tip, chk]}`, kraunamas fone (`withDetails()` index.html). Nekeiskite rankomis – `make build`.
- **build/**: `validate.py` (patikra), `build.py` (data → recipes.js, details.js), `enrich.py` (alergenai ir sauga),
  `audit.py` (automatinė patikra, ataskaitos), `apply.py` (sulyginimo / pataisų pritaikymas), `export.py` (→ dist/, sw.js,
  manifestas), `render_art.js` (piešinių peržiūros lapai).
- **index.html JS sekcijos (naujos)**: paieška (`qWords`, `qScore`, `fixWord`), sezonas ir „sunaudok pirma“ (`renderSeason`,
  `renderFirst`), savaitės planas (`buildPlan`, `planPick`, `planEval`, `swapDay`, `planShopping`, `renderPlan`), sauga
  (`safetyBox`, `allergenBox`, `stepSafety`), dialogų `inert` (`setInert`).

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
| src | string[] | domenai, su kuriais receptas sulygintas (gali būti tuščias); ≥2 = „sulygintas“ |
| chk | {d, n} | nebūtinas: data ir pastaba, kai receptas sulygintas šios patikros metu (validate.py reikalauja ≥2 src) |
| need | [[key, core, alts?]] | produktų žymės: `key` iš products.json, `core` 1 = būtinas, 0 = nebūtinas, `alts` – pakaitalų raktai |

### data/products.json
`{k: raktas, n: pavadinimas, c: grupė, s: bazinė atsarga true/false}` – 240 produktų (tik naudojami receptuose ir baziniai).

### data/allergens.json, safety.json, seasons.json, shelf.json, audit.json
- `allergens.json`: `codes` (14 ES alergenų), `products` (kiekvienas produktas -> alergenai; testas reikalauja įrašo kiekvienam
  produktui), `maybe` („gali būti“), `text` (taisyklės ingredientų eilutėms: [regex, kodai, 0/1]).
- `safety.json`: `temps` (vidinės temperatūros ir regex žingsniams), `warn` (įspėjimų tekstai), `manual` (rankinės išimtys
  receptams), `saltiniai` (domenai, pagal kuriuos parašyta).
- `seasons.json`: produktas -> mėnesiai, kai yra vietinio derliaus. `shelf.json`: greitai gendantis produktas -> dienos.
- `audit.json`: sugeneruoti automatinės patikros radiniai (`make audit`), naudojami sulyginimo prioritetui.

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
- `localStorage` raktai (prefiksas `skanaus.`): `fridge` (produktų raktai), `fav` (receptų id), `staples` (bool), `shop` ([{k, t, from, done}]), `chk.<id>` (pažymėti ingredientai) – **nekeisti, juose savininko duomenys**; nauji (nebūtini): `allergy` (alergenų kodai), `first` („sunaudok pirma“ produktai), `plan` ({n, veg, fast, start, items:[{id, lock, no}]}).
- Claude artefakto `db` (galimybės `db` ir `user`): dokumentas `data/users/<user.id()>/state` = `{fridge, fav, shop, staples, v:1}` + nebūtini `allergy`, `first`, `plan`. Privatus kiekvienam vartotojui. Rašoma ne dažniau kaip kas 1,2 s po pakeitimo, vienas įrašymas vienu metu. Įkėlus: jei dokumentas yra – jo duomenys perrašo vietinius; jei nėra – įrašomi vietiniai.

## 4. Publikavimas

### Claude artefaktas
`make all && make test`, tada claude-artifacts `publish_files` su `slug` = 7af5d5a0-c313-486e-a2b8-b8cd6cda754d,
`base_version` = dabartinė versija (`get_artifact`), failai iš `dist/skanaus/`: `index.html`, `recipes.js`, `details.js`,
`draw.js`, `icon.svg`, `manifest.webmanifest`, `fonts/*` (sw.js nebūtinas – artefakto rėmelis service worker neleidžia).
Galimybių nenurodyti (išsaugomos `db` ir `user`), `shared_live` nurodyti tik jei `read` ≠ owner. Dalijimosi nekeisti.
Artefaktas be interneto neveikia (claude.ai rėmelis), statinė versija – veikia.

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

- **Receptų patikimumas.** 595 iš 859 sulyginti su ≥2 šaltiniais (434 iš jų šioje patikroje, žr. docs/SULYGINIMAS.md;
  sulyginti visi receptai su paukštiena, malta mėsa, kepenėlėmis ir žaliais / skystais kiaušiniais; visi 62 nauji receptai įdėti jau sulyginti), 2 – su 1 šaltiniu, 262 – be šaltinių (parašyti pagal kulinarines žinias, peržiūrėti redaktorių ir automatinės patikros).
  Būsena rodoma prie kiekvieno recepto. Automatinė patikra (docs/AUDITAS.md) po peržiūros radinių nebeturi; 3 patikrinti
  rankiniu būdu (ACCEPTED audit.py). Testas tikrina, kad įterptos klaidos vis dar randamos ≥ 90 %.
- **Alergenai** nustatomi pagal ingredientų sąrašą ir produktų žodyną – ne pagal etiketes; pakaitalai gali keisti alergenus.
- **Savaitės planas** kiekių neskaičiuoja (nežino, kiek produkto turite) – mėsa / žuvis laikoma sunaudota po vieno patiekalo.
- **Sinchronizacija nepatikrinta su tikra paskyra.** Kodas veikia per `claude.use("db")`, bet testuotas tik `localStorage` kelias. Patikrinti: claude.ai atidaryti artefaktą telefone ir kompiuteryje, pažymėti produktą, perkrauti kitame įrenginyje. Jei du įrenginiai keičia vienu metu, laimi paskutinis įrašas (nėra sujungimo).
- **Porcijų keitiklis paprastas.** Daugina visus skaičius eilutėje (išskyrus %, °, cm, mm); linksniai nesikeičia („2 kiaušinis“), trupmenos (½) nedauginamos, kepimo laikas ir formos dydis nesikeičia (tai parašyta prie keitiklio). Jei `serves` neturi skaičiaus, keitiklio nėra.
- **Laikmatis** veikia tik kol puslapis atidarytas; garsas – po pirmo paspaudimo; sisteminių pranešimų nėra.
- **Pirkinių kiekiai plane** paimami iš recepto eilutės, kurioje minimas produktas; kartais eilutė parenkama netiksliai.
- **Produktų žodyno spragos.** Kai kurie ingredientai neturi raktų ir nėra `need` (citrinžolė, pankolis, žvaigždanyžis, kombu, šafranas kai kur ir kt.). `krabu-pyrageliai` žymimas `krabu-lazdeles`, nors receptas sako „ne krabų lazdelės“.
- **Keisti pakaitalai** kai kur, pvz. žagarėliuose „romas → actas“ (tešlai tinka abu, bet vartotojui atrodo keistai).
- **Piešiniai** apytiksliai: panašūs patiekalai gali atrodyti panašiai; kai kurių vaizdas tik užuomina.
- **~15 % patiekalų ne Europos** (iš pirmųjų 300: azijietiški, meksikietiški).
- **Pirmą kartą atidarius** šaldytuve pažymėtas pavyzdys (8 produktai), apie tai parašyta skydelyje.
- **Galerijos paveikslėlio nėra**: artefaktai su `db` negauna automatinės ekrano kopijos; galima nustatyti per „Share“ meniu arba pridėti `<link rel="artifact-thumbnail">`.
- Šriftai laikomi kartu su svetaine (site/fonts/), išorinių užklausų nėra.

## 8. Kas nebaigta / siūlomi kiti žingsniai

1. Toliau lyginti receptus su šaltiniais pagal prioritetą (docs/AUDITAS.md lentelė, docs/briefs/VERIFY_BRIEF.md,
   `python3 build/apply.py --verify DATA rezultatai.json`): liko 404 nesulyginti ir 2 su 1 šaltiniu. Kita 80 receptų eilė – pirmos AUDITAS.md lentelės eilutės.
2. Patikrinti sinchronizaciją su tikra paskyra dviejuose įrenginiuose.
3. Papildyti produktų žodyną trūkstamais produktais ir atitinkamai `need`.
4. Pagerinti porcijų keitiklį (linksniai, trupmenos).
5. Peržiūrėti piešinius, kurie mažai panašūs į patiekalą (`node build/render_art.js`).
6. Pašalinti senas nuotraukas iš artefakto.
