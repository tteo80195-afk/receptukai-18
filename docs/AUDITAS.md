# Automatinės receptų patikros ataskaita

Sugeneruota `python3 build/audit.py --write`. Nekeiskite rankomis.

Tai heuristinė patikra: ji randa *įtartinus* receptus, o ne įrodo klaidas. Vidutinės svarbos radiniai
dažnai būna klaidingi aliarmai (pvz., ingredientas žingsnyje pavadintas kitu žodžiu).

Receptų: 797. Su radiniais: 312. Radinių: kritinių 0, didelių 2, vidutinių 444.

| Kodas | Kiekis |
|---|---|
| `ing-nepanaudotas` | 122 |
| `ing-truksta` | 131 |
| `kiekis-druska` | 1 |
| `kiekis-druska-surymas` | 1 |
| `laikas-per-ilgas` | 36 |
| `laikas-suma` | 5 |
| `need-be-eilutes` | 68 |
| `need-truksta` | 80 |
| `veg-alternatyva` | 2 |

## Rizikingiausi ir dažniausiai rodomi (sulyginimo prioritetas)

Prioritetas = radinių balas (kritinė 10, didelė 4, vidutinė 1) + 30 × matomumas.
Matomumas – kokia dalis atsitiktinių „tipinių“ šaldytuvų parodo receptą tarp 24 pirmų.
Receptų, jau sulygintų su ≥2 šaltiniais, prioritetas sumažintas.

