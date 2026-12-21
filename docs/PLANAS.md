# Darbo planas: „Kas šaldytuve?“ (receptai 18)

Pradėta 2026-12-21. Užduotis – iš savininko pokalbio: patikimumas, sauga, kasdienis naudingumas, kokybė.
Po kiekvieno etapo: `make all && make test`, commit, push į `claude/clever-goodall-t8sg6u`.
Artefaktas (https://claude.ai/artifact/GBeqTEdanEW8uQZspXVvMr) atnaujinamas tuo pačiu adresu tik kai visi testai praeina;
jo dalijimosi nustatymai nekeičiami.

Žymėjimas: `[x]` padaryta, `[ ]` nepadaryta, `[~]` padaryta iš dalies (paaiškinta šalia).

## Pradinė būsena (patikrinta 2026-12-21)

- `make all` ir `make test` praeina: 797 receptai, 240 produktų, 13 naršyklės testų.
- Šaltiniai: 149 receptai sulyginti su ≥3 šaltiniais, 16 – su 1–2, 632 – be šaltinių.
- Artefakto versija 1796027553-63c5 sutampa su repozitorija (draw.js, recipes.js baitas į baitą);
  deklaruotos galimybės `db` ir `user`; artefakte dar 298 nenaudojamos senos nuotraukos `img/*.webp`.
- Savininko dokumento `data/users/<id>/state` artefakto duomenų bazėje dar nėra, taigi jo šaldytuvas, mėgstami ir
  pirkiniai šiuo metu gyvena naršyklės `localStorage` (raktai `skanaus.*`). Jų pavadinimai ir formatas negali keistis.

## Vartotojo duomenų išsaugojimo taisyklės (galioja visiems etapams)

- [x] Esami `localStorage` raktai (`skanaus.fridge`, `fav`, `staples`, `shop`, `chk.<id>`) ir jų formatas nekeičiami.
- [x] `db` dokumento kelias `data/users/<user.id()>/state` ir laukai `{fridge, fav, shop, staples, v:1}` nekeičiami;
      nauji laukai tik pridedami ir yra nebūtini (sena versija juos ignoruoja).
- [x] Naršyklės testas: seno formato duomenys įkeliami, matomi ir po naujos versijos įkėlimo nepradingsta.
- [x] Artefaktas publikuojamas tuo pačiu slug, galimybės `db` ir `user` paliekamos.

## 1 etapas. Receptų patikimumas

- [x] `build/audit.py`: automatinė patikra, kuri randa įtartinus receptus:
  - [x] neįtikėtini kiekiai (druskos, mielių, želatinos, cukraus santykis su miltais / skysčiu, kiekis porcijai);
  - [x] laikai: žingsnių laikų suma didesnė už bendrą laiką, marinavimas per naktį neįskaičiuotas, prep > total;
  - [x] temperatūros: orkaitė už 50–300 °C ribų, kepimas be temperatūros, mėsa be aiškaus iškepimo požymio;
  - [x] ingredientas be žingsnio ir žingsnyje minimas produktas, kurio nėra ingredientuose;
  - [x] klaidingos vegetariškumo žymės (mėsa, žuvis, želatina, sultinys, ančiuvių padažas su `veg: true`;
        `veg: false` be jokio gyvūninio produkto);
  - [x] `need` neatitinka ingredientų (produkto raktas be eilutės ir atvirkščiai).
- [x] Ataskaita `docs/AUDITAS.md` (sugeneruota): kiek ir kokių įspėjimų, rizikos balas, 50 rizikingiausių.
- [x] Klaidos, kurias galima ištaisyti be šaltinių (akivaizdžios: vegetariškumas, need, laikų suma), ištaisytos.
- [x] Patikrinimo būsena duomenyse: laukas `chk` = `{d: data, n: pastaba}` receptams, sulygintiems šioje sesijoje;
      `validate.py` reikalauja, kad `chk` turintis receptas turėtų ≥2 šaltinius.
- [x] Būsena rodoma kortelėje ir recepto viršuje, aiškiai atskiriant:
      „Sulygintas su N šaltiniais (data)“, „Remtasi 1 šaltiniu“, „Nesulygintas su šaltiniais“.
      Nesulyginti niekur nevadinami patikrintais; filtras „Tik sulyginti“.
- [x] Rizikingiausi ir populiariausi receptai (79) sulyginti su ≥2 šaltiniais, `src` užpildytas tik tikrai skaitytais
      domenais, tekstas savais žodžiais (žr. `docs/SULYGINIMAS.md`, ten kiekvieno recepto pakeitimai).
- [x] Testai: `audit.py` ant sąmoningai blogų pavyzdžių randa klaidas; ant duomenų – nėra „kritinių“ įspėjimų.

## 2 etapas. Sauga

- [x] Vidinės temperatūros mėsai, paukštienai, maltai mėsai, žuviai: duomenys `data/safety.json` su šaltiniais,
      priskyrimas receptams pagal produktus, langelis recepto puslapyje ir gaminimo režime.
- [x] Įspėjimai: žali / nepakankamai termiškai apdoroti kiaušiniai; sausos pupelės (mirkymas ir intensyvus virimas);
      konservavimas ir marinavimas stiklainiuose (botulizmas, rūgštingumas, laikymas); papildomai – žalia žuvis,
      medus kūdikiams, virtų ryžių laikymas, laukiniai grybai, alkoholis.
- [x] 14 ES alergenų: kiekvienam produktui priskirti alergenai (`data/allergens.json`), papildomos taisyklės pagal
      ingredientų tekstą (sojų padažas, Vorčesterio padažas, vynas, garstyčios…); žymės recepte, filtras
      „Be alergenų: …“ (išsaugomas), perspėjimas tikrinti etiketes.
- [x] Testai: kiekvienas produktas turi alergenų įrašą; žinomi receptai gauna teisingas žymes; filtras veikia.

## 3 etapas. Kasdienis naudingumas

- [x] Savaitės planas iš to, kas yra šaldytuve: 3–7 dienos, įvairūs skyriai ir pagrindiniai produktai,
      pirmiausia sunaudojami greitai gendantys, galima pakeisti / užrakinti dieną; planas išsaugomas.
- [x] Bendras pirkinių sąrašas visam planui: trūkstami produktai sujungti, prie kiekvieno – kuriems patiekalams ir
      kiekiai iš receptų; vienu mygtuku į pirkinių sąrašą.
- [x] „Sunaudok pirma“: greitai gendantys produktai pažymėti duomenyse; vartotojas pažymi, ką reikia sunaudoti
      pirma; tokie patiekalai iškeliami į viršų ir į plano pradžią.
- [x] Sezoniniai Lietuvos produktai: mėnesių kalendorius (`data/seasons.json`), „Dabar sezonas“ juosta ir filtras.
- [x] Greita paieška be lietuviškų raidžių (cepelinai = cepelinai, saltibarsciai = šaltibarščiai), linksnių
      tolerancija (cepelinų, bulvių), paieška ir pagal ingredientus, rašybos klaidų tolerancija.
- [x] Testai kiekvienai funkcijai (naršyklėje).

## 4 etapas. Kokybė

- [x] Telefonas pirmiausia (apatinė navigacija ir 40–44 px mygtukai padaryti, likusi peržiūra – 4 etape): apatinė navigacija telefone, didesni paspaudimo plotai (≥44 px), 360 px plotis be
      horizontalaus slinkimo.
- [x] Veikimas be interneto: be išorinių šriftų (sisteminiai šriftai), statinėje versijoje – service worker
      ir manifestas; testas, kad po pirmo įkėlimo puslapis atsidaro be tinklo.
- [x] Prieinamumas: axe-core patikra testuose (be kritinių ir rimtų pažeidimų), fokusas dialoguose, klaviatūra.
- [x] Greitas užsikrovimas: receptų duomenys padalinti į sąrašo dalį ir detales, detalės kraunamos fone;
      matavimas testuose.

## 5 etapas. Užbaigimas

- [x] `README.md`, `docs/PERDAVIMAS.md` atnaujinti.
- [x] Artefaktas atnaujintas tuo pačiu adresu (tik po žalių testų), nenaudojamos nuotraukos pašalintos.

## Eiga

Įrašai po kiekvieno etapo (data, kas padaryta, testų rezultatas, commit).

- 2026-12-21, 1 etapas. `build/audit.py` (vegetariškumas, laikai, temperatūros, kiekiai, ingredientai ↔ žingsniai,
  need): kritinių radinių 0, didelių 1, vidutinių ~400 (dauguma – klaidingi aliarmai). 80 rizikingiausių ir
  populiariausių receptų lyginti su šaltiniais (10 lygiagrečių agentų, instrukcija `docs/briefs/VERIFY_BRIEF.md`):
  79 sulyginti su 2–4 šaltiniais, 1 (sausainiai-grybukai) – silpnas sulyginimas, nelaikomas sulygintu.
  Rasta ir pataisyta: rausvos vištienos kepenėlės ir paštetas (dabar iki 75 °C), mėsainis su rausvu viduriu
  (dabar 71 °C), kastinio būdas (šalta grietinė sugrūdėja), eggnog kremas per karštas, sausų pupelių virimas,
  marinuotų grybų ir ajvaro laikymas tik šaldytuve, Velingtono jautienos išėmimo temperatūra ir kt.
  Dar 28 receptai pataisyti pagal automatinės patikros radinius; pridėtas produktas „kuminai“.
  Testai: `make test` – OK (22 Python, 797 piešiniai, 21 naršyklės patikrinimas). Commit 5caf0ae.
- 2026-12-21, 2 etapas. `data/safety.json` (6 temperatūrų grupės ir 10 įspėjimų su šaltiniais),
  `data/allergens.json` (14 ES alergenų: produktai + teksto taisyklės + „gali būti“), `build/enrich.py`.
  Recepte – „Saugiai gaminti“ langelis ir alergenų žymės, gaminimo režime – temperatūros priminimas,
  sąraše – filtras „Be alergenų“ (išsaugomas ir sinchronizuojamas). Testai: tests/test_safety.py + naršyklės.
- 2026-12-21, 3 etapas. Savaitės planas (#planas, 3–7 dienos, vegetariškas / iki 45 min., keisti ir užrakinti
  dieną, greitai gendantys produktai – pirmomis dienomis, pagrindinis produktas nesikartoja), bendras pirkinių
  sąrašas visam planui su kiekiais iš receptų, „Sunaudok pirma“ (data/shelf.json, ~80 greitai gendančių produktų),
  sezoniniai Lietuvos produktai (data/seasons.json) – juosta ir filtras, paieška be lietuviškų raidžių su
  linksniais, rašybos klaidomis ir ingredientais. Telefone – apatinė navigacija. Šriftai laikomi kartu su
  svetaine. Artefaktas atnaujintas po 2 etapo (versija 1797852322-5030), senos nuotraukos pašalintos.
- 2026-12-21, 4 etapas. Receptų duomenys padalinti: pirmam vaizdui reikia ~125 KB (gzip) vietoj ~490 KB, lėtame 4G
  patiekalai matomi per ~1,5 s; recepto tekstas (details.js) kraunamas fone. Statinė versija: sw.js ir manifestas –
  veikia be interneto (testas su išjungtu tinklu). Prieinamumas: axe-core be rimtų pažeidimų 24 vaizduose (šviesus /
  tamsus, telefonas / kompiuteris, receptas, planas, pirkiniai, gaminimo režimas, filtrai); pataisytas rožinės spalvos
  kontrastas, dialogų fonas `inert`, fokusas gaminimo režime; telefone ≥44 px mygtukai. README ir PERDAVIMAS atnaujinti.
- 2026-12-21, papildomai. Antras sulyginimo ratas: visi likę 75 saugai svarbūs receptai (paukštiena, malta mėsa,
  kepenėlės, skysti tryniai) sulyginti su 2–4 šaltiniais – iš viso šioje patikroje 154, su ≥2 šaltiniais 315 receptų.
  Rasta ir pataisyta: dar 3 receptai su rausvomis kepenėlėmis (šiltos salotos, kepenys berlyniškai, krostiniai),
  baskiška vištiena su per mažu pomidorų kiekiu, pavasarinių suktinukų išeiga, fajitos marinavimas kambario
  temperatūroje, kanelonų orkaitės temperatūra; visur pridėti aiškūs iškepimo požymiai. Automatinė patikra:
  kritinių ir didelių radinių 0. Telefone filtrai – viena slenkama eilutė. Artefakte service worker nebandomas.

## Valandinė patikra 1 (savininko užduotys)

- [x] Majonezas -> „gali būti garstyčių“ (taip pat ir pagal ingredientų tekstą); hoisin padažas -> soja, gliutenas.
- [x] Visi ~390 vidutinių automatinės patikros radinių peržiūrėti: tikros klaidos ištaisytos (butter-chicken be migdolų
      žymės, šviežių suktinukų sojos / kiaulienos žymės, olandinis padažas – čili, grybų sriuba – tik daržovių sultinys),
      klaidingi aliarmai pašalinti tikslinant taisykles (bendriniai žodžiai „grybus / žoleles / prieskonius / mėsą“, priesagos,
      „kaip majonezas“, „grietinės tirštumo“, kepimo pupelės, „1 val. 20 min.“, „nuo 30 min. iki 2 val.“ ir kt.).
      Liko 0 radinių; 3 patikrinti rankiniu būdu ir aprašyti ataskaitoje. Testas: įterptos klaidos randamos ≥ 90 %.
- [x] Trečias sulyginimo ratas: 80 receptų pagal AUDITAS.md prioritetą (4 agentai, po 2 šaltinius, be pakartotinių
      atidarymų): 76 sulyginti, 4 silpni (vienas šaltinis kitokio patiekalo, tas pats receptas dviejose svetainėse,
      tinklaraščių platforma) nelaikomi sulygintais, bet jų pataisos pritaikytos. Iš viso su ≥2 šaltiniais – 391.
      Svarbiausi pataisymai: obuolių sūris (cukraus per mažai), kepsniams ir žuviai iškepimo požymiai, plaukiojančios
      salos ir citrininio keksio laikai, blanquette padažas, viskio padažo kiekiai, menkių bakalavas – mirkymas.
- [x] Pirmas ekranas telefone: grįžusiam lankytojui – šaldytuvo santrauka viena eilute („🧊 Šaldytuve 5: … Keisti“),
      įžanga paslėpta (h1 lieka ekrano skaitytuvams), pirmi patiekalai ~330 px aukštyje; naujam lankytojui įžanga sutrumpinta.
- [x] Šaka suliejama į main (fast-forward po žalių testų, po kiekvieno etapo).

## Savininko užduotis 2 (2026-12-21): standartai 30 % aukštesni, daugiau įvairovės

- [x] Sulyginta su ≥2 šaltiniais: nuo 391 iki bent 508 – dabar 541 iš 859 (479 esami + 62 nauji).
      1 ratas: 80 pagal AUDITAS.md prioritetą (4 agentai po 20, po 1 paiešką receptui) – 63 sulyginti, 17 nepavyko.
      2 ratas: 30 pagal prioritetą (praleidžiant ką tik nepavykusius) – 25 sulyginti, 5 nepavyko.
      Nepavykusiais laikomi: rastas tik 1 šaltinis su kiekiais, šaltiniai – to paties recepto kopijos arba aprašo kitą būdą
      (pvz. įdaryta lydeka, krevečių biskas). Jų pataisos nepritaikytos.
- [x] Variacija silpniausiuose skyriuose (kiekvienas naujas – su ≥2 šaltiniais, `chk`, alergenais ir saugos žymėmis iš
      `need`, piešiniu, savais žodžiais; nesulygintų nedėta): gėrimai 22 → 40, garnyrai 43 → 56, pusryčiai 46 → 60,
      vegetariški 56 → 73. Virtuvės: Kinija, Vietnamas, Tailandas, Indija, Libanas, Marokas, Korėja, Latvija, Estija,
      taip pat Gruzija, Iranas, Meksika, Kuba. Dubliai tarp agentų (mudžadara, mulgipuder) palikti tik garnyruose.
      Nauji produktai su alergenais: sezamai, sezamų aliejus, ciberžolė, citrinžolė, hoisin, kama, avinžirnių miltai,
      zataras, aštri pupelių pasta ir kt.; seni receptai, kuriuose jie minimi, pažymėti (33 žymės, tarp jų sezamo alergenas).
- [x] Savaitės plane ne daugiau kaip 2 dienos iš tos pačios virtuvės ir skyriaus (griežta taisyklė; salotos įtrauktos kaip
      pagrindinis patiekalas, kad 7 dienų vegetariškas planas būtų įmanomas). Naršyklės testas: 7 dienų planai, ir vegetariški.
- [x] Įrankiai: `build/add_recipes.py`, instrukcija `docs/briefs/NEW_BRIEF.md`. Automatinė patikra: 0 radinių; `make test` – OK.
- Liko be šaltinių 316 receptų (iš jų 22 bandyti šioje užduotyje, bet 2 šaltinių su kiekiais nerasta).

## Savininko užduotis 3 (2026-12-21): sulyginti likusius ratais po ~80

Nepavykę receptai įrašomi į `data/verify_failed.json` ir kituose ratuose nebandomi (`build/verify_round.py`).

- 6 ratas: 80 receptų – 54 sulyginti, 26 nepavyko; tikrų klaidų pataisyta 7 (ryžių pudingo ryžių kiekis, Santjago tortos ir varškės bandelių kepimo laikas, Bakewell įdaro kiaušiniai, baba de camelo šaldymas ir žalių kiaušinių pastaba, persikų sirupo cukrus, Caprese tortos migdolai). Iš viso su ≥2 šaltiniais 595, nepavyko 48.
- 7 ratas: 80 receptų – 53 sulyginti, 27 nepavyko; tikrų klaidų pataisyta 3 (poffertjes pieno kiekis, duonos kukulių mirkymo laikas, avinžirnių su špinatais kuminai ir špinatų kiekis). 17 nepavykusių iš vieno paketo palikti pakartotiniam bandymui. Iš viso su ≥2 šaltiniais 648, galutinai nepavyko 58, be šaltinių 209.
- 8 ratas: 80 receptų – 47 sulyginti, 33 nepavyko (iš jų 5 dėl per silpno antro šaltinio – nelaikyti sulygintais); tikrų klaidų pataisyta 6 (baklažanų parmigiana temperatūra ir laikas, braškių kokteilio pieno ir ledų santykis, bretoniškų grikių blynų vanduo, čekiškų marinuotų dešrelių marinatas, itališko žaliojo padažo actas ir laikas, kopūstų su makaronais laikas). Iš viso su ≥2 šaltiniais 695, galutinai nepavyko 72, be šaltinių 162.
- 9 ratas: 80 receptų (tarp jų pakartotinai bandyti iš 7 ir 8 ratų) – 63 sulyginti, 17 nepavyko; tikrų klaidų pataisyta 3 (dešrelių tešloje kiaušinių kiekis, Provanso daržovių tiano laikas su poilsiu, spagečių alla Nerano provolonės kiekis). Iš viso su ≥2 šaltiniais 758, galutinai nepavyko 89, be šaltinių 99.
- 10 ratas: likę 12 nebandytų – visi 12 sulyginti, klaidų nerasta.
- **Rezultatas:** su ≥2 šaltiniais 770 iš 859. Šioje užduotyje (6–10 ratai) sulyginti 229 receptai, rasta ir pataisyta
  19 tikrų klaidų (kiekiai, laikai, temperatūros, saugos pastaba). Liko nesulyginti 89: 89 bandyti, bet nerasta
  2 nepriklausomų šaltinių su kiekiais (dažniausiai: lietuviški ar namų patiekalai, kuriems internete tik vienas receptas
  su kiekiais; tinklaraščių kopijos; šaltiniai su kitu būdu ar tik dalimi recepto), sąrašas su priežastimis – `data/verify_failed.json`;
  0 – su 1 šaltiniu iš ankstesnių patikrų. Jie svetainėje pažymėti „Nesulygintas“ arba „Remtasi 1 šaltiniu“.
