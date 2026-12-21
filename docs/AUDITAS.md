# Automatinės receptų patikros ataskaita

Sugeneruota `python3 build/audit.py --write`. Nekeiskite rankomis.

Tai heuristinė patikra: ji randa *įtartinus* receptus, o ne įrodo klaidas. Vidutinės svarbos radiniai
dažnai būna klaidingi aliarmai (pvz., ingredientas žingsnyje pavadintas kitu žodžiu).

Receptų: 797. Su radiniais: 0. Radinių: kritinių 0, didelių 0, vidutinių 0.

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
| 1 | Prancūziška svogūnų sriuba (`svogunu-sriuba`) | 0 | 0 | 0.40 | 11.88 |  |
| 2 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 0 | 0 | 0.28 | 8.52 |  |
| 3 | Suomiška vasaros daržovių sriuba (kesäkeitto) (`suomiska-vasaros-darzoviu-sriuba`) | 0 | 0 | 0.26 | 7.8 |  |
| 4 | Jaunos bulvės su sviestu ir krapais (`jaunos-bulves-su-krapais`) | 0 | 0 | 0.16 | 7.68 |  |
| 5 | Madlenos (`madlenos`) | 0 | 0 | 0.18 | 7.4 |  |
| 6 | Mušti jautienos kepsniai su svogūnais (`musti-jautienos-kepsniai`) | 0 | 0 | 0.02 | 6.48 |  |
| 7 | Žuvies kotletai (`zuvies-kotletai`) | 0 | 0 | 0.01 | 6.36 |  |
| 8 | Kiaulienos ritinys su džiovintomis slyvomis (`kiaulienos-ritinys-su-slyvomis`) | 0 | 0 | 0.00 | 6.0 |  |
| 9 | Kiaulienos šonkauliai, troškinti su raugintais kopūstais (`sonkauliai-su-raugintais-kopustais`) | 0 | 0 | 0.00 | 6.0 |  |
| 10 | Troškinta jautiena su džiovintomis slyvomis (`troskinta-jautiena-su-slyvomis`) | 0 | 0 | 0.00 | 6.0 |  |
| 11 | Įdaryta lydeka (`idaryta-lydeka`) | 0 | 0 | 0.00 | 6.0 |  |
| 12 | Citrinų sorbetas (`citrinu-sorbetas`) | 0 | 0 | 0.12 | 5.72 |  |
| 13 | Pastarnokų ir obuolių sriuba (`pastarnoku-ir-obuoliu-sriuba`) | 0 | 0 | 0.18 | 5.52 |  |
| 14 | Keptos bulvės su voveraitėmis (`keptos-bulves-su-voveraitemis`) | 0 | 0 | 0.02 | 5.48 |  |
| 15 | Obuolių sūris (`obuoliu-suris`) | 0 | 0 | 0.01 | 5.36 |  |
| 16 | Angliški skonai (`angliski-skonai`) | 0 | 0 | 0.11 | 5.36 |  |
| 17 | Trinta morkų sriuba (Potage Crécy) (`potage-crecy`) | 0 | 0 | 0.18 | 5.28 |  |
| 18 | Traiškytos keptos bulvės (`traiskytos-keptos-bulves`) | 0 | 0 | 0.17 | 5.16 |  |
| 19 | Bulvių kukuliai (Kartoffelknödel) (`bulviu-kukuliai`) | 0 | 0 | 0.17 | 5.16 |  |
| 20 | Sausainiai „Grybukai“ (`sausainiai-grybukai`) | 0 | 0 | 0.00 | 5.12 |  |
| 21 | Lašiniuočiai (`lasiniuociai`) | 0 | 0 | 0.00 | 5.12 |  |
| 22 | Morengai (`morengai`) | 0 | 0 | 0.10 | 5.0 |  |
| 23 | Šaltanosiai su mėlynėmis (`saltanosiai-su-melynemis`) | 0 | 0 | 0.00 | 5.0 |  |
| 24 | Grietinės drebučiai su uogomis (`grietines-drebuciai-su-uogomis`) | 0 | 0 | 0.00 | 5.0 |  |
| 25 | Kūčiukai su aguonų pienu (`kuciukai-su-aguonu-pienu`) | 0 | 0 | 0.00 | 5.0 |  |
| 26 | Kefyrinis pyragas su uogomis (`kefyrinis-pyragas-su-uogomis`) | 0 | 0 | 0.00 | 5.0 |  |
| 27 | Trinta pomidorų sriuba (`pomidoru-sriuba`) | 0 | 0 | 0.16 | 4.92 |  |
| 28 | Žuvienė (`zuviene`) | 0 | 0 | 0.06 | 4.92 |  |
| 29 | Keptos jūrų šukutės (`juros-sukutes`) | 0 | 0 | 0.06 | 4.92 |  |
| 30 | Lašiša pergamente su daržovėmis (`lasisa-pergamente`) | 0 | 0 | 0.06 | 4.92 |  |
| 31 | Kiaulienos iešmeliai „Pinchos morunos“ (`pinchos-morunos`) | 0 | 0 | 0.06 | 4.8 |  |
| 32 | Kataplana su jūros gėrybėmis ir dešra (`kataplana`) | 0 | 0 | 0.06 | 4.68 |  |
| 33 | Spirgų padažas su grietine (`spirgu-padazas`) | 0 | 0 | 0.06 | 4.68 |  |
| 34 | Bujabesas (`bujabesas`) | 0 | 0 | 0.05 | 4.44 |  |
| 35 | Prancūziškas ėrienos troškinys su daržovėmis (navarin) (`erienos-navarinas`) | 0 | 0 | 0.04 | 4.32 |  |
| 36 | Vokiškos keptos bulvės su šonine (Bratkartoffeln) (`vokiskos-keptos-bulves-su-sonine`) | 0 | 0 | 0.14 | 4.2 |  |
| 37 | Čekiška bulvių sriuba su grybais (bramboračka) (`cekiska-bulviu-sriuba-bramboracka`) | 0 | 0 | 0.07 | 4.16 |  |
| 38 | Kiaulienos išpjova su viskiu ir česnakais (`kiaulienos-isspjova-su-viskiu`) | 0 | 0 | 0.04 | 4.08 |  |
| 39 | Jūrų liežuvis „Meunière“ (`sole-meuniere`) | 0 | 0 | 0.04 | 4.08 |  |
| 40 | Obuolių kompotas (`obuoliu-kompotas`) | 0 | 0 | 0.04 | 4.08 |  |
| 41 | Plaukiojančios salos (Île flottante) (`plaukiojancios-salos`) | 0 | 0 | 0.07 | 4.04 |  |
| 42 | Norvegiška žuvies sriuba su grietinėle (fiskesuppe) (`norvegiska-zuvies-sriuba`) | 0 | 0 | 0.03 | 3.96 |  |
| 43 | Krevečių tempura (`kreveciu-tempura`) | 0 | 0 | 0.03 | 3.96 |  |
| 44 | Keptas pienas (leche frita) (`keptas-pienas-leche-frita`) | 0 | 0 | 0.06 | 3.92 |  |
| 45 | Švediškas jautienos troškinys „Kalops“ (`kalops`) | 0 | 0 | 0.03 | 3.84 |  |
| 46 | Orkaitėje kepta ėrienos koja su česnakais ir rozmarinais (`kepta-erienos-koja`) | 0 | 0 | 0.03 | 3.84 |  |
| 47 | Daniškas kiaulienos kepsnys su traškia odele (`daniskas-kiaulienos-kepsnys`) | 0 | 0 | 0.02 | 3.72 |  |
| 48 | Kepta jautiena su Jorkšyro pudingais (`kepta-jautiena-su-jorksyro-pudingais`) | 0 | 0 | 0.02 | 3.72 |  |
| 49 | Citrininis keksas su glaistu (`citrininis-keksas-su-glaistu`) | 0 | 0 | 0.06 | 3.68 |  |
| 50 | Citrininis keksas su sirupu (`citrininis-keksas-su-sirupu`) | 0 | 0 | 0.06 | 3.68 |  |
| 51 | Tom Yum su krevetėmis (`tom-yum`) | 0 | 0 | 0.02 | 3.6 |  |
| 52 | Pieniška sriuba su makaronais (`pieniska-sriuba-su-makaronais`) | 0 | 0 | 0.02 | 3.6 |  |
| 53 | Svogūnų žiedai (`svogunu-ziedai`) | 0 | 0 | 0.12 | 3.6 |  |
| 54 | Balta mišrainė (`balta-misraine`) | 1 | 0 | 0.02 | 3.6 |  |
| 55 | Kalmarų salotos su kiaušiniais (`kalmaru-salotos`) | 0 | 0 | 0.02 | 3.6 |  |
| 56 | Avienos šonkauliukai su žolelėmis (`avienos-sonkauliukai`) | 0 | 0 | 0.02 | 3.6 |  |
| 57 | Karosai grietinėje (`karosai-grietineje`) | 0 | 0 | 0.02 | 3.6 |  |
| 58 | Bešamelio padažas (`besamelio-padazas`) | 0 | 0 | 0.12 | 3.6 |  |
| 59 | Vengriška žvejų sriuba (halászlé) (`vengriska-zveju-sriuba-halaszle`) | 0 | 0 | 0.02 | 3.48 |  |
| 60 | Lenkiška krapų sriuba (zupa koperkowa) (`lenkiska-krapu-sriuba`) | 0 | 0 | 0.12 | 3.48 |  |
| 61 | Vokiški jautienos vyniotiniai (Rouladen) (`vokiski-jautienos-vyniotiniai`) | 0 | 0 | 0.02 | 3.48 |  |
| 62 | Marinuotas jautienos kepsnys (Sauerbraten) (`marinuotas-jautienos-kepsnys`) | 0 | 0 | 0.02 | 3.48 |  |
| 63 | Virta jautiena su krienų padažu (Tafelspitz) (`tafelspitz`) | 0 | 0 | 0.02 | 3.48 |  |
| 64 | Lankašyro ėrienos apkepas su bulvėmis (Lancashire hotpot) (`lankasyro-apkepas`) | 0 | 0 | 0.02 | 3.48 |  |
| 65 | Krevečių biskas (`kreveciu-biskas`) | 0 | 0 | 0.01 | 3.36 |  |
| 66 | Vokiškos bulvių salotos (`bulviu-salotos`) | 0 | 0 | 0.11 | 3.36 |  |
| 67 | Moraviškas žvirblis (`moraviskas-zvirblis`) | 0 | 0 | 0.01 | 3.36 |  |
| 68 | Veršienos troškinys baltame padaže (Blanquette de veau) (`blanquette-de-veau`) | 0 | 0 | 0.01 | 3.36 |  |
| 69 | Kornvalio pyragėliai su jautiena (`kornvalio-pyrageliai`) | 0 | 0 | 0.01 | 3.36 |  |
| 70 | Menkės brandada (`brandada`) | 0 | 0 | 0.01 | 3.36 |  |
| 71 | Šviežios bulvės su varške, grietine ir krapais (`bulves-su-varske-ir-krapais`) | 0 | 0 | 0.01 | 3.36 |  |
| 72 | Grybų skrebučiai su grietine ir krapais (`grybu-skrebuciai`) | 0 | 0 | 0.01 | 3.36 |  |
| 73 | Skagen skrebučiai su krevetėmis (`skagen-skrebuciai`) | 0 | 0 | 0.01 | 3.24 |  |
| 74 | Itališkos jūros gėrybių salotos (`italiskos-juros-gerybiu-salotos`) | 0 | 0 | 0.01 | 3.24 |  |
| 75 | Stirijos kiauliena su šakniavaisiais (`stirijos-kiauliena-su-saknimis`) | 0 | 0 | 0.01 | 3.24 |  |
| 76 | Krevetės „Buzara“ (`kreveciu-buzara`) | 0 | 0 | 0.01 | 3.24 |  |
| 77 | Menkė „Bacalhau à Brás“ (`bacalhau-a-bras`) | 0 | 0 | 0.01 | 3.24 |  |
| 78 | Žuvis „Plaki“ su bulvėmis ir pomidorais (`psari-plaki`) | 0 | 0 | 0.01 | 3.24 |  |
| 79 | Žuvis „Acqua pazza“ (`zuvis-acqua-pazza`) | 0 | 0 | 0.01 | 3.24 |  |
| 80 | Lietiniai blynai su grybais (`lietiniai-su-grybais`) | 0 | 0 | 0.01 | 3.24 |  |
| 81 | Citrininis posetas (Lemon posset) (`citrininis-posetas`) | 0 | 0 | 0.04 | 3.2 |  |
| 82 | Marinuoti grybai (`marinuoti-grybai`) | 2 ✓ | 0 | 0.05 | 3.13 |  |
| 83 | Pho Bo (`pho-bo`) | 0 | 0 | 0.00 | 3.12 |  |
| 84 | Gulašo sriuba (`gulaso-sriuba`) | 0 | 0 | 0.00 | 3.12 |  |
| 85 | Sultinys su blynelių juostelėmis (Frittatensuppe) (`sultinys-su-blyneliu-juostelemis`) | 0 | 0 | 0.00 | 3.12 |  |
| 86 | Kiauliena saldžiarūgščiame padaže (`saldziarugste-kiauliena`) | 0 | 0 | 0.00 | 3.12 |  |
| 87 | Medžiotojo šnicelis (`medziotojo-snicelis`) | 0 | 0 | 0.00 | 3.12 |  |
| 88 | Kiauliena pomidorų padaže ispaniškai (`kiauliena-pomidoru-padaze-ispaniskai`) | 0 | 0 | 0.00 | 3.12 |  |
| 89 | Bifanos – portugališki sumuštiniai su kiauliena (`bifanos`) | 0 | 0 | 0.00 | 3.12 |  |
| 90 | Kiaulienos sprandinė, troškinta alaus padaže (`sprandine-alaus-padaze`) | 0 | 0 | 0.00 | 3.12 |  |
| 91 | Kepta kiaulienos nugarinė su obuoliais (`kiaulienos-nugarine-su-obuoliais`) | 0 | 0 | 0.00 | 3.12 |  |
| 92 | Veršienos „Piccata“ su citrina ir kaparėliais (`versienos-piccata`) | 0 | 0 | 0.00 | 3.12 |  |
| 93 | Veršienos paprikašas su nokedliais (`versienos-paprikasas`) | 0 | 0 | 0.00 | 3.12 |  |
| 94 | Juvečis – graikiška ėriena su orzo makaronais (`juvecis`) | 0 | 0 | 0.00 | 3.12 |  |
| 95 | Angliškas žuvies apkepas (fish pie) (`angliskas-zuvies-apkepas`) | 0 | 0 | 0.00 | 3.12 |  |
| 96 | Plekšnė su šonine Hamburgo stiliumi (`pleksne-su-sonine-hamburgo-stiliumi`) | 0 | 0 | 0.00 | 3.12 |  |
| 97 | Starkis lenkiškai su kiaušinių ir sviesto padažu (`starkis-lenkiskai`) | 0 | 0 | 0.00 | 3.12 |  |
| 98 | Krevečių saganaki su feta (`kreveciu-saganaki`) | 0 | 0 | 0.00 | 3.12 |  |
| 99 | Menkė žaliajame padaže (`menke-zaliajame-padaze`) | 0 | 0 | 0.00 | 3.12 |  |
| 100 | Bulvės „Anna“ (`bulves-ana`) | 0 | 0 | 0.10 | 3.12 |  |
| 101 | Varškė su grietine, ridikėliais ir svogūnų laiškais (`varske-su-grietine-ir-ridikeliais`) | 0 | 0 | 0.00 | 3.12 |  |
| 102 | Karšti sumuštiniai su kumpiu, pomidorais ir sūriu (`karsti-sumustiniai-su-kumpiu`) | 0 | 0 | 0.00 | 3.12 |  |
| 103 | Olandinis padažas (Hollandaise) (`olandinis-padazas`) | 3 ✓ | 0 | 0.18 | 3.08 |  |
| 104 | Bearnezo padažas (Béarnaise) (`bearnezo-padazas`) | 2 ✓ | 0 | 0.18 | 3.08 |  |
| 105 | Čiabata (`ciabata`) | 0 | 0 | 0.04 | 3.08 |  |
| 106 | Charčio (`charco`) | 0 | 0 | 0.00 | 3.0 |  |
| 107 | Suomiška lašišos sriuba (`lohikeitto`) | 0 | 0 | 0.00 | 3.0 |  |
| 108 | Naujosios Anglijos moliuskų sriuba (`moliusku-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 109 | Harira (`harira`) | 0 | 0 | 0.00 | 3.0 |  |
| 110 | Švabiška jautienos sriuba (Gaisburger Marsch) (`svabiska-jautienos-sriuba-gaisburger-marsch`) | 0 | 0 | 0.00 | 3.0 |  |
| 111 | Vengriška palóc sriuba su aviena (`vengriska-paloc-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 112 | Škotiška avienos ir kruopų sriuba (Scotch broth) (`skotiska-avienos-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 113 | Airiška jūros gėrybių sriuba (chowder) (`airiska-juros-gerybiu-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 114 | Švieži vietnamietiški suktinukai (`sviezi-suktinukai`) | 0 | 0 | 0.00 | 3.0 |  |
| 115 | Lašinių tepinys su spirgais (smalec) (`smalecas`) | 0 | 0 | 0.00 | 3.0 |  |
| 116 | Naminis varškės sūris su kmynais (`naminis-varskes-suris`) | 0 | 0 | 0.00 | 3.0 |  |
| 117 | Olandiški jautienos rutuliukai (`bitterballen`) | 0 | 0 | 0.00 | 3.0 |  |
| 118 | Šviežių kopūstų salotos (`kopustu-salotos`) | 0 | 0 | 0.00 | 3.0 |  |
| 119 | Tailandietiškos papajų salotos (`som-tam`) | 0 | 0 | 0.00 | 3.0 |  |
| 120 | Raugintų kopūstų salotos (`raugintu-kopustu-salotos`) | 0 | 0 | 0.00 | 3.0 |  |

## Patikrinta rankiniu būdu ir pripažinta teisinga

- `idarytos-alyvuoges-allascolana` (laikas-per-ilgas): 30 alyvuogių įdarymas rankomis užtrunka, laikas sulygintas su šaltiniais.
- `kavos-granita` (laikas-per-ilgas): Šaldiklyje masė maišoma kas 30 min. 3–4 kartus – šie laikai skaičiuojami bendrame laike.
- `ramenas` (laikas-suma): Sultinys verda 2 val., o tuo pačiu metu troškinama šoninė ir verdami kiaušiniai – laikai sutampa.

## Visi radiniai


## Visi kritiniai ir dideli radiniai

