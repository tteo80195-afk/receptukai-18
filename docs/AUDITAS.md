# Automatinės receptų patikros ataskaita

Sugeneruota `python3 build/audit.py --write`. Nekeiskite rankomis.

Tai heuristinė patikra: ji randa *įtartinus* receptus, o ne įrodo klaidas. Vidutinės svarbos radiniai
dažnai būna klaidingi aliarmai (pvz., ingredientas žingsnyje pavadintas kitu žodžiu).

Receptų: 797. Su radiniais: 294. Radinių: kritinių 0, didelių 1, vidutinių 402.

| Kodas | Kiekis |
|---|---|
| `ing-nepanaudotas` | 103 |
| `ing-truksta` | 126 |
| `kiekis-druska` | 1 |
| `kiekis-druska-surymas` | 1 |
| `laikas-per-ilgas` | 37 |
| `laikas-suma` | 4 |
| `need-be-eilutes` | 57 |
| `need-truksta` | 73 |
| `veg-alternatyva` | 1 |

## Rizikingiausi ir dažniausiai rodomi (sulyginimo prioritetas)

Prioritetas = radinių balas (kritinė 10, didelė 4, vidutinė 1) + 30 × matomumas.
Matomumas – kokia dalis atsitiktinių „tipinių“ šaldytuvų parodo receptą tarp 24 pirmų.
Receptų, jau sulygintų su ≥2 šaltiniais, prioritetas sumažintas.

