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
| 29 | Ispaniškas ryžių pudingas (arroz con leche) (`arroz-con-leche`) | 0 | 0 | 0.02 | 2.6 |  |
| 30 | Frikadelių sriuba (`frikadeliu-sriuba`) | 2 | 0 | 0.02 | 2.58 |  |
| 31 | Cepelinai su mėsa (`cepelinai`) | 5 | 0 | 0.02 | 2.58 |  |
| 32 | Korėjietiška kiaušinio duonelė (gyeran-ppang) (`korejietiska-kiausinio-duonele`) | 2 ✓ | 0 | 0.28 | 2.56 |  |
| 33 | Kogel mogel (`kogel-mogel`) | 3 ✓ | 0 | 0.05 | 2.53 |  |
| 34 | Semifredas su skrudintais migdolais (`semifredas-su-migdolais`) | 3 ✓ | 0 | 0.05 | 2.53 |  |
| 35 | Vištienos sultinys su makaronais (`vistienos-sultinys`) | 3 | 0 | 0.01 | 2.51 |  |
| 36 | Ajvaras (`ajvaras`) | 3 ✓ | 0 | 0.08 | 2.48 |  |
| 37 | Mieliniai kukuliai su slyvų tyre ir aguonomis (Germknödel) (`mieliniai-kukuliai-su-aguonomis`) | 0 | 0 | 0.02 | 2.48 |  |
| 38 | Prancūziškas omletas (`omletas`) | 4 | 0 | 0.27 | 2.45 |  |
| 39 | Vištienos troškinys su bulvėmis ir krapais (`vistienos-troskinys-su-bulvemis`) | 3 ✓ | 0 | 0.00 | 2.44 |  |
| 40 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 2 ✓ | 0 | 0.27 | 2.41 |  |
| 41 | Porų ir bulvių sriuba (`poru-bulviu-sriuba`) | 0 | 0 | 0.08 | 2.4 |  |
| 42 | Pievagrybių kreminė sriuba (`pievagrybiu-kremine-sriuba`) | 0 | 0 | 0.08 | 2.4 |  |
| 43 | Šaltiena (`saltiena`) | 3 ✓ | 0 | 0.00 | 2.4 |  |
| 44 | Balandėliai (`balandeliai`) | 5 | 0 | 0.00 | 2.4 |  |
| 45 | Kepenų blynai (`kepenu-blynai`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 46 | Vištienos maltinukai su grybų padažu (`vistienos-maltinukai-su-grybu-padazu`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 47 | Vištienos kepenėlės grietinės padaže (`vistienos-kepeneles-grietines-padaze`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 48 | Cannoli (`cannoli`) | 0 | 0 | 0.01 | 2.36 |  |
| 49 | Vanilinis pudingas (`vanilinis-pudingas`) | 0 | 0 | 0.01 | 2.36 |  |
| 50 | Briošė (`briose`) | 0 | 0 | 0.01 | 2.36 |  |
| 51 | Močiutės tortas (Torta della nonna) (`mociutes-tortas`) | 0 | 0 | 0.01 | 2.36 |  |
| 52 | Tarta de Santiago – Galisijos migdolų pyragas (`tarta-de-santiago`) | 0 | 0 | 0.01 | 2.36 |  |
| 53 | Huevos rotos – ispaniški kiaušiniai su bulvėmis ir kumpiu (`huevos-rotos`) | 3 ✓ | 0 | 0.09 | 2.29 |  |
| 54 | Zabaionė su uogomis (`zabaione-su-uogomis`) | 3 ✓ | 0 | 0.02 | 2.28 |  |
| 55 | Suomiška vasaros daržovių sriuba (kesäkeitto) (`suomiska-vasaros-darzoviu-sriuba`) | 2 ✓ | 0 | 0.25 | 2.27 |  |
| 56 | Lukumadės – graikiškos medaus spurgytės (`lukumades`) | 0 | 0 | 0.01 | 2.24 |  |
| 57 | Pomidorų tarta su garstyčiomis (`pomidoru-tarta-su-garstyciomis`) | 0 | 0 | 0.01 | 2.24 |  |
| 58 | Baravykų sriuba (`baravyku-sriuba`) | 3 | 0 | 0.08 | 2.22 |  |
| 59 | Velykinė varškės paska (`velykine-varskes-paska`) | 3 ✓ | 0 | 0.01 | 2.21 |  |
| 60 | Bulviniai blynai (`bulviniai-blynai`) | 2 | 0 | 0.14 | 2.2 |  |
| 61 | Jaunos bulvės su sviestu ir krapais (`jaunos-bulves-su-krapais`) | 2 ✓ | 0 | 0.14 | 2.2 |  |
| 62 | Vokiška bulvių sriuba su dešrelėmis (`vokiska-bulviu-sriuba-su-desrelemis`) | 0 | 0 | 0.07 | 2.16 |  |
| 63 | Morkos korėjietiškai (`morkos-korejietiskai`) | 0 | 0 | 0.07 | 2.16 |  |
| 64 | Makaronų salotos (`makaronu-salotos`) | 0 | 0 | 0.07 | 2.16 |  |
| 65 | Švabiški kukuliai su sūriu (Käsespätzle) (`kasespatzle`) | 0 | 0 | 0.07 | 2.16 |  |
| 66 | Ryžių pilavas su sviestu ir svogūnu (`ryziu-pilavas`) | 0 | 0 | 0.07 | 2.16 |  |
| 67 | Vištienos suvlakis su tzatziki (`vistienos-suvlakis-su-tzatziki`) | 2 ✓ | 0 | 0.07 | 2.15 |  |
| 68 | Madlenos (`madlenos`) | 2 ✓ | 0 | 0.17 | 2.15 |  |
| 69 | Šokoladiniai putėsiai (`sokoladiniai-putesiai`) | 4 | 0 | 0.00 | 2.14 |  |
| 70 | Šokoladiniai triufeliai (`triufeliai`) | 0 | 0 | 0.00 | 2.12 |  |
| 71 | Sūrio ir kumpio keksas (`surio-ir-kumpio-keksas`) | 0 | 0 | 0.00 | 2.12 |  |
| 72 | Porų tarta (Flamiche) (`poru-tarta`) | 0 | 0 | 0.00 | 2.12 |  |
| 73 | Tiramisu (`tiramisu`) | 4 | 0 | 0.00 | 2.1 |  |
| 74 | Minkšti kiaušiniai su skrebučių pirštukais (`minksti-kiausiniai-su-skrebuciais`) | 3 ✓ | 0 | 0.06 | 2.08 |  |
| 75 | Kulajda – čekiška grybų sriuba su kiaušiniu (`kulajda`) | 0 | 0 | 0.00 | 2.0 |  |
| 76 | Virtiniai su raugintais kopūstais ir grybais (`virtiniai-su-kopustais-ir-grybais`) | 0 | 0 | 0.00 | 2.0 |  |
| 77 | Crêpes Suzette (`crepes-suzette`) | 0 | 0 | 0.00 | 2.0 |  |
| 78 | Pastel de nata (`pastel-de-nata`) | 0 | 0 | 0.00 | 2.0 |  |
| 79 | Raudonųjų uogų drebučiai (Rote Grütze) (`raudonuju-uogu-drebuciai`) | 0 | 0 | 0.00 | 2.0 |  |
| 80 | Varškės kremas su braškėmis (`varskes-kremas-su-braskemis`) | 0 | 0 | 0.00 | 2.0 |  |
| 81 | Abrikosų kukuliai (Marillenknödel) (`abrikosu-kukuliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 82 | Virtiniai su vyšniomis (vareniki) (`virtiniai-su-vysniomis`) | 0 | 0 | 0.00 | 2.0 |  |
| 83 | Manų putėsiai su spanguolėmis (debesmanna) (`manu-putesiai-su-spanguolemis`) | 0 | 0 | 0.00 | 2.0 |  |
| 84 | Ruginės duonos desertas su spanguolėmis (`rugines-duonos-desertas`) | 0 | 0 | 0.00 | 2.0 |  |
| 85 | Ryžių pudingas su vyšnių padažu (risalamande) (`risalamande`) | 0 | 0 | 0.00 | 2.0 |  |
| 86 | Obuolių žiedai tešloje (`obuoliu-ziedai-tesloje`) | 0 | 0 | 0.00 | 2.0 |  |
| 87 | Varškės kukuliai su džiūvėsėliais (túrógombóc) (`varskes-kukuliai-turogomboc`) | 0 | 0 | 0.00 | 2.0 |  |
| 88 | Bavariškas kremas su aviečių padažu (`bavariskas-kremas`) | 0 | 0 | 0.00 | 2.0 |  |
| 89 | Glaistyti varškės sūreliai (`glaistyti-varskes-sureliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 90 | Daniškas obuolių desertas (æblekage) (`danu-obuoliu-desertas`) | 0 | 0 | 0.00 | 2.0 |  |
| 91 | Karštos avietės su vaniliniais ledais (`karstos-avietes-su-ledais`) | 0 | 0 | 0.00 | 2.0 |  |
| 92 | Šokoladiniai avižinių dribsnių rutuliukai (chokladbollar) (`sokoladiniai-avizu-rutuliukai`) | 0 | 0 | 0.00 | 2.0 |  |
| 93 | Vyšnių klafutis (Clafoutis) (`vysniu-klafutis`) | 0 | 0 | 0.00 | 2.0 |  |
| 94 | Duonos ir sviesto pudingas (`duonos-ir-sviesto-pudingas`) | 0 | 0 | 0.00 | 2.0 |  |
| 95 | Kavos granita su plakta grietinėle (`kavos-granita`) | 0 | 0 | 0.00 | 2.0 |  |
| 96 | Raudonajame vyne virtos kriaušės (`kriauses-raudonajame-vyne`) | 0 | 0 | 0.00 | 2.0 |  |
| 97 | Persikai Melba (Pêche Melba) (`persikai-melba`) | 0 | 0 | 0.00 | 2.0 |  |
| 98 | Vasaros uogų pudingas (Summer pudding) (`vasaros-uogu-pudingas`) | 0 | 0 | 0.00 | 2.0 |  |
| 99 | Kondensuoto pieno karamelinis putėsis (baba de camelo) (`baba-de-camelo`) | 0 | 0 | 0.00 | 2.0 |  |
| 100 | Serradura (portugališkas sausainių ir grietinėlės desertas) (`serradura`) | 0 | 0 | 0.00 | 2.0 |  |
| 101 | Įdaryti kepti persikai (pesche ripiene) (`idaryti-kepti-persikai`) | 0 | 0 | 0.00 | 2.0 |  |
| 102 | Braškės su balzamiko actu ir maskarpone (`braskes-su-balzamiko-actu`) | 0 | 0 | 0.00 | 2.0 |  |
| 103 | Braškių ledai be ledų mašinos (`braskiu-ledai-be-masinos`) | 0 | 0 | 0.00 | 2.0 |  |
| 104 | Macedonia – itališkos vaisių salotos (`macedonia-vaisiu-salotos`) | 0 | 0 | 0.00 | 2.0 |  |
| 105 | Graikiška manų chalva (simigdalenios halvas) (`graikiska-manu-chalva`) | 0 | 0 | 0.00 | 2.0 |  |
| 106 | Aguonų vyniotinis (`aguonu-vyniotinis`) | 1 | 0 | 0.00 | 2.0 |  |
| 107 | Mielinės bandelės su varške (`mielines-bandeles-su-varske`) | 0 | 0 | 0.00 | 2.0 |  |
| 108 | Mielinis slyvų pyragas (Zwetschgenkuchen) (`mielinis-slyvu-pyragas`) | 0 | 0 | 0.00 | 2.0 |  |
| 109 | Bičių įgėlimo pyragas (Bienenstich) (`bienenstich`) | 0 | 0 | 0.00 | 2.0 |  |
| 110 | Vyšnių pyragas su trupinėliais (Kirschstreuselkuchen) (`vysniu-pyragas-su-trupineliais`) | 0 | 0 | 0.00 | 2.0 |  |
| 111 | Marmurinis keksas (Marmorkuchen) (`marmurinis-keksas`) | 0 | 0 | 0.00 | 2.0 |  |
| 112 | Dunojaus bangos (Donauwelle) (`dunojaus-bangos`) | 0 | 0 | 0.00 | 2.0 |  |
| 113 | Vokiškas svogūnų pyragas (Zwiebelkuchen) (`vokiskas-svogunu-pyragas`) | 0 | 0 | 0.00 | 2.0 |  |
| 114 | Linco tortas (Linzer Torte) (`linco-tortas`) | 0 | 0 | 0.00 | 2.0 |  |
| 115 | Vaniliniai riestainėliai (Vanillekipferl) (`vaniliniai-riestaineliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 116 | Mielinės bandelės su uogiene (Buchteln) (`buchteln`) | 0 | 0 | 0.00 | 2.0 |  |
| 117 | Švediškas šokoladinis pyragas (kladdkaka) (`kladdkaka`) | 0 | 0 | 0.00 | 2.0 |  |
| 118 | Švediškos semlos (`svediskos-semlos`) | 0 | 0 | 0.00 | 2.0 |  |
| 119 | Daniškas „svajonių“ pyragas (drømmekage) (`daniskas-svajoniu-pyragas`) | 0 | 0 | 0.00 | 2.0 |  |
| 120 | Viktorijos biskvitas (`viktorijos-biskvitas`) | 0 | 0 | 0.00 | 2.0 |  |

## Patikrinta rankiniu būdu ir pripažinta teisinga

- `idarytos-alyvuoges-allascolana` (laikas-per-ilgas): 30 alyvuogių įdarymas rankomis užtrunka, laikas sulygintas su šaltiniais.
- `kavos-granita` (laikas-per-ilgas): Šaldiklyje masė maišoma kas 30 min. 3–4 kartus – šie laikai skaičiuojami bendrame laike.
- `ramenas` (laikas-suma): Sultinys verda 2 val., o tuo pačiu metu troškinama šoninė ir verdami kiaušiniai – laikai sutampa.

## Visi radiniai


## Visi kritiniai ir dideli radiniai

