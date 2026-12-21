# Brief: sulyginti receptą su šaltiniais (receptai 18, 2026-12)

Tu esi lietuviškos receptų svetainės redaktorius. Namų kulinarai gamins tiksliai pagal šį tekstą, todėl klaida kainuoja.
Duomenys: `data/recipes.json` (tik skaityk, nerašyk į repozitoriją). Laukų aprašas – `docs/PERDAVIMAS.md` 3 skyrius,
stilius – `docs/briefs/BRIEF.md` („Style rules“), produktų raktai – `data/products.json`.
Automatinės patikros radiniai kiekvienam receptui – `data/audit.json` (pažiūrėk, jei receptas ten turi radinių).

## Ką daryti su kiekvienu receptu

1. Rask internete **bent 2, geriau 3 nepriklausomus** to paties patiekalo receptus skirtingose svetainėse
   (lietuviški patiekalai – ieškok lietuviškai; kiti – angliškai arba patiekalo kalba). Atidaryk puslapius
   (WebFetch, jei turi) ir perskaityk kiekius. Šaltiniu laikomas tik puslapis, kurio **kiekius ir būdą tikrai matei**.
   Nelaikyk šaltiniais: Vikipedijos, receptų agregatorių be recepto teksto, forumų, AI sugeneruotų puslapių.
2. Palygink: ingredientai ir jų santykiai (miltai:skystis:kiaušiniai:riebalai, mielės, želatina, druska, ryžiai:vanduo,
   mėsa:daržovės), orkaitės temperatūra, laikai, išeiga ir indo / formos dydis, esminiai žingsniai.
3. Pataisyk tik tai, kas klaidinga ar nerealu: kiekis, kuris nesutampa su šaltinių dauguma; temperatūra, laikas;
   trūkstamas esminis žingsnis (mirkymas, poilsis, įkaitinimas); ingredientas sąraše, bet ne žingsniuose (ir atvirkščiai);
   `prep`/`total` (total = visas laikas su kepimu, marinavimu, šaldymu); `serves`; `veg`; `need` pagal ingredientus.
   Nekeisk `id`, `name`, `cat`. Gerų receptų neperrašinėk.
4. Maisto sauga: mėsai ir paukštienai pridėk aiškų iškepimo požymį žingsnyje (paukštiena ir malta mėsa – kol sultys
   skaidrios, o vidinė temperatūra ≥ 75 °C / malta mėsa ≥ 71 °C; jautienos kepsnys gali būti mažiau iškepęs).
   Žali kiaušiniai, sausos pupelės (mirkyti ir bent 10 min. smarkiai virti), konservavimas – nekurk pavojingų nurodymų.
5. **Rašyk savais žodžiais.** Nekopijuok sakinių iš šaltinių (nei vertimu pažodžiui). Kalba – taisyklinga lietuvių,
   mandagusis daugiskaitos liepiamasis („Įkaitinkite“, „Kepkite 35–40 min.“), metriniai vienetai, „v. š.“, „a. š.“,
   dešimtainis kablelis, intervalai su brūkšniu „–“.

## Rezultatas

Įrašyk JSON failą (kelią pasako užduotis) – objektas, kurio raktai yra recepto `id`:

```json
{
  "kugelis": {
    "status": "sulygintas",
    "src": ["lamaistas.lt", "15min.lt", "beatosvirtuve.lt"],
    "changes": { "total": 105, "steps": ["...visas naujas žingsnių sąrašas..."] },
    "n": "Sulyginta su 3 receptais: orkaitės temperatūra 180 °C → 190 °C, pridėtas poilsis 10 min."
  },
  "kitas-id": {
    "status": "nepavyko",
    "src": [],
    "changes": {},
    "n": "Rastas tik 1 patikimas šaltinis."
  }
}
```

- `status`: `sulygintas` (≥2 šaltiniai perskaityti ir palyginti) arba `nepavyko` (tada `src` tuščias, `changes` tuščias).
- `src`: tik domenai be `www.` (pvz. `bbcgoodfood.com`), tik tie puslapiai, kuriuos tikrai skaitei. Niekada neišgalvok.
- `changes`: tik pakeisti laukai su **pilna nauja reikšme** (pvz. visas `ing` masyvas, visi `steps`). Jei viskas gerai – `{}`.
  Jei keiti `ing`, patikrink, ar `need` vis dar atitinka (raktai tik iš `data/products.json`; formatas `[raktas, 1|0, [pakaitalai]]`).
- `n`: 1–2 sakiniai lietuviškai, ką palyginai ir ką pakeitei (rodoma vartotojui prie recepto).