| # | Receptas | Šaltinių | Balas | Matomumas | Prioritetas | Radiniai |
|---|---|---|---|---|---|---|
| 1 | Prancūziška svogūnų sriuba (`svogunu-sriuba`) | 0 | 0 | 0.39 | 11.76 |  |
| 2 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 0 | 0 | 0.27 | 8.16 |  |
| 3 | Suomiška vasaros daržovių sriuba (kesäkeitto) (`suomiska-vasaros-darzoviu-sriuba`) | 0 | 0 | 0.26 | 7.68 |  |
| 4 | Raukšlėtos bulvės su mojo padažu (Papas arrugadas) (`papas-arrugadas-su-mojo`) | 0 | 5 | 0.04 | 6.32 | didelė: Druskos ≈103 g (4.6 % visos masės) – gali būti per sūru; vidutinė: Žingsniuose minimas „Maltos paprikos“, bet jo nėra ingredientuose |
| 5 | Imbieriniai sausainiai (pepparkakor) (`imbieriniai-sausainiai`) | 0 | 5 | 0.03 | 5.84 | vidutinė: Bendras laikas 360 min, o žingsniuose nurodyta tik ≈68 min; vidutinė: Ingrediento nėra žingsniuose: „2 a. š. malto imbiero“; vidutinė: Ingrediento nėra žingsniuose: „2 a. š. malto cinamono“ |
| 6 | Svogūnų žiedai (`svogunu-ziedai`) | 0 | 2 | 0.12 | 5.6 | vidutinė: Žingsniuose minimas „Grietinėlė“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Alus“, bet jo nėra ingredientuose |
| 7 | Pastarnokų ir obuolių sriuba (`pastarnoku-ir-obuoliu-sriuba`) | 0 | 0 | 0.18 | 5.52 |  |
| 8 | Madlenos (`madlenos`) | 0 | 0 | 0.18 | 5.52 |  |
| 9 | Trinta pomidorų sriuba (`pomidoru-sriuba`) | 0 | 1 | 0.15 | 5.44 | vidutinė: Žingsniuose minimas „Rūgštynės“, bet jo nėra ingredientuose |
| 10 | Trinta morkų sriuba (Potage Crécy) (`potage-crecy`) | 0 | 0 | 0.18 | 5.28 |  |
| 11 | Traiškytos keptos bulvės (`traiskytos-keptos-bulves`) | 0 | 0 | 0.18 | 5.28 |  |
| 12 | Bulvių kukuliai (Kartoffelknödel) (`bulviu-kukuliai`) | 0 | 0 | 0.17 | 5.16 |  |
| 13 | Jaunos bulvės su sviestu ir krapais (`jaunos-bulves-su-krapais`) | 0 | 0 | 0.16 | 4.68 |  |
| 14 | Vokiškos keptos bulvės su šonine (Bratkartoffeln) (`vokiskos-keptos-bulves-su-sonine`) | 0 | 0 | 0.14 | 4.2 |  |
| 15 | Vokiškos bulvių salotos (`bulviu-salotos`) | 0 | 1 | 0.10 | 4.12 | vidutinė: Eilutė „1 ryšulėlis laiškinių česnakų“ atrodo kaip „Česnakai“, bet šio produkto nėra žymėse (need) |
| 16 | Bulvės „Anna“ (`bulves-ana`) | 0 | 1 | 0.10 | 4.12 | vidutinė: Žingsniuose minimas „Krakmolas“, bet jo nėra ingredientuose |
| 17 | Švieži vietnamietiški suktinukai (`sviezi-suktinukai`) | 0 | 4 | 0.00 | 4.0 | vidutinė: Produktų žymė „sojos-padazas“ neranda ingrediento eilutės; vidutinė: Eilutė „200 g kiaulienos šoninės arba sprandinės (vienu gabalu)“ atrodo kaip „Šoninė“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „2 v. š. žemės riešutų sviesto“ atrodo kaip „Sviestas“, bet šio produkto nėra žymėse (need) |
| 18 | Tacos su žuvimi (`zuvies-tacos`) | 0 | 4 | 0.00 | 4.0 | vidutinė: Ingrediento nėra žingsniuose: „180 ml šalto šviesaus alaus (arba gazuoto vandens)“; vidutinė: Žingsniuose minimas „Grietinėlė“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Alus“, bet jo nėra ingredientuose |
| 19 | Kanelonai su malta mėsa (`kanelonai-su-malta-mesa`) | 0 | 4 | 0.00 | 4.0 | vidutinė: Žingsniuose minimas „Grietinė“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Makaronai (spagečiai, penne)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Konservuoti pomidorai / pomidorų padažas“, bet jo nėra ingredientuose |
| 20 | Morengai (`morengai`) | 0 | 1 | 0.10 | 4.0 | vidutinė: Žingsniuose nurodytų laikų suma ≈230 min, o bendras laikas 170 min |
| 21 | Ispaniška bulvių tortilija (`ispaniska-tortilija`) | 0 | 1 | 0.10 | 3.88 | vidutinė: Žingsniuose minimas „Tortilijos“, bet jo nėra ingredientuose |
| 22 | Bešamelio padažas (`besamelio-padazas`) | 0 | 0 | 0.12 | 3.72 |  |
| 23 | Citrinų sorbetas (`citrinu-sorbetas`) | 0 | 0 | 0.12 | 3.72 |  |
| 24 | Lenkiška krapų sriuba (zupa koperkowa) (`lenkiska-krapu-sriuba`) | 0 | 0 | 0.12 | 3.6 |  |
| 25 | Keptų paprikų ir pomidorų sriuba (`keptu-papriku-ir-pomidoru-sriuba`) | 0 | 1 | 0.08 | 3.52 | vidutinė: Ingrediento nėra žingsniuose: „maltų juodųjų pipirų pagal skonį“ |
| 26 | Angliški skonai (`angliski-skonai`) | 0 | 0 | 0.12 | 3.48 |  |
| 27 | Česnakiniai pievagrybiai (`cesnakiniai-pievagrybiai`) | 0 | 2 | 0.04 | 3.2 | vidutinė: Ingrediento nėra žingsniuose: „0,5 batono (bagetės) patiekti“; vidutinė: Eilutė „1 nedidelė aitrioji paprika (arba žiupsnelis aitriųjų paprikų dribsnių)“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 28 | Morkos korėjietiškai (`morkos-korejietiskai`) | 0 | 1 | 0.07 | 3.16 | vidutinė: Bendras laikas 280 min, o žingsniuose nurodyta tik ≈15 min |
| 29 | Prancūziškas omletas (`omletas`) | 4 | 2 | 0.28 | 3.16 | vidutinė: Produktų žymė „svogunu-laiskai“ neranda ingrediento eilutės; vidutinė: Eilutė „1 a. š. smulkintų laiškinių česnakų (nebūtina)“ atrodo kaip „Česnakai“, bet šio produkto nėra žymėse (need) |
| 30 | Bifanos – portugališki sumuštiniai su kiauliena (`bifanos`) | 0 | 3 | 0.00 | 3.12 | vidutinė: Produktų žymė „batonas“ neranda ingrediento eilutės; vidutinė: Produktų žymė „astrus-padazas“ neranda ingrediento eilutės; vidutinė: Eilutė „aitriųjų paprikų padažo pagal skonį (nebūtina)“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 31 | Itališkos ryžių salotos (`italiskos-ryziu-salotos`) | 0 | 2 | 0.04 | 3.08 | vidutinė: Ingrediento nėra žingsniuose: „1 skardinė (apie 160 g) tuno savo sultyse“; vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose |
| 32 | Pievagrybių kreminė sriuba (`pievagrybiu-kremine-sriuba`) | 0 | 1 | 0.07 | 3.04 | vidutinė: Vegetariškas tik su daržovių sultiniu: 800 ml daržovių arba vištienos sultinio |
| 33 | Keptas pienas (leche frita) (`keptas-pienas-leche-frita`) | 0 | 1 | 0.07 | 3.04 | vidutinė: Bendras laikas 300 min, o žingsniuose nurodyta tik ≈21 min |
| 34 | Nachos su sūriu (`nachos`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Produktų žymė „tortilijos“ neranda ingrediento eilutės; vidutinė: Eilutė „200 g natūralaus skonio kukurūzų traškučių“ atrodo kaip „Kukurūzai“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „40 g marinuotų jalapeno paprikų griežinėlių“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 35 | Veršiena su tuno padažu (Vitello tonnato) (`vitello-tonnato`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Eilutė „4 ančiuvių filė“ atrodo kaip „Antis“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „3–4 v. š. mėsos virimo sultinio“ atrodo kaip „Sultinys (vištienos / daržovių / jautienos)“, bet šio produkto nėra žymėse (need) |
| 36 | Angliškas žuvies apkepas (fish pie) (`angliskas-zuvies-apkepas`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „400 g menkės filė be odos“; vidutinė: Ingrediento nėra žingsniuose: „200 g šaltai rūkytos lašišos arba rūkytos menkės“; vidutinė: Ingrediento nėra žingsniuose: „žiupsnelis maltų juodųjų pipirų“ |
| 37 | Itališki tuno kotletukai (`tuno-kotletai`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „2 skardinės tuno savo sultyse (apie 300 g nusunkto)“; vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Graikiniai riešutai“, bet jo nėra ingredientuose |
| 38 | Makaronai su tunu ir pomidorais (`makaronai-su-tunu`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „350 g „penne“ arba spagečių“; vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Makaronai (spagečiai, penne)“, bet jo nėra ingredientuose |
| 39 | Rigatoni „alla Gricia“ (`rigatoni-alla-gricia`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „350 g „rigatoni“ arba spagečių“; vidutinė: Ingrediento nėra žingsniuose: „70 g smulkiai tarkuoto „Pecorino Romano“ (arba parmezano)“; vidutinė: Žingsniuose minimas „Makaronai (spagečiai, penne)“, bet jo nėra ingredientuose |
| 40 | Bircher müsli – šveicariški mirkyti dribsniai (`bircher-musli`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Bendras laikas 255 min, o žingsniuose nurodyta tik ≈3 min; vidutinė: Ingrediento nėra žingsniuose: „100 g šviežių uogų patiekti“; vidutinė: Produktų žymė „melynes“ neranda ingrediento eilutės |
| 41 | Marinuotas jautienos kepsnys (Sauerbraten) (`marinuotas-jautienos-kepsnys`) | 0 | 2 | 0.03 | 2.96 | vidutinė: Žingsniuose minimas „Rūgštynės“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Vynuogės“, bet jo nėra ingredientuose |
| 42 | Bulvių košės rozetės (Duchesse) (`bulviu-kose-duchesse`) | 0 | 0 | 0.10 | 2.88 |  |
| 43 | Liulia kebabai (`liulia-kebabai`) | 0 | 2 | 0.03 | 2.84 | vidutinė: Žingsniuose minimas „Malta mėsa (kiaulienos ir jautienos)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Dešrelės“, bet jo nėra ingredientuose |
| 44 | Liptaueris – paprikinė varškės užtepėlė (`liptaueris`) | 0 | 0 | 0.09 | 2.76 |  |
| 45 | Kepta feta su medumi ir čiobreliais (`kepta-feta-su-medumi`) | 0 | 0 | 0.09 | 2.76 |  |
| 46 | Velsietiškas sūrio skrebutis (Welsh rarebit) (`welsh-rarebit`) | 0 | 2 | 0.02 | 2.72 | vidutinė: Ingrediento nėra žingsniuose: „80 ml tamsaus alaus (arba pieno)“; vidutinė: Žingsniuose minimas „Alus“, bet jo nėra ingredientuose |
| 47 | Kataplana su jūros gėrybėmis ir dešra (`kataplana`) | 0 | 1 | 0.06 | 2.68 | vidutinė: Ingrediento nėra žingsniuose: „3 v. š. kapotų kalendrų arba petražolių“ |
| 48 | Spirgų padažas su grietine (`spirgu-padazas`) | 0 | 1 | 0.06 | 2.68 | vidutinė: Ingrediento nėra žingsniuose: „maltų juodųjų pipirų pagal skonį“ |
| 49 | Huevos rotos – ispaniški kiaušiniai su bulvėmis ir kumpiu (`huevos-rotos`) | 0 | 0 | 0.09 | 2.64 |  |
| 50 | Marmitako – baskiškas tuno ir bulvių troškinys (`marmitako`) | 0 | 2 | 0.02 | 2.6 | vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Krakmolas“, bet jo nėra ingredientuose |
| 51 | Samosos (`samosos`) | 0 | 1 | 0.05 | 2.56 | vidutinė: Eilutė „1 žalia aitrioji paprika“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 52 | Kiaušinių salotos (`kiausiniu-salotos`) | 0 | 1 | 0.05 | 2.56 | vidutinė: Eilutė „žiupsnelis maltų saldžiųjų paprikų“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 53 | Tom Yum su krevetėmis (`tom-yum`) | 0 | 2 | 0.02 | 2.48 | vidutinė: Ingrediento nėra žingsniuose: „200 g pievagrybių arba austrinių kreivabudžių“; vidutinė: Žingsniuose minimas „Rūgštynės“, bet jo nėra ingredientuose |
| 54 | Švabiški kukuliai su sūriu (Käsespätzle) (`kasespatzle`) | 0 | 0 | 0.08 | 2.4 |  |
| 55 | Lašiša pergamente su daržovėmis (`lasisa-pergamente`) | 0 | 1 | 0.04 | 2.32 | vidutinė: Žingsniuose minimas „Ryžiai“, bet jo nėra ingredientuose |
| 56 | Kaiserschmarrn – austriškas plėšytas blynas (`kaiserschmarrn`) | 0 | 1 | 0.04 | 2.32 | vidutinė: Ingrediento nėra žingsniuose: „4 kiaušiniai“ |
| 57 | Groningeno garstyčių sriuba (`groningeno-garstyciu-sriuba`) | 0 | 0 | 0.08 | 2.28 |  |
| 58 | Citrininis posetas (Lemon posset) (`citrininis-posetas`) | 0 | 1 | 0.04 | 2.2 | vidutinė: Ingrediento nėra žingsniuose: „150 g šviežių aviečių arba mėlynių patiekti“ |
| 59 | Gaspačas (`gaspacas`) | 0 | 0 | 0.07 | 2.16 |  |
| 60 | Česnakų sriuba (česnečka) (`cesnaku-sriuba-cesnecka`) | 0 | 0 | 0.07 | 2.16 |  |

## Visi kritiniai ir dideli radiniai

- **Raukšlėtos bulvės su mojo padažu (Papas arrugadas)** (`papas-arrugadas-su-mojo`): didelė – Druskos ≈103 g (4.6 % visos masės) – gali būti per sūru
