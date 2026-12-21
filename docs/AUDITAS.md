# Automatinės receptų patikros ataskaita

Sugeneruota `python3 build/audit.py --write`. Nekeiskite rankomis.

Tai heuristinė patikra: ji randa *įtartinus* receptus, o ne įrodo klaidas. Vidutinės svarbos radiniai
dažnai būna klaidingi aliarmai (pvz., ingredientas žingsnyje pavadintas kitu žodžiu).

Receptų: 859. Su radiniais: 0. Radinių: kritinių 0, didelių 0, vidutinių 0.

| Kodas | Kiekis |
|---|---|

## Rizikingiausi ir dažniausiai rodomi (sulyginimo prioritetas)

Prioritetas = radinių balas (kritinė 10, didelė 4, vidutinė 1) + 30 × matomumas + saugos svoris (žalia žuvis,
konservavimas 6; paukštiena, malta mėsa, kepenėlės, žali kiaušiniai, pupelės 5; kiauliena, jautiena, žuvis 3)
+ 3 lietuviškiems patiekalams + 2 kepiniams ir desertams.
Matomumas – kokia dalis atsitiktinių „tipinių“ šaldytuvų parodo receptą tarp 24 pirmų.
Receptų, jau sulygintų su ≥2 šaltiniais, prioritetas sumažintas.