| # | Receptas | Šaltinių | Balas | Matomumas | Prioritetas | Radiniai |
|---|---|---|---|---|---|---|
| 1 | Prancūziška svogūnų sriuba (`svogunu-sriuba`) | 0 | 0 | 0.40 | 12.12 |  |
| 2 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 0 | 0 | 0.28 | 8.28 |  |
| 3 | Suomiška vasaros daržovių sriuba (kesäkeitto) (`suomiska-vasaros-darzoviu-sriuba`) | 0 | 0 | 0.26 | 7.8 |  |
| 4 | Bearnezo padažas (Béarnaise) (`bearnezo-padazas`) | 0 | 1 | 0.18 | 6.52 | vidutinė: Žingsniuose minimas „Vynuogės“, bet jo nėra ingredientuose |
| 5 | Imbieriniai sausainiai (pepparkakor) (`imbieriniai-sausainiai`) | 0 | 5 | 0.03 | 5.84 | vidutinė: Bendras laikas 300 min, o žingsniuose nurodyta tik ≈68 min; vidutinė: Ingrediento nėra žingsniuose: „2 a. š. malto imbiero“; vidutinė: Ingrediento nėra žingsniuose: „2 a. š. malto cinamono“ |
| 6 | Raukšlėtos bulvės su mojo padažu (Papas arrugadas) (`papas-arrugadas-su-mojo`) | 0 | 5 | 0.02 | 5.72 | didelė: Druskos ≈103 g (4.6 % visos masės) – gali būti per sūru; vidutinė: Žingsniuose minimas „Maltos paprikos“, bet jo nėra ingredientuose |
| 7 | Olandinis padažas (Hollandaise) (`olandinis-padazas`) | 0 | 0 | 0.19 | 5.64 |  |
| 8 | Madlenos (`madlenos`) | 0 | 0 | 0.19 | 5.64 |  |
| 9 | Trinta pomidorų sriuba (`pomidoru-sriuba`) | 0 | 1 | 0.15 | 5.56 | vidutinė: Žingsniuose minimas „Rūgštynės“, bet jo nėra ingredientuose |
| 10 | Traiškytos keptos bulvės (`traiskytos-keptos-bulves`) | 0 | 0 | 0.18 | 5.4 |  |
| 11 | Pastarnokų ir obuolių sriuba (`pastarnoku-ir-obuoliu-sriuba`) | 0 | 0 | 0.17 | 5.16 |  |
| 12 | Kepti šonkauliai su BBQ padažu (`bbq-sonkauliai`) | 0 | 5 | 0.00 | 5.0 | vidutinė: Ingrediento nėra žingsniuose: „200 g kečupo“; vidutinė: Ingrediento nėra žingsniuose: „50 ml obuolių acto“; vidutinė: Ingrediento nėra žingsniuose: „1 v. š. medaus“ |
| 13 | Trinta morkų sriuba (Potage Crécy) (`potage-crecy`) | 0 | 0 | 0.16 | 4.92 |  |
| 14 | Svogūnų žiedai (`svogunu-ziedai`) | 0 | 2 | 0.10 | 4.88 | vidutinė: Žingsniuose minimas „Grietinėlė“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Alus“, bet jo nėra ingredientuose |
| 15 | Karaliaučiaus kukuliai su kaparėlių padažu (`karaliauciaus-kukuliai`) | 0 | 4 | 0.02 | 4.72 | vidutinė: Ingrediento nėra žingsniuose: „600 g maltos kiaulienos ir jautienos (arba veršienos)“; vidutinė: Žingsniuose minimas „Rūgštynės“, bet jo nėra ingredientuose; vidutinė: Eilutė „600 g maltos kiaulienos ir jautienos (arba veršienos)“ atrodo kaip „Jautiena (troškinimui)“, bet šio produkto nėra žymėse (need) |
| 16 | Jaunos bulvės su sviestu ir krapais (`jaunos-bulves-su-krapais`) | 0 | 0 | 0.16 | 4.68 |  |
| 17 | Bulvių kukuliai (Kartoffelknödel) (`bulviu-kukuliai`) | 0 | 0 | 0.16 | 4.68 |  |
| 18 | Vištienos suvlakis su tzatziki (`vistienos-suvlakis-su-tzatziki`) | 0 | 1 | 0.12 | 4.6 | vidutinė: Ingrediento nėra žingsniuose: „4 pitos paplotėliai (arba tortilijos)“ |
| 19 | Lenkiška krapų sriuba (zupa koperkowa) (`lenkiska-krapu-sriuba`) | 0 | 1 | 0.11 | 4.36 | vidutinė: Vegetariškas tik su daržovių sultiniu: 1,5 l daržovių arba vištienos sultinio |
| 20 | Vokiškos bulvių salotos (`bulviu-salotos`) | 0 | 1 | 0.10 | 4.12 | vidutinė: Eilutė „1 ryšulėlis laiškinių česnakų“ atrodo kaip „Česnakai“, bet šio produkto nėra žymėse (need) |
| 21 | Bulvės „Anna“ (`bulves-ana`) | 0 | 1 | 0.10 | 4.12 | vidutinė: Žingsniuose minimas „Krakmolas“, bet jo nėra ingredientuose |
| 22 | Morengai (`morengai`) | 0 | 1 | 0.10 | 4.12 | vidutinė: Žingsniuose nurodytų laikų suma ≈230 min, o bendras laikas 170 min |
| 23 | Samosos (`samosos`) | 0 | 2 | 0.07 | 4.04 | vidutinė: Eilutė „4 v. š. aliejaus arba lydyto sviesto“ atrodo kaip „Sviestas“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „1 žalia aitrioji paprika“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 24 | Švieži vietnamietiški suktinukai (`sviezi-suktinukai`) | 0 | 4 | 0.00 | 4.0 | vidutinė: Produktų žymė „sojos-padazas“ neranda ingrediento eilutės; vidutinė: Eilutė „200 g kiaulienos šoninės arba sprandinės (vienu gabalu)“ atrodo kaip „Šoninė“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „2 v. š. žemės riešutų sviesto“ atrodo kaip „Sviestas“, bet šio produkto nėra žymėse (need) |
| 25 | Tacos su žuvimi (`zuvies-tacos`) | 0 | 4 | 0.00 | 4.0 | vidutinė: Ingrediento nėra žingsniuose: „180 ml šalto šviesaus alaus (arba gazuoto vandens)“; vidutinė: Žingsniuose minimas „Grietinėlė“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Alus“, bet jo nėra ingredientuose |
| 26 | Acte marinuoti ančiuviai (boquerones en vinagre) (`marinuoti-anciuviai`) | 0 | 4 | 0.00 | 4.0 | didelė: Žingsniuose nurodytų laikų suma ≈3310 min, o bendras laikas 580 min |
| 27 | Kanelonai su malta mėsa (`kanelonai-su-malta-mesa`) | 0 | 4 | 0.00 | 4.0 | vidutinė: Žingsniuose minimas „Grietinė“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Makaronai (spagečiai, penne)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Konservuoti pomidorai / pomidorų padažas“, bet jo nėra ingredientuose |
| 28 | Vokiškos keptos bulvės su šonine (Bratkartoffeln) (`vokiskos-keptos-bulves-su-sonine`) | 0 | 0 | 0.13 | 3.96 |  |
| 29 | Ispaniška bulvių tortilija (`ispaniska-tortilija`) | 0 | 1 | 0.10 | 3.88 | vidutinė: Žingsniuose minimas „Tortilijos“, bet jo nėra ingredientuose |
| 30 | Čevapčičiai (`cevapciciai`) | 0 | 3 | 0.03 | 3.84 | vidutinė: Ingrediento nėra žingsniuose: „750 g maltos jautienos ir kiaulienos mišinio“; vidutinė: Žingsniuose minimas „Malta mėsa (kiaulienos ir jautienos)“, bet jo nėra ingredientuose; vidutinė: Eilutė „750 g maltos jautienos ir kiaulienos mišinio“ atrodo kaip „Kiauliena (sprandinė, mentė)“, bet šio produkto nėra žymėse (need) |
| 31 | Citrinų sorbetas (`citrinu-sorbetas`) | 0 | 0 | 0.13 | 3.84 |  |
| 32 | Bešamelio padažas (`besamelio-padazas`) | 0 | 0 | 0.12 | 3.72 |  |
| 33 | Vištiena su 40 česnako skiltelių (`vistiena-su-40-cesnako-skilteliu`) | 0 | 3 | 0.02 | 3.6 | vidutinė: Ingrediento nėra žingsniuose: „4 čiobrelio šakelės“; vidutinė: Ingrediento nėra žingsniuose: „2 rozmarino šakelės“; vidutinė: Žingsniuose minimas „Sviestas“, bet jo nėra ingredientuose |
| 34 | Angliški skonai (`angliski-skonai`) | 0 | 0 | 0.11 | 3.36 |  |
| 35 | Plėšyta kiauliena (`plesyta-kiauliena`) | 0 | 2 | 0.04 | 3.32 | vidutinė: Produktų žymė „kmynai“ neranda ingrediento eilutės; vidutinė: Eilutė „250 ml obuolių sulčių (arba vandens)“ atrodo kaip „Obuoliai“, bet šio produkto nėra žymėse (need) |
| 36 | Liulia kebabai (`liulia-kebabai`) | 0 | 3 | 0.01 | 3.24 | vidutinė: Žingsniuose minimas „Malta mėsa (kiaulienos ir jautienos)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Dešrelės“, bet jo nėra ingredientuose; vidutinė: Produktų žymė „kmynai“ neranda ingrediento eilutės |
| 37 | Semifredas su skrudintais migdolais (`semifredas-su-migdolais`) | 0 | 2 | 0.04 | 3.2 | vidutinė: Bendras laikas 400 min, o žingsniuose nurodyta tik ≈9 min; vidutinė: Ingrediento nėra žingsniuose: „3 labai švieži kiaušiniai“ |
| 38 | Lašiša pergamente su daržovėmis (`lasisa-pergamente`) | 0 | 1 | 0.07 | 3.16 | vidutinė: Žingsniuose minimas „Ryžiai“, bet jo nėra ingredientuose |
| 39 | Prancūziškas omletas (`omletas`) | 4 | 2 | 0.28 | 3.16 | vidutinė: Produktų žymė „svogunu-laiskai“ neranda ingrediento eilutės; vidutinė: Eilutė „1 a. š. smulkintų laiškinių česnakų (nebūtina)“ atrodo kaip „Česnakai“, bet šio produkto nėra žymėse (need) |
| 40 | Keptas pienas (leche frita) (`keptas-pienas-leche-frita`) | 0 | 1 | 0.07 | 3.16 | vidutinė: Bendras laikas 300 min, o žingsniuose nurodyta tik ≈21 min |
| 41 | Angliškas žuvies apkepas (fish pie) (`angliskas-zuvies-apkepas`) | 0 | 3 | 0.00 | 3.12 | vidutinė: Ingrediento nėra žingsniuose: „400 g menkės filė be odos“; vidutinė: Ingrediento nėra žingsniuose: „200 g šaltai rūkytos lašišos arba rūkytos menkės“; vidutinė: Ingrediento nėra žingsniuose: „žiupsnelis maltų juodųjų pipirų“ |
| 42 | Česnakiniai pievagrybiai (`cesnakiniai-pievagrybiai`) | 0 | 2 | 0.04 | 3.08 | vidutinė: Ingrediento nėra žingsniuose: „0,5 batono (bagetės) patiekti“; vidutinė: Eilutė „1 nedidelė aitrioji paprika (arba žiupsnelis aitriųjų paprikų dribsnių)“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 43 | Itališkos ryžių salotos (`italiskos-ryziu-salotos`) | 0 | 2 | 0.04 | 3.08 | vidutinė: Ingrediento nėra žingsniuose: „1 skardinė (apie 160 g) tuno savo sultyse“; vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose |
| 44 | Bavariškas kiaulienos kepsnys (`bavariskas-kiaulienos-kepsnys`) | 0 | 2 | 0.04 | 3.08 | vidutinė: Žingsniuose minimas „Alus“, bet jo nėra ingredientuose; vidutinė: Produktų žymė „raudonelis“ neranda ingrediento eilutės |
| 45 | Pievagrybių kreminė sriuba (`pievagrybiu-kremine-sriuba`) | 0 | 1 | 0.07 | 3.04 | vidutinė: Vegetariškas tik su daržovių sultiniu: 800 ml daržovių arba vištienos sultinio |
| 46 | Morkos korėjietiškai (`morkos-korejietiskai`) | 0 | 1 | 0.07 | 3.04 | vidutinė: Bendras laikas 280 min, o žingsniuose nurodyta tik ≈15 min |
| 47 | Traškūs pavasariniai suktinukai (`pavasariniai-suktinukai`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Produktų žymė „astrus-padazas“ neranda ingrediento eilutės; vidutinė: Eilutė „50 g stiklinių makaronų“ atrodo kaip „Makaronai (spagečiai, penne)“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „saldaus aitriųjų paprikų padažo patiekimui“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 48 | Nachos su sūriu (`nachos`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Produktų žymė „tortilijos“ neranda ingrediento eilutės; vidutinė: Eilutė „200 g natūralaus skonio kukurūzų traškučių“ atrodo kaip „Kukurūzai“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „40 g marinuotų jalapeno paprikų griežinėlių“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 49 | Jautienos didkepsnis (`jautienos-didkepsnis`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „3 čiobrelių arba 2 rozmarinų šakelės“; vidutinė: Ingrediento nėra žingsniuose: „šviežiai maltų juodųjų pipirų pagal skonį“; vidutinė: Eilutė „2 jautienos didkepsniai (antrekoto arba nugarinės, po 300 g, apie 2,5 cm storio)“ atrodo kaip „Jautiena (troškinimui)“, bet šio produkto nėra žymėse (need) |
| 50 | Uzbekiškas plovas (`plovas`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Produktų žymė „kmynai“ neranda ingrediento eilutės; vidutinė: Eilutė „700 g avienos mentės arba kumpio (galima keisti jautiena)“ atrodo kaip „Kumpis“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „1 džiovinta aitrioji paprika“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 51 | Bifanos – portugališki sumuštiniai su kiauliena (`bifanos`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Produktų žymė „batonas“ neranda ingrediento eilutės; vidutinė: Produktų žymė „astrus-padazas“ neranda ingrediento eilutės; vidutinė: Eilutė „aitriųjų paprikų padažo pagal skonį (nebūtina)“ atrodo kaip „Paprikos“, bet šio produkto nėra žymėse (need) |
| 52 | Veršiena su tuno padažu (Vitello tonnato) (`vitello-tonnato`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Eilutė „4 ančiuvių filė“ atrodo kaip „Antis“, bet šio produkto nėra žymėse (need); vidutinė: Eilutė „3–4 v. š. mėsos virimo sultinio“ atrodo kaip „Sultinys (vištienos / daržovių / jautienos)“, bet šio produkto nėra žymėse (need) |
| 53 | Itališki tuno kotletukai (`tuno-kotletai`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „2 skardinės tuno savo sultyse (apie 300 g nusunkto)“; vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Graikiniai riešutai“, bet jo nėra ingredientuose |
| 54 | Makaronai su tunu ir pomidorais (`makaronai-su-tunu`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „350 g „penne“ arba spagečių“; vidutinė: Žingsniuose minimas „Tunas (konservuotas)“, bet jo nėra ingredientuose; vidutinė: Žingsniuose minimas „Makaronai (spagečiai, penne)“, bet jo nėra ingredientuose |
| 55 | Rigatoni „alla Gricia“ (`rigatoni-alla-gricia`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „350 g „rigatoni“ arba spagečių“; vidutinė: Ingrediento nėra žingsniuose: „70 g smulkiai tarkuoto „Pecorino Romano“ (arba parmezano)“; vidutinė: Žingsniuose minimas „Makaronai (spagečiai, penne)“, bet jo nėra ingredientuose |
| 56 | Bircher müsli – šveicariški mirkyti dribsniai (`bircher-musli`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Bendras laikas 255 min, o žingsniuose nurodyta tik ≈3 min; vidutinė: Ingrediento nėra žingsniuose: „100 g šviežių uogų patiekti“; vidutinė: Produktų žymė „melynes“ neranda ingrediento eilutės |
| 57 | Sausainiai „Grybukai“ (`sausainiai-grybukai`) | 0 | 3 | 0.00 | 3.0 | vidutinė: Ingrediento nėra žingsniuose: „1 a. š. malto cinamono“; vidutinė: Ingrediento nėra žingsniuose: „0,5 a. š. maltų gvazdikėlių“; vidutinė: Ingrediento nėra žingsniuose: „0,5 a. š. malto imbiero“ |
| 58 | Bulvių košės rozetės (Duchesse) (`bulviu-kose-duchesse`) | 0 | 0 | 0.10 | 2.88 |  |
| 59 | Tom Yum su krevetėmis (`tom-yum`) | 0 | 2 | 0.03 | 2.84 | vidutinė: Ingrediento nėra žingsniuose: „200 g pievagrybių arba austrinių kreivabudžių“; vidutinė: Žingsniuose minimas „Rūgštynės“, bet jo nėra ingredientuose |
| 60 | Keptų paprikų ir pomidorų sriuba (`keptu-papriku-ir-pomidoru-sriuba`) | 0 | 1 | 0.06 | 2.8 | vidutinė: Ingrediento nėra žingsniuose: „maltų juodųjų pipirų pagal skonį“ |

## Visi kritiniai ir dideli radiniai

- **Acte marinuoti ančiuviai (boquerones en vinagre)** (`marinuoti-anciuviai`): didelė – Žingsniuose nurodytų laikų suma ≈3310 min, o bendras laikas 580 min
- **Raukšlėtos bulvės su mojo padažu (Papas arrugadas)** (`papas-arrugadas-su-mojo`): didelė – Druskos ≈103 g (4.6 % visos masės) – gali būti per sūru
