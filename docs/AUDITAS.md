# Automatinės receptų patikros ataskaita

Sugeneruota `python3 build/audit.py --write`. Nekeiskite rankomis.

Tai heuristinė patikra: ji randa *įtartinus* receptus, o ne įrodo klaidas. Vidutinės svarbos radiniai
dažnai būna klaidingi aliarmai (pvz., ingredientas žingsnyje pavadintas kitu žodžiu).

Receptų: 857. Su radiniais: 0. Radinių: kritinių 0, didelių 0, vidutinių 0.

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
| 3 | Spirgų padažas su grietine (`spirgu-padazas`) | 0 | 0 | 0.06 | 4.92 |  |
| 4 | Spagečiai su jūros gėrybėmis (allo scoglio) (`spageciai-allo-scoglio`) | 0 | 0 | 0.02 | 3.6 |  |
| 5 | Prancūziška svogūnų sriuba (`svogunu-sriuba`) | 2 ✓ | 0 | 0.39 | 3.53 |  |
| 6 | Gaspačas (`gaspacas`) | 0 | 0 | 0.12 | 3.48 |  |
| 7 | Kepta feta su medumi ir čiobreliais (`kepta-feta-su-medumi`) | 0 | 0 | 0.12 | 3.48 |  |
| 8 | Krevečių biskas (`kreveciu-biskas`) | 0 | 0 | 0.01 | 3.36 |  |
| 9 | Spagečiai su krevetėmis, česnaku ir čili (`spageciai-su-krevetemis`) | 0 | 0 | 0.01 | 3.36 |  |
| 10 | Fideua – katalonų makaronų paelja su jūros gėrybėmis (`fideua`) | 0 | 0 | 0.01 | 3.36 |  |
| 11 | Marinuoti grybai (`marinuoti-grybai`) | 2 ✓ | 0 | 0.05 | 3.13 |  |
| 12 | Tonkatsu (`tonkatsu`) | 0 | 0 | 0.00 | 3.12 |  |
| 13 | Veršiena „Saltimbocca“ (`versiena-saltimbocca`) | 0 | 0 | 0.00 | 3.12 |  |
| 14 | Žuvis graikiškai (ryba po grecku) (`zuvis-graikiskai`) | 0 | 0 | 0.00 | 3.12 |  |
| 15 | Starkis lenkiškai su kiaušinių ir sviesto padažu (`starkis-lenkiskai`) | 0 | 0 | 0.00 | 3.12 |  |
| 16 | Imbieriniai sausainiai (pepparkakor) (`imbieriniai-sausainiai`) | 0 | 0 | 0.04 | 3.08 |  |
| 17 | Olandinis padažas (Hollandaise) (`olandinis-padazas`) | 3 ✓ | 0 | 0.17 | 3.05 |  |
| 18 | Bearnezo padažas (Béarnaise) (`bearnezo-padazas`) | 2 ✓ | 0 | 0.17 | 3.01 |  |
| 19 | Charčio (`charco`) | 0 | 0 | 0.00 | 3.0 |  |
| 20 | Švabiška jautienos sriuba (Gaisburger Marsch) (`svabiska-jautienos-sriuba-gaisburger-marsch`) | 0 | 0 | 0.00 | 3.0 |  |
| 21 | Vengriška palóc sriuba su aviena (`vengriska-paloc-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 22 | Švieži vietnamietiški suktinukai (`sviezi-suktinukai`) | 0 | 0 | 0.00 | 3.0 |  |
| 23 | Lašinių tepinys su spirgais (smalec) (`smalecas`) | 0 | 0 | 0.00 | 3.0 |  |
| 24 | Naminis varškės sūris su kmynais (`naminis-varskes-suris`) | 0 | 0 | 0.00 | 3.0 |  |
| 25 | Tailandietiškos papajų salotos (`som-tam`) | 0 | 0 | 0.00 | 3.0 |  |
| 26 | Raugintų kopūstų salotos (`raugintu-kopustu-salotos`) | 0 | 0 | 0.00 | 3.0 |  |
| 27 | Salotos su kirieškais ir pupelėmis (`salotos-su-kirieskais-ir-pupelemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 28 | Pekino kopūstų salotos su kumpiu (`pekino-kopustu-salotos-su-kumpiu`) | 0 | 0 | 0.00 | 3.0 |  |
| 29 | Bulviniai vėdarai (`vedarai`) | 1 | 0 | 0.00 | 3.0 |  |
| 30 | Kepta kiaulienos nugarinė su obuoliais (`kiaulienos-nugarine-su-obuoliais`) | 0 | 0 | 0.00 | 3.0 |  |
| 31 | Veršiena su tuno padažu (Vitello tonnato) (`vitello-tonnato`) | 0 | 0 | 0.00 | 3.0 |  |
| 32 | Austriškas jautienos kepsnys su svogūnais (`zwiebelrostbraten`) | 0 | 0 | 0.00 | 3.0 |  |
| 33 | Tacos su žuvimi (`zuvies-tacos`) | 0 | 0 | 0.00 | 3.0 |  |
| 34 | Upėtakis su migdolais (`upetakis-su-migdolais`) | 0 | 0 | 0.00 | 3.0 |  |
| 35 | Hamburgo žuvies keptuvė (Pannfisch) (`hamburgo-zuvies-keptuve`) | 0 | 0 | 0.00 | 3.0 |  |
| 36 | Upėtakis, keptas folijoje su daržovėmis (`upetakis-keptas-folijoje-su-darzovemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 37 | Katalonietiška zarzuela su jūros gėrybėmis (`zarzuela-su-juros-gerybemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 38 | Troškinti kalmarai su pomidorais (`troskinti-kalmarai-su-pomidorais`) | 0 | 0 | 0.00 | 3.0 |  |
| 39 | Grikiai pirkliškai su kiauliena (`grikiai-pirkliskai`) | 0 | 0 | 0.00 | 3.0 |  |
| 40 | Troškinti šviežieji kopūstai (`troskinti-sviezi-kopustai`) | 0 | 0 | 0.00 | 3.0 |  |
| 41 | Varškė su grietine, ridikėliais ir svogūnų laiškais (`varske-su-grietine-ir-ridikeliais`) | 0 | 0 | 0.00 | 3.0 |  |
| 42 | Karšti sumuštiniai su kumpiu, pomidorais ir sūriu (`karsti-sumustiniai-su-kumpiu`) | 0 | 0 | 0.00 | 3.0 |  |
| 43 | Prancūziškas jogurtinis pyragas (`prancuziskas-jogurtinis-pyragas`) | 0 | 0 | 0.03 | 2.96 |  |
| 44 | Pissaladière – Nicos svogūnų pyragas (`pissaladiere`) | 0 | 0 | 0.03 | 2.96 |  |
| 45 | Česnakų sriuba (česnečka) (`cesnaku-sriuba-cesnecka`) | 0 | 0 | 0.10 | 2.88 |  |
| 46 | Ispaniška bulvių tortilija (`ispaniska-tortilija`) | 0 | 0 | 0.10 | 2.88 |  |
| 47 | Bulvių košės rozetės (Duchesse) (`bulviu-kose-duchesse`) | 0 | 0 | 0.10 | 2.88 |  |
| 48 | Keptų paprikų ir pomidorų sriuba (`keptu-papriku-ir-pomidoru-sriuba`) | 0 | 0 | 0.09 | 2.76 |  |
| 49 | Maltinukai (`maltinukai`) | 2 | 0 | 0.04 | 2.72 |  |
| 50 | Ispaniška kiaušinienė su grybais (revuelto de setas) (`revuelto-de-setas`) | 0 | 0 | 0.02 | 2.72 |  |
| 51 | Obuolių trupininis (Apple crumble) (`obuoliu-trupininis`) | 0 | 0 | 0.02 | 2.72 |  |
| 52 | Keptų paprikų salotos (`keptu-papriku-salotos`) | 0 | 0 | 0.09 | 2.64 |  |
| 53 | Kogel mogel (`kogel-mogel`) | 3 ✓ | 0 | 0.05 | 2.57 |  |
| 54 | Semifredas su skrudintais migdolais (`semifredas-su-migdolais`) | 3 ✓ | 0 | 0.05 | 2.57 |  |
| 55 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 2 ✓ | 0 | 0.28 | 2.56 |  |
| 56 | Korėjietiška kiaušinio duonelė (gyeran-ppang) (`korejietiska-kiausinio-duonele`) | 2 ✓ | 0 | 0.28 | 2.56 |  |
| 57 | Frikadelių sriuba (`frikadeliu-sriuba`) | 2 | 0 | 0.02 | 2.54 |  |
| 58 | Cepelinai su mėsa (`cepelinai`) | 5 | 0 | 0.02 | 2.54 |  |
| 59 | Porų ir bulvių sriuba (`poru-bulviu-sriuba`) | 0 | 0 | 0.08 | 2.52 |  |
| 60 | Kiaušinis duonos skylėje (`kiausinis-duonos-skyleje`) | 0 | 0 | 0.08 | 2.52 |  |
| 61 | Cannoli (`cannoli`) | 0 | 0 | 0.02 | 2.48 |  |
| 62 | Vanilinis pudingas (`vanilinis-pudingas`) | 0 | 0 | 0.02 | 2.48 |  |
| 63 | Močiutės tortas (Torta della nonna) (`mociutes-tortas`) | 0 | 0 | 0.02 | 2.48 |  |
| 64 | Ajvaras (`ajvaras`) | 3 ✓ | 0 | 0.07 | 2.45 |  |
| 65 | Vištienos sultinys su makaronais (`vistienos-sultinys`) | 3 | 0 | 0.00 | 2.44 |  |
| 66 | Vištienos troškinys su bulvėmis ir krapais (`vistienos-troskinys-su-bulvemis`) | 3 ✓ | 0 | 0.00 | 2.44 |  |
| 67 | Prancūziškas omletas (`omletas`) | 4 | 0 | 0.27 | 2.41 |  |
| 68 | Vokiška bulvių sriuba su dešrelėmis (`vokiska-bulviu-sriuba-su-desrelemis`) | 0 | 0 | 0.08 | 2.4 |  |
| 69 | Šaltiena (`saltiena`) | 3 ✓ | 0 | 0.00 | 2.4 |  |
| 70 | Balandėliai (`balandeliai`) | 5 | 0 | 0.00 | 2.4 |  |
| 71 | Kepenų blynai (`kepenu-blynai`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 72 | Vištienos maltinukai su grybų padažu (`vistienos-maltinukai-su-grybu-padazu`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 73 | Vištienos kepenėlės grietinės padaže (`vistienos-kepeneles-grietines-padaze`) | 2 ✓ | 0 | 0.00 | 2.4 |  |
| 74 | Mieliniai kukuliai su slyvų tyre ir aguonomis (Germknödel) (`mieliniai-kukuliai-su-aguonomis`) | 0 | 0 | 0.01 | 2.36 |  |
| 75 | Ispaniškas ryžių pudingas (arroz con leche) (`arroz-con-leche`) | 0 | 0 | 0.01 | 2.36 |  |
| 76 | Tarta de Santiago – Galisijos migdolų pyragas (`tarta-de-santiago`) | 0 | 0 | 0.01 | 2.36 |  |
| 77 | Suomiška vasaros daržovių sriuba (kesäkeitto) (`suomiska-vasaros-darzoviu-sriuba`) | 2 ✓ | 0 | 0.26 | 2.34 |  |
| 78 | Bulviniai blynai (`bulviniai-blynai`) | 2 | 0 | 0.16 | 2.3 |  |
| 79 | Vištienos suvlakis su tzatziki (`vistienos-suvlakis-su-tzatziki`) | 2 ✓ | 0 | 0.09 | 2.29 |  |
| 80 | Huevos rotos – ispaniški kiaušiniai su bulvėmis ir kumpiu (`huevos-rotos`) | 3 ✓ | 0 | 0.09 | 2.29 |  |
| 81 | Švabiški kukuliai su sūriu (Käsespätzle) (`kasespatzle`) | 0 | 0 | 0.08 | 2.28 |  |
| 82 | Menemen – turkiška kiaušinienė (`menemen`) | 0 | 0 | 0.08 | 2.28 |  |
| 83 | Zabaionė su uogomis (`zabaione-su-uogomis`) | 3 ✓ | 0 | 0.02 | 2.28 |  |
| 84 | Minkšti kiaušiniai su skrebučių pirštukais (`minksti-kiausiniai-su-skrebuciais`) | 3 ✓ | 0 | 0.08 | 2.26 |  |
| 85 | Velykinė varškės paska (`velykine-varskes-paska`) | 3 ✓ | 0 | 0.02 | 2.24 |  |
| 86 | Daniškas obuolių desertas (æblekage) (`danu-obuoliu-desertas`) | 0 | 0 | 0.01 | 2.24 |  |
| 87 | Lukumadės – graikiškos medaus spurgytės (`lukumades`) | 0 | 0 | 0.01 | 2.24 |  |
| 88 | Briošė (`briose`) | 0 | 0 | 0.01 | 2.24 |  |
| 89 | Sūrio ir kumpio keksas (`surio-ir-kumpio-keksas`) | 0 | 0 | 0.01 | 2.24 |  |
| 90 | Pomidorų tarta su garstyčiomis (`pomidoru-tarta-su-garstyciomis`) | 0 | 0 | 0.01 | 2.24 |  |
| 91 | Baravykų sriuba (`baravyku-sriuba`) | 3 | 0 | 0.08 | 2.18 |  |
| 92 | Pievagrybių kreminė sriuba (`pievagrybiu-kremine-sriuba`) | 0 | 0 | 0.07 | 2.16 |  |
| 93 | Jaunos bulvės su sviestu ir krapais (`jaunos-bulves-su-krapais`) | 2 ✓ | 0 | 0.14 | 2.16 |  |
| 94 | Madlenos (`madlenos`) | 2 ✓ | 0 | 0.17 | 2.15 |  |
| 95 | Šokoladiniai putėsiai (`sokoladiniai-putesiai`) | 4 | 0 | 0.00 | 2.14 |  |
| 96 | Kulajda – čekiška grybų sriuba su kiaušiniu (`kulajda`) | 0 | 0 | 0.00 | 2.12 |  |
| 97 | Tagliatelle su baravykais (`tagliatelle-su-baravykais`) | 0 | 0 | 0.00 | 2.12 |  |
| 98 | Šokoladiniai triufeliai (`triufeliai`) | 0 | 0 | 0.00 | 2.12 |  |
| 99 | Porų tarta (Flamiche) (`poru-tarta`) | 0 | 0 | 0.00 | 2.12 |  |
| 100 | Tiramisu (`tiramisu`) | 4 | 0 | 0.00 | 2.1 |  |
| 101 | Morkos korėjietiškai (`morkos-korejietiskai`) | 0 | 0 | 0.07 | 2.04 |  |
| 102 | Virtiniai su raugintais kopūstais ir grybais (`virtiniai-su-kopustais-ir-grybais`) | 0 | 0 | 0.00 | 2.0 |  |
| 103 | Crêpes Suzette (`crepes-suzette`) | 0 | 0 | 0.00 | 2.0 |  |
| 104 | Pastel de nata (`pastel-de-nata`) | 0 | 0 | 0.00 | 2.0 |  |
| 105 | Raudonųjų uogų drebučiai (Rote Grütze) (`raudonuju-uogu-drebuciai`) | 0 | 0 | 0.00 | 2.0 |  |
| 106 | Varškės kremas su braškėmis (`varskes-kremas-su-braskemis`) | 0 | 0 | 0.00 | 2.0 |  |
| 107 | Abrikosų kukuliai (Marillenknödel) (`abrikosu-kukuliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 108 | Virtiniai su vyšniomis (vareniki) (`virtiniai-su-vysniomis`) | 0 | 0 | 0.00 | 2.0 |  |
| 109 | Manų putėsiai su spanguolėmis (debesmanna) (`manu-putesiai-su-spanguolemis`) | 0 | 0 | 0.00 | 2.0 |  |
| 110 | Ruginės duonos desertas su spanguolėmis (`rugines-duonos-desertas`) | 0 | 0 | 0.00 | 2.0 |  |
| 111 | Ryžių pudingas su vyšnių padažu (risalamande) (`risalamande`) | 0 | 0 | 0.00 | 2.0 |  |
| 112 | Obuolių žiedai tešloje (`obuoliu-ziedai-tesloje`) | 0 | 0 | 0.00 | 2.0 |  |
| 113 | Varškės kukuliai su džiūvėsėliais (túrógombóc) (`varskes-kukuliai-turogomboc`) | 0 | 0 | 0.00 | 2.0 |  |
| 114 | Bavariškas kremas su aviečių padažu (`bavariskas-kremas`) | 0 | 0 | 0.00 | 2.0 |  |
| 115 | Glaistyti varškės sūreliai (`glaistyti-varskes-sureliai`) | 0 | 0 | 0.00 | 2.0 |  |
| 116 | Karštos avietės su vaniliniais ledais (`karstos-avietes-su-ledais`) | 0 | 0 | 0.00 | 2.0 |  |
| 117 | Šokoladiniai avižinių dribsnių rutuliukai (chokladbollar) (`sokoladiniai-avizu-rutuliukai`) | 0 | 0 | 0.00 | 2.0 |  |
| 118 | Vyšnių klafutis (Clafoutis) (`vysniu-klafutis`) | 0 | 0 | 0.00 | 2.0 |  |
| 119 | Duonos ir sviesto pudingas (`duonos-ir-sviesto-pudingas`) | 0 | 0 | 0.00 | 2.0 |  |
| 120 | Kavos granita su plakta grietinėle (`kavos-granita`) | 0 | 0 | 0.00 | 2.0 |  |

## Patikrinta rankiniu būdu ir pripažinta teisinga

- `idarytos-alyvuoges-allascolana` (laikas-per-ilgas): 30 alyvuogių įdarymas rankomis užtrunka, laikas sulygintas su šaltiniais.
- `kavos-granita` (laikas-per-ilgas): Šaldiklyje masė maišoma kas 30 min. 3–4 kartus – šie laikai skaičiuojami bendrame laike.
- `ramenas` (laikas-suma): Sultinys verda 2 val., o tuo pačiu metu troškinama šoninė ir verdami kiaušiniai – laikai sutampa.

## Visi radiniai


## Visi kritiniai ir dideli radiniai

