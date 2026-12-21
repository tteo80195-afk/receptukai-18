# Brief: nauji, iš karto sulyginti receptai (variacijai didinti)

Tikslas – daugiau įvairovės silpniausiuose skyriuose. Kiekvienas naujas receptas dedamas TIK jau sulygintas su bent
2 nepriklausomais šaltiniais; nesulygintų naujų nedėkite.

Skaitykite: `docs/PERDAVIMAS.md` 3 skyrių (laukai), `docs/briefs/BRIEF.md` („Style rules“), `docs/briefs/BRIEF2.md`
(`need` taisyklės), `docs/briefs/ART_BRIEF.md` (piešinys), `docs/briefs/VERIFY_BRIEF.md` (kas laikoma šaltiniu).
Esami receptai – `data/recipes.json` (nekartokite jų ir jų variantų), produktai – `data/products.json`,
alergenų kodai – `data/allergens.json` („codes“).

## Ką rinktis
- Virtuvės, kurių dabar mažai: Kinija, Vietnamas, Tailandas, Indija, Libanas, Marokas, Korėja, Latvija, Estija
  (taip pat galima kitos retos). Ne daugiau kaip 3 receptai iš vienos šalies vienoje užduotyje.
- Skirtingi pagrindiniai produktai ir gaminimo būdai (troškinimas, kepimas orkaitėje, keptuvėje, garinimas,
  marinavimas, plakimas, fermentavimas, nevirti). Ne tos pačios sriubos ar to paties gėrimo variantai.
- Patiekalas turi būti pagaminamas Lietuvoje iš parduotuvėje randamų produktų (retam produktui – pakaitalas skliaustuose).

## Kiekvienam receptui
1. Viena paieška (WebSearch, mode „standard“; jei reikia – dar viena), iš jos – bent 2 skirtingų svetainių receptai su kiekiais.
   Šaltiniu laikomas tik puslapis, kurio kiekius ir būdą tikrai matėte. Nelaikyti šaltiniais: Vikipedijos, agregatorių,
   forumų, AI sugeneruotų puslapių. Domenų niekada neišgalvoti.
2. Parašykite vieną realiausią variantą savais žodžiais (ne vertimas pažodžiui), taisyklinga lietuvių kalba, be angliškų
   žodžių tekste (išskyrus patiekalo pavadinimą skliaustuose, pvz. „Kimči ryžiai (kimchi bokkeumbap)“).
3. Laukai: visi `data/recipes.json` laukai (`id, name, en, cat, desc, origin, prep, total, serves, level, veg, ing, steps,
   tip, src, need`) + `chk: {"d": "<šiandienos data YYYY-MM-DD>", "n": "1–2 sakiniai lietuviškai: su kuo sulyginta ir kas parinkta"}`.
   - `ing`: `[{"t": "", "i": ["500 g ...", ...]}]`; `need`: `[["raktas", 1|0, ["pakaitalas"]], ...]` – raktai iš products.json.
   - `veg` true tik jei nėra mėsos, žuvies, jūros gėrybių, želatinos, mėsos sultinio, žuvų ar austrių padažo.
   - `total` ≥ `prep`, įskaitant marinavimą, šaldymą, mirkymą; žingsnių laikai turi tilpti į `total`.
   - Sauga: paukštienai ir maltai mėsai – iškepimo požymis (sultys skaidrios, ≥ 75 °C / ≥ 71 °C); žali kiaušiniai,
     sausos pupelės (mirkyti ir ≥ 10 min. smarkiai virti), fermentavimas ir konservavimas – tik saugūs nurodymai.
   - Alergenai ir saugos žymės apskaičiuojami automatiškai iš `need` ir ingredientų teksto, todėl `need` turi būti tikslus.
4. Piešinio specifikacija `art` pagal ART_BRIEF.md (pvz. gėrimams – glass / mug / jar, spalvos pagal tikrą gėrimą).
5. Jei reikia naujo produkto (pvz. „kimči“, „žuvų padažas“ jau yra – patikrinkite!), pridėkite jį į `products`
   su alergenais: `{"k": "ascii-raktas", "n": "Pavadinimas", "c": "<esama grupė>", "s": false, "allergens": [kodai], "maybe": [kodai]}`.

## Rezultatas
Failas (kelią pasako užduotis): `{"recipes": [...], "art": {"<id>": {...}}, "products": [...]}`.
Patikra: `cd /home/user/receptukai-18 && python3 build/add_recipes.py --check <failas>` – kol OK.
data/ failų patys nekeiskite.