| # | Receptas | Šaltinių | Balas | Matomumas | Prioritetas | Radiniai |
|---|---|---|---|---|---|---|
| 1 | Įdaryta lydeka (`idaryta-lydeka`) | 0 | 0 | 0.00 | 6.0 |  |
| 2 | Sausainiai „Grybukai“ (`sausainiai-grybukai`) | 0 | 0 | 0.00 | 5.0 |  |
| 3 | Spirgų padažas su grietine (`spirgu-padazas`) | 0 | 0 | 0.05 | 4.56 |  |
| 4 | Krevečių biskas (`kreveciu-biskas`) | 0 | 0 | 0.02 | 3.48 |  |
| 5 | Prancūziška svogūnų sriuba (`svogunu-sriuba`) | 2 ✓ | 0 | 0.38 | 3.46 |  |
| 6 | Charčio (`charco`) | 0 | 0 | 0.01 | 3.24 |  |
| 7 | Marinuoti grybai (`marinuoti-grybai`) | 2 ✓ | 0 | 0.06 | 3.2 |  |
| 8 | Naminis varškės sūris su kmynais (`naminis-varskes-suris`) | 0 | 0 | 0.00 | 3.12 |  |
| 9 | Starkis lenkiškai su kiaušinių ir sviesto padažu (`starkis-lenkiskai`) | 0 | 0 | 0.00 | 3.12 |  |
| 10 | Spagečiai su krevetėmis, česnaku ir čili (`spageciai-su-krevetemis`) | 0 | 0 | 0.00 | 3.12 |  |
| 11 | Fideua – katalonų makaronų paelja su jūros gėrybėmis (`fideua`) | 0 | 0 | 0.00 | 3.12 |  |
| 12 | Olandinis padažas (Hollandaise) (`olandinis-padazas`) | 3 ✓ | 0 | 0.17 | 3.05 |  |
| 13 | Bearnezo padažas (Béarnaise) (`bearnezo-padazas`) | 2 ✓ | 0 | 0.17 | 3.01 |  |
| 14 | Lašinių tepinys su spirgais (smalec) (`smalecas`) | 0 | 0 | 0.00 | 3.0 |  |
| 15 | Raugintų kopūstų salotos (`raugintu-kopustu-salotos`) | 0 | 0 | 0.00 | 3.0 |  |
| 16 | Salotos su kirieškais ir pupelėmis (`salotos-su-kirieskais-ir-pupelemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 17 | Pekino kopūstų salotos su kumpiu (`pekino-kopustu-salotos-su-kumpiu`) | 0 | 0 | 0.00 | 3.0 |  |
| 18 | Bulviniai vėdarai (`vedarai`) | 1 | 0 | 0.00 | 3.0 |  |
| 19 | Kepta kiaulienos nugarinė su obuoliais (`kiaulienos-nugarine-su-obuoliais`) | 0 | 0 | 0.00 | 3.0 |  |
| 20 | Upėtakis su migdolais (`upetakis-su-migdolais`) | 0 | 0 | 0.00 | 3.0 |  |
| 21 | Hamburgo žuvies keptuvė (Pannfisch) (`hamburgo-zuvies-keptuve`) | 0 | 0 | 0.00 | 3.0 |  |
| 22 | Troškinti kalmarai su pomidorais (`troskinti-kalmarai-su-pomidorais`) | 0 | 0 | 0.00 | 3.0 |  |
| 23 | Grikiai pirkliškai su kiauliena (`grikiai-pirkliskai`) | 0 | 0 | 0.00 | 3.0 |  |
| 24 | Troškinti šviežieji kopūstai (`troskinti-sviezi-kopustai`) | 0 | 0 | 0.00 | 3.0 |  |
| 25 | Varškė su grietine, ridikėliais ir svogūnų laiškais (`varske-su-grietine-ir-ridikeliais`) | 0 | 0 | 0.00 | 3.0 |  |
| 26 | Karšti sumuštiniai su kumpiu, pomidorais ir sūriu (`karsti-sumustiniai-su-kumpiu`) | 0 | 0 | 0.00 | 3.0 |  |
| 27 | Maltinukai (`maltinukai`) | 2 | 0 | 0.04 | 2.76 |  |
| 28 | Tagliatelle su baravykais (`tagliatelle-su-baravykais`) | 0 | 0 | 0.02 | 2.6 |  |
| 29 | Frikadelių sriuba (`frikadeliu-sriuba`) | 2 | 0 | 0.02 | 2.58 |  |
| 30 | Cepelinai su mėsa (`cepelinai`) | 5 | 0 | 0.02 | 2.58 |  |
| 31 | Korėjietiška kiaušinio duonelė (gyeran-ppang) (`korejietiska-kiausinio-duonele`) | 2 ✓ | 0 | 0.28 | 2.56 |  |
| 32 | Kogel mogel (`kogel-mogel`) | 3 ✓ | 0 | 0.05 | 2.53 |  |
| 33 | Semifredas su skrudintais migdolais (`semifredas-su-migdolais`) | 3 ✓ | 0 | 0.05 | 2.53 |  |
| 34 | Vištienos sultinys su makaronais (`vistienos-sultinys`) | 3 | 0 | 0.01 | 2.51 |  |
| 35 | Ajvaras (`ajvaras`) | 3 ✓ | 0 | 0.08 | 2.48 |  |
| 36 | Prancūziškas omletas (`omletas`) | 4 | 0 | 0.27 | 2.45 |  |
| 37 | Vištienos troškinys su bulvėmis ir krapais (`vistienos-troskinys-su-bulvemis`) | 3 ✓ | 0 | 0.00 | 2.44 |  |
| 38 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 2 ✓ | 0 | 0.27 | 2.41 |  |
| 39 | Šaltiena (`saltiena`) | 3 ✓ | 0 | 0.00 | 2.4 |  |
| 40 | Balandėliai (`balandeliai`) | 5 | 0 | 0.00 | 2.4 |  |
| 41 | Kepenų blynai (`kepenu-blynai`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 42 | Vištienos maltinukai su grybų padažu (`vistienos-maltinukai-su-grybu-padazu`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 43 | Vištienos kepenėlės grietinės padaže (`vistienos-kepeneles-grietines-padaze`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 44 | Cannoli (`cannoli`) | 0 | 0 | 0.01 | 2.36 |  |
| 45 | Močiutės tortas (Torta della nonna) (`mociutes-tortas`) | 0 | 0 | 0.01 | 2.36 |  |
| 46 | Huevos rotos – ispaniški kiaušiniai su bulvėmis ir kumpiu (`huevos-rotos`) | 3 ✓ | 0 | 0.09 | 2.29 |  |
| 47 | Zabaionė su uogomis (`zabaione-su-uogomis`) | 3 ✓ | 0 | 0.02 | 2.28 |  |
| 48 | Suomiška vasaros daržovių sriuba (kesäkeitto) (`suomiska-vasaros-darzoviu-sriuba`) | 2 ✓ | 0 | 0.25 | 2.27 |  |
| 49 | Pomidorų tarta su garstyčiomis (`pomidoru-tarta-su-garstyciomis`) | 0 | 0 | 0.01 | 2.24 |  |
| 50 | Baravykų sriuba (`baravyku-sriuba`) | 3 | 0 | 0.08 | 2.22 |  |
| 51 | Velykinė varškės paska (`velykine-varskes-paska`) | 3 ✓ | 0 | 0.01 | 2.21 |  |
| 52 | Bulviniai blynai (`bulviniai-blynai`) | 2 | 0 | 0.14 | 2.2 |  |
| 53 | Jaunos bulvės su sviestu ir krapais (`jaunos-bulves-su-krapais`) | 2 ✓ | 0 | 0.14 | 2.2 |  |
| 54 | Makaronų salotos (`makaronu-salotos`) | 0 | 0 | 0.07 | 2.16 |  |
| 55 | Ryžių pilavas su sviestu ir svogūnu (`ryziu-pilavas`) | 0 | 0 | 0.07 | 2.16 |  |
| 56 | Vištienos suvlakis su tzatziki (`vistienos-suvlakis-su-tzatziki`) | 2 ✓ | 0 | 0.07 | 2.15 |  |
| 57 | Madlenos (`madlenos`) | 2 ✓ | 0 | 0.17 | 2.15 |  |
| 58 | Šokoladiniai putėsiai (`sokoladiniai-putesiai`) | 4 | 0 | 0.00 | 2.14 |  |
| 59 | Tiramisu (`tiramisu`) | 4 | 0 | 0.00 | 2.1 |  |
| 60 | Minkšti kiaušiniai su skrebučių pirštukais (`minksti-kiausiniai-su-skrebuciais`) | 3 ✓ | 0 | 0.06 | 2.08 |  |
| 61 | Kulajda – čekiška grybų sriuba su kiaušiniu (`kulajda`) | 0 | 0 | 0.00 | 2.0 |  |
| 62 | Virtiniai su raugintais kopūstais ir grybais (`virtiniai-su-kopustais-ir-grybais`) | 0 | 0 | 0.00 | 2.0 |  |
| 63 | Virtiniai su vyšniomis (vareniki) (`virtiniai-su-vysniomis`) | 0 | 0 | 0.00 | 2.0 |  |
| 64 | Manų putėsiai su spanguolėmis (debesmanna) (`manu-putesiai-su-spanguolemis`) | 0 | 0 | 0.00 | 2.0 |  |
| 65 | Obuolių žiedai tešloje (`obuoliu-ziedai-tesloje`) | 0 | 0 | 0.00 | 2.0 |  |
| 66 | Glaistyti varškės sūreliai (`glaistyti-varskes-sureliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 67 | Raudonajame vyne virtos kriaušės (`kriauses-raudonajame-vyne`) | 0 | 0 | 0.00 | 2.0 |  |
| 68 | Įdaryti kepti persikai (pesche ripiene) (`idaryti-kepti-persikai`) | 0 | 0 | 0.00 | 2.0 |  |
| 69 | Braškės su balzamiko actu ir maskarpone (`braskes-su-balzamiko-actu`) | 0 | 0 | 0.00 | 2.0 |  |
| 70 | Graikiška manų chalva (simigdalenios halvas) (`graikiska-manu-chalva`) | 0 | 0 | 0.00 | 2.0 |  |
| 71 | Aguonų vyniotinis (`aguonu-vyniotinis`) | 1 | 0 | 0.00 | 2.0 |  |
| 72 | Bičių įgėlimo pyragas (Bienenstich) (`bienenstich`) | 0 | 0 | 0.00 | 2.0 |  |
| 73 | Vokiškas svogūnų pyragas (Zwiebelkuchen) (`vokiskas-svogunu-pyragas`) | 0 | 0 | 0.00 | 2.0 |  |
| 74 | Vaniliniai riestainėliai (Vanillekipferl) (`vaniliniai-riestaineliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 75 | Airiška sodos duona (`airiska-sodos-duona`) | 0 | 0 | 0.00 | 2.0 |  |
| 76 | Kriaušių ir migdolų tarta (`kriausiu-ir-migdolu-tarta`) | 0 | 0 | 0.00 | 2.0 |  |
| 77 | Velykų pyragas su špinatais ir rikota (Torta pasqualina) (`velyku-pyragas-su-spinatais-ir-rikota`) | 0 | 0 | 0.00 | 2.0 |  |
| 78 | Menemen – turkiška kiaušinienė (`menemen`) | 0 | 0 | 0.06 | 1.92 |  |
| 79 | Kiaušinis duonos skylėje (`kiausinis-duonos-skyleje`) | 0 | 0 | 0.06 | 1.92 |  |
| 80 | Mažai sūdyti agurkai (`mazai-sudyti-agurkai`) | 2 ✓ | 0 | 0.01 | 1.91 |  |
| 81 | Orkaitėje kepta višta (`kepta-vista`) | 4 | 0 | 0.04 | 1.9 |  |
| 82 | Mušti jautienos kepsniai su svogūnais (`musti-jautienos-kepsniai`) | 2 ✓ | 0 | 0.01 | 1.87 |  |
| 83 | Naminė duonos gira (`duonos-gira`) | 3 ✓ | 0 | 0.01 | 1.87 |  |
| 84 | Koldūnai su mėsa (`koldunai`) | 2 | 0 | 0.04 | 1.86 |  |
| 85 | Skruzdėlynas (`skruzdelynas`) | 2 ✓ | 0 | 0.04 | 1.86 |  |
| 86 | Kiaušinių punšas (eggnog) (`eggnog`) | 2 ✓ | 0 | 0.04 | 1.86 |  |
| 87 | Ceviche (`ceviche`) | 5 | 0 | 0.00 | 1.84 |  |
| 88 | Žuvies kotletai (`zuvies-kotletai`) | 2 ✓ | 0 | 0.00 | 1.84 |  |
| 89 | Čevapčičiai (`cevapciciai`) | 4 ✓ | 0 | 0.04 | 1.82 |  |
| 90 | Raugintų kopūstų sriuba (`raugintu-kopustu-sriuba`) | 4 | 0 | 0.00 | 1.8 |  |
| 91 | Žirnių sriuba su rūkytais šonkauliais (`zirniu-sriuba`) | 2 | 0 | 0.00 | 1.8 |  |
| 92 | Samosos (`samosos`) | 0 | 0 | 0.06 | 1.8 |  |
| 93 | Jautienos tartaras (`jautienos-tartaras`) | 4 | 0 | 0.00 | 1.8 |  |
| 94 | Lašišos tartaras (`lasisos-tartaras`) | 3 ✓ | 0 | 0.00 | 1.8 |  |
| 95 | Kiaulienos karbonadas (`karbonadas`) | 3 | 0 | 0.00 | 1.8 |  |
| 96 | Kiaulienos ritinys su džiovintomis slyvomis (`kiaulienos-ritinys-su-slyvomis`) | 2 ✓ | 0 | 0.00 | 1.8 |  |
| 97 | Kiaulienos šonkauliai, troškinti su raugintais kopūstais (`sonkauliai-su-raugintais-kopustais`) | 2 ✓ | 0 | 0.00 | 1.8 |  |
| 98 | Troškinta jautiena su džiovintomis slyvomis (`troskinta-jautiena-su-slyvomis`) | 2 ✓ | 0 | 0.00 | 1.8 |  |
| 99 | Gravlaksas (`gravlaksas`) | 4 | 0 | 0.00 | 1.8 |  |
| 100 | Maki sušiai (`maki-susiai`) | 4 | 0 | 0.00 | 1.8 |  |
| 101 | Poke dubenėlis su lašiša (`poke`) | 4 | 0 | 0.00 | 1.8 |  |
| 102 | Tuno tataki (`tuno-tataki`) | 4 | 0 | 0.00 | 1.8 |  |
| 103 | Keptas karpis (`keptas-karpis`) | 2 ✓ | 0 | 0.00 | 1.8 |  |
| 104 | Acte marinuoti ančiuviai (boquerones en vinagre) (`marinuoti-anciuviai`) | 4 ✓ | 0 | 0.00 | 1.8 |  |
| 105 | Ūkininko pusryčiai – vokiška bulvių ir kiaušinių keptuvė (`ukininko-pusryciai`) | 0 | 0 | 0.06 | 1.8 |  |
| 106 | Empanados su jautiena (`empanados`) | 3 ✓ | 0 | 0.03 | 1.79 |  |
| 107 | Žagarėliai (`zagareliai`) | 4 | 0 | 0.03 | 1.79 |  |
| 108 | Čeburekai (`ceburekai`) | 4 | 0 | 0.02 | 1.72 |  |
| 109 | Vištiena „Piccata“ su citrina ir kaparėliais (`vistiena-piccata`) | 3 ✓ | 0 | 0.02 | 1.72 |  |
| 110 | Vištiena su 40 česnako skiltelių (`vistiena-su-40-cesnako-skilteliu`) | 3 ✓ | 0 | 0.02 | 1.72 |  |
| 111 | Obuolių pyragas (`obuoliu-pyragas`) | 3 | 0 | 0.02 | 1.72 |  |
| 112 | Trinta pomidorų sriuba (`pomidoru-sriuba`) | 2 ✓ | 0 | 0.19 | 1.69 |  |
| 113 | Kastilietiška česnakų sriuba (Sopa de ajo) (`sopa-de-ajo`) | 0 | 0 | 0.06 | 1.68 |  |
| 114 | Vaterzojus (Gento vištienos sriuba) (`vaterzojus`) | 3 ✓ | 0 | 0.02 | 1.68 |  |
| 115 | Švediški mėsos kukuliai (`svediski-kukuliai`) | 3 ✓ | 0 | 0.02 | 1.68 |  |
| 116 | Karaliaučiaus kukuliai su kaparėlių padažu (`karaliauciaus-kukuliai`) | 3 ✓ | 0 | 0.02 | 1.68 |  |
| 117 | Ispaniška česnakinė vištiena (Pollo al ajillo) (`pollo-al-ajillo`) | 3 ✓ | 0 | 0.02 | 1.68 |  |
| 118 | Obuolių sūris (`obuoliu-suris`) | 2 ✓ | 0 | 0.02 | 1.68 |  |
| 119 | Netikras zuikis (`netikras-zuikis`) | 3 ✓ | 0 | 0.02 | 1.64 |  |
| 120 | Kiaulienos šašlykai (`saslykai`) | 3 | 0 | 0.08 | 1.62 |  |

## Patikrinta rankiniu būdu ir pripažinta teisinga

- `idarytos-alyvuoges-allascolana` (laikas-per-ilgas): 30 alyvuogių įdarymas rankomis užtrunka, laikas sulygintas su šaltiniais.
- `kavos-granita` (laikas-per-ilgas): Šaldiklyje masė maišoma kas 30 min. 3–4 kartus – šie laikai skaičiuojami bendrame laike.
- `ramenas` (laikas-suma): Sultinys verda 2 val., o tuo pačiu metu troškinama šoninė ir verdami kiaušiniai – laikai sutampa.

## Visi radiniai


## Visi kritiniai ir dideli radiniai

