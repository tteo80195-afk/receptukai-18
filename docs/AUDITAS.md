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
| 1 | Įdaryta lydeka (`idaryta-lydeka`) | 0 | 0 | 0.00 | 6.0 |  |
| 2 | Sausainiai „Grybukai“ (`sausainiai-grybukai`) | 0 | 0 | 0.00 | 5.12 |  |
| 3 | Spirgų padažas su grietine (`spirgu-padazas`) | 0 | 0 | 0.06 | 4.68 |  |
| 4 | Prancūziška svogūnų sriuba (`svogunu-sriuba`) | 2 ✓ | 0 | 0.40 | 3.6 |  |
| 5 | Krevečių biskas (`kreveciu-biskas`) | 0 | 0 | 0.02 | 3.48 |  |
| 6 | Starkis lenkiškai su kiaušinių ir sviesto padažu (`starkis-lenkiskai`) | 0 | 0 | 0.01 | 3.24 |  |
| 7 | Karšti sumuštiniai su kumpiu, pomidorais ir sūriu (`karsti-sumustiniai-su-kumpiu`) | 0 | 0 | 0.01 | 3.24 |  |
| 8 | Citrininis posetas (Lemon posset) (`citrininis-posetas`) | 0 | 0 | 0.04 | 3.2 |  |
| 9 | Marinuoti grybai (`marinuoti-grybai`) | 2 ✓ | 0 | 0.05 | 3.13 |  |
| 10 | Pho Bo (`pho-bo`) | 0 | 0 | 0.00 | 3.12 |  |
| 11 | Gulašo sriuba (`gulaso-sriuba`) | 0 | 0 | 0.00 | 3.12 |  |
| 12 | Sultinys su blynelių juostelėmis (Frittatensuppe) (`sultinys-su-blyneliu-juostelemis`) | 0 | 0 | 0.00 | 3.12 |  |
| 13 | Kiauliena saldžiarūgščiame padaže (`saldziarugste-kiauliena`) | 0 | 0 | 0.00 | 3.12 |  |
| 14 | Medžiotojo šnicelis (`medziotojo-snicelis`) | 0 | 0 | 0.00 | 3.12 |  |
| 15 | Kiauliena pomidorų padaže ispaniškai (`kiauliena-pomidoru-padaze-ispaniskai`) | 0 | 0 | 0.00 | 3.12 |  |
| 16 | Bifanos – portugališki sumuštiniai su kiauliena (`bifanos`) | 0 | 0 | 0.00 | 3.12 |  |
| 17 | Kiaulienos sprandinė, troškinta alaus padaže (`sprandine-alaus-padaze`) | 0 | 0 | 0.00 | 3.12 |  |
| 18 | Kepta kiaulienos nugarinė su obuoliais (`kiaulienos-nugarine-su-obuoliais`) | 0 | 0 | 0.00 | 3.12 |  |
| 19 | Veršienos „Piccata“ su citrina ir kaparėliais (`versienos-piccata`) | 0 | 0 | 0.00 | 3.12 |  |
| 20 | Veršienos paprikašas su nokedliais (`versienos-paprikasas`) | 0 | 0 | 0.00 | 3.12 |  |
| 21 | Juvečis – graikiška ėriena su orzo makaronais (`juvecis`) | 0 | 0 | 0.00 | 3.12 |  |
| 22 | Elzaso trijų mėsų ir bulvių troškinys (baeckeoffe) (`baeckeoffe`) | 0 | 0 | 0.00 | 3.12 |  |
| 23 | Angliškas žuvies apkepas (fish pie) (`angliskas-zuvies-apkepas`) | 0 | 0 | 0.00 | 3.12 |  |
| 24 | Plekšnė su šonine Hamburgo stiliumi (`pleksne-su-sonine-hamburgo-stiliumi`) | 0 | 0 | 0.00 | 3.12 |  |
| 25 | Krevečių saganaki su feta (`kreveciu-saganaki`) | 0 | 0 | 0.00 | 3.12 |  |
| 26 | Menkė žaliajame padaže (`menke-zaliajame-padaze`) | 0 | 0 | 0.00 | 3.12 |  |
| 27 | Bulvės „Anna“ (`bulves-ana`) | 0 | 0 | 0.10 | 3.12 |  |
| 28 | Varškė su grietine, ridikėliais ir svogūnų laiškais (`varske-su-grietine-ir-ridikeliais`) | 0 | 0 | 0.00 | 3.12 |  |
| 29 | Olandinis padažas (Hollandaise) (`olandinis-padazas`) | 3 ✓ | 0 | 0.18 | 3.08 |  |
| 30 | Bearnezo padažas (Béarnaise) (`bearnezo-padazas`) | 2 ✓ | 0 | 0.18 | 3.08 |  |
| 31 | Čiabata (`ciabata`) | 0 | 0 | 0.04 | 3.08 |  |
| 32 | Charčio (`charco`) | 0 | 0 | 0.00 | 3.0 |  |
| 33 | Suomiška lašišos sriuba (`lohikeitto`) | 0 | 0 | 0.00 | 3.0 |  |
| 34 | Naujosios Anglijos moliuskų sriuba (`moliusku-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 35 | Harira (`harira`) | 0 | 0 | 0.00 | 3.0 |  |
| 36 | Švabiška jautienos sriuba (Gaisburger Marsch) (`svabiska-jautienos-sriuba-gaisburger-marsch`) | 0 | 0 | 0.00 | 3.0 |  |
| 37 | Vengriška palóc sriuba su aviena (`vengriska-paloc-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 38 | Škotiška avienos ir kruopų sriuba (Scotch broth) (`skotiska-avienos-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 39 | Airiška jūros gėrybių sriuba (chowder) (`airiska-juros-gerybiu-sriuba`) | 0 | 0 | 0.00 | 3.0 |  |
| 40 | Švieži vietnamietiški suktinukai (`sviezi-suktinukai`) | 0 | 0 | 0.00 | 3.0 |  |
| 41 | Lašinių tepinys su spirgais (smalec) (`smalecas`) | 0 | 0 | 0.00 | 3.0 |  |
| 42 | Naminis varškės sūris su kmynais (`naminis-varskes-suris`) | 0 | 0 | 0.00 | 3.0 |  |
| 43 | Olandiški jautienos rutuliukai (`bitterballen`) | 0 | 0 | 0.00 | 3.0 |  |
| 44 | Šviežių kopūstų salotos (`kopustu-salotos`) | 0 | 0 | 0.00 | 3.0 |  |
| 45 | Tailandietiškos papajų salotos (`som-tam`) | 0 | 0 | 0.00 | 3.0 |  |
| 46 | Raugintų kopūstų salotos (`raugintu-kopustu-salotos`) | 0 | 0 | 0.00 | 3.0 |  |
| 47 | Ridikėlių salotos su grietine (`ridikeliu-salotos-su-grietine`) | 0 | 0 | 0.00 | 3.0 |  |
| 48 | Salotos su kirieškais ir pupelėmis (`salotos-su-kirieskais-ir-pupelemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 49 | Rūkytos skumbrės salotos (`rukytos-skumbres-salotos`) | 0 | 0 | 0.00 | 3.0 |  |
| 50 | Pekino kopūstų salotos su kumpiu (`pekino-kopustu-salotos-su-kumpiu`) | 0 | 0 | 0.00 | 3.0 |  |
| 51 | Šiltos jautienos salotos su rukola (`siltos-jautienos-salotos-su-rukola`) | 0 | 0 | 0.00 | 3.0 |  |
| 52 | Bulgogi (`bulgogi`) | 0 | 0 | 0.00 | 3.0 |  |
| 53 | Tonkatsu (`tonkatsu`) | 0 | 0 | 0.00 | 3.0 |  |
| 54 | Bulviniai vėdarai (`vedarai`) | 1 | 0 | 0.00 | 3.0 |  |
| 55 | Kiaulienos išpjova su voveraičių padažu (`kiaulienos-isspjova-su-voveraitemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 56 | Kiauliena su moliuskais Alentežo stiliumi (`kiauliena-alentezo-stiliumi`) | 0 | 0 | 0.00 | 3.0 |  |
| 57 | Segedo guliašas (`segedo-guliasas`) | 0 | 0 | 0.00 | 3.0 |  |
| 58 | Kepta šoninė su petražolių padažu (`kepta-sonine-su-petrazoliu-padazu`) | 0 | 0 | 0.00 | 3.0 |  |
| 59 | Portugališka kiauliena su vynu ir česnakais (`rojoes`) | 0 | 0 | 0.00 | 3.0 |  |
| 60 | Flamandiškas jautienos troškinys su alumi (`flamandiskas-jautienos-troskinys`) | 0 | 0 | 0.00 | 3.0 |  |
| 61 | Provanso jautienos troškinys (Daube) (`provanso-jautienos-troskinys`) | 0 | 0 | 0.00 | 3.0 |  |
| 62 | Veršiena „Saltimbocca“ (`versiena-saltimbocca`) | 0 | 0 | 0.00 | 3.0 |  |
| 63 | Veršiena su tuno padažu (Vitello tonnato) (`vitello-tonnato`) | 0 | 0 | 0.00 | 3.0 |  |
| 64 | Jautienos „Tagliata“ su rukola ir parmezanu (`jautienos-tagliata`) | 0 | 0 | 0.00 | 3.0 |  |
| 65 | Jautienos ir alaus pyragas (`jautienos-ir-alaus-pyragas`) | 0 | 0 | 0.00 | 3.0 |  |
| 66 | Austriškas jautienos kepsnys su svogūnais (`zwiebelrostbraten`) | 0 | 0 | 0.00 | 3.0 |  |
| 67 | Kleftiko – graikiška ėriena, kepta popieriuje (`kleftiko`) | 0 | 0 | 0.00 | 3.0 |  |
| 68 | Norvegiškas ėrienos ir kopūstų troškinys (fårikål) (`farikal`) | 0 | 0 | 0.00 | 3.0 |  |
| 69 | Bosniškas puodas (bosanski lonac) (`bosniskas-puodas`) | 0 | 0 | 0.00 | 3.0 |  |
| 70 | Traškūs kalmarų žiedai (`kalmaru-ziedai`) | 0 | 0 | 0.00 | 3.0 |  |
| 71 | Aštuonkojis galisietiškai (`astuonkojis`) | 0 | 0 | 0.00 | 3.0 |  |
| 72 | Tacos su žuvimi (`zuvies-tacos`) | 0 | 0 | 0.00 | 3.0 |  |
| 73 | Moqueca – braziliškas žuvies troškinys (`moqueca`) | 0 | 0 | 0.00 | 3.0 |  |
| 74 | Upėtakis su migdolais (`upetakis-su-migdolais`) | 0 | 0 | 0.00 | 3.0 |  |
| 75 | Lašiša grietinėlės padaže su špinatais (`lasisa-grietineles-padaze-su-spinatais`) | 0 | 0 | 0.00 | 3.0 |  |
| 76 | Kulebiaka su lašiša (`kulebiaka-su-lasisa`) | 0 | 0 | 0.00 | 3.0 |  |
| 77 | Lašiša su medaus ir garstyčių glazūra (`lasisa-su-medaus-ir-garstyciu-glazura`) | 0 | 0 | 0.00 | 3.0 |  |
| 78 | Menkė garstyčių padaže (`menke-garstyciu-padaze`) | 0 | 0 | 0.00 | 3.0 |  |
| 79 | Norvegiškas žuvies apkepas su makaronais (fiskegrateng) (`norvegiskas-zuvies-apkepas-su-makaronais`) | 0 | 0 | 0.00 | 3.0 |  |
| 80 | Hamburgo žuvies keptuvė (Pannfisch) (`hamburgo-zuvies-keptuve`) | 0 | 0 | 0.00 | 3.0 |  |
| 81 | Naminiai žuvies piršteliai (`naminiai-zuvies-pirsteliai`) | 0 | 0 | 0.00 | 3.0 |  |
| 82 | Žuvis graikiškai (ryba po grecku) (`zuvis-graikiskai`) | 0 | 0 | 0.00 | 3.0 |  |
| 83 | Keptos skumbrės filė su obuolių ir krienų padažu (`keptos-skumbres-file-su-obuoliu-ir-krienu-padazu`) | 0 | 0 | 0.00 | 3.0 |  |
| 84 | Orkaitėje kepta skumbrė su daržovėmis (`orkaiteje-kepta-skumbre-su-darzovemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 85 | Upėtakis, keptas folijoje su daržovėmis (`upetakis-keptas-folijoje-su-darzovemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 86 | Karpis drebučiuose (`karpis-drebuciuose`) | 0 | 0 | 0.00 | 3.0 |  |
| 87 | Katalonietiška zarzuela su jūros gėrybėmis (`zarzuela-su-juros-gerybemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 88 | Krevečių kokteilis (`kreveciu-kokteilis`) | 0 | 0 | 0.00 | 3.0 |  |
| 89 | Troškinti kalmarai su pomidorais (`troskinti-kalmarai-su-pomidorais`) | 0 | 0 | 0.00 | 3.0 |  |
| 90 | Įdaryti kalmarai graikiškai (`idaryti-kalmarai`) | 0 | 0 | 0.00 | 3.0 |  |
| 91 | Kalmarai „a la plancha“ su česnaku ir petražolėmis (`kalmarai-a-la-plancha`) | 0 | 0 | 0.00 | 3.0 |  |
| 92 | Orkaitėje keptos midijos su džiūvėsėliais (`orkaiteje-keptos-midijos`) | 0 | 0 | 0.00 | 3.0 |  |
| 93 | Kaldeirada – portugališkas žuvies troškinys (`kaldeirada`) | 0 | 0 | 0.00 | 3.0 |  |
| 94 | Spagečiai su krevetėmis, česnaku ir čili (`spageciai-su-krevetemis`) | 0 | 0 | 0.00 | 3.0 |  |
| 95 | Spagečiai su jūros gėrybėmis (allo scoglio) (`spageciai-allo-scoglio`) | 0 | 0 | 0.00 | 3.0 |  |
| 96 | Makaronai su svogūnų ir jautienos ragu (alla Genovese) (`makaronai-alla-genovese`) | 0 | 0 | 0.00 | 3.0 |  |
| 97 | Krevečių rizotas su citrina (`kreveciu-rizotas`) | 0 | 0 | 0.00 | 3.0 |  |
| 98 | Grikiai pirkliškai su kiauliena (`grikiai-pirkliskai`) | 0 | 0 | 0.00 | 3.0 |  |
| 99 | Fideua – katalonų makaronų paelja su jūros gėrybėmis (`fideua`) | 0 | 0 | 0.00 | 3.0 |  |
| 100 | Troškinti šviežieji kopūstai (`troskinti-sviezi-kopustai`) | 0 | 0 | 0.00 | 3.0 |  |
| 101 | Birūs grikiai su spirgais ir svogūnais (`birus-grikiai-su-spirgais`) | 0 | 0 | 0.00 | 3.0 |  |
| 102 | Moliūgų blynai su cinamonu (`moliugu-blynai`) | 0 | 0 | 0.00 | 3.0 |  |
| 103 | Cannoli (`cannoli`) | 0 | 0 | 0.03 | 2.84 |  |
| 104 | Obuolių trupininis (Apple crumble) (`obuoliu-trupininis`) | 0 | 0 | 0.03 | 2.84 |  |
| 105 | Imbieriniai sausainiai (pepparkakor) (`imbieriniai-sausainiai`) | 0 | 0 | 0.03 | 2.84 |  |
| 106 | Ispaniška bulvių tortilija (`ispaniska-tortilija`) | 0 | 0 | 0.09 | 2.76 |  |
| 107 | Bulvių košės rozetės (Duchesse) (`bulviu-kose-duchesse`) | 0 | 0 | 0.09 | 2.76 |  |
| 108 | Vanilinis pudingas (`vanilinis-pudingas`) | 0 | 0 | 0.02 | 2.72 |  |
| 109 | Prancūziškas jogurtinis pyragas (`prancuziskas-jogurtinis-pyragas`) | 0 | 0 | 0.02 | 2.72 |  |
| 110 | Tarta de Santiago – Galisijos migdolų pyragas (`tarta-de-santiago`) | 0 | 0 | 0.02 | 2.72 |  |
| 111 | Liptaueris – paprikinė varškės užtepėlė (`liptaueris`) | 0 | 0 | 0.09 | 2.64 |  |
| 112 | Kepta feta su medumi ir čiobreliais (`kepta-feta-su-medumi`) | 0 | 0 | 0.09 | 2.64 |  |
| 113 | Ispaniška kiaušinienė su grybais (revuelto de setas) (`revuelto-de-setas`) | 0 | 0 | 0.02 | 2.6 |  |
| 114 | Kogel mogel (`kogel-mogel`) | 3 ✓ | 0 | 0.06 | 2.6 |  |
| 115 | Kiaušiniai kokotėse su špinatais ir grietinėle (`kiausiniai-kokotese-su-spinatais`) | 2 ✓ | 0 | 0.29 | 2.59 |  |
| 116 | Vištienos suvlakis su tzatziki (`vistienos-suvlakis-su-tzatziki`) | 2 ✓ | 0 | 0.12 | 2.58 |  |
| 117 | Prancūziškas omletas (`omletas`) | 4 | 0 | 0.28 | 2.52 |  |
| 118 | Vištienos sultinys su makaronais (`vistienos-sultinys`) | 3 | 0 | 0.01 | 2.51 |  |
| 119 | Frikadelių sriuba (`frikadeliu-sriuba`) | 2 | 0 | 0.01 | 2.51 |  |
| 120 | Semifredas su skrudintais migdolais (`semifredas-su-migdolais`) | 3 ✓ | 0 | 0.04 | 2.5 |  |

## Patikrinta rankiniu būdu ir pripažinta teisinga

- `idarytos-alyvuoges-allascolana` (laikas-per-ilgas): 30 alyvuogių įdarymas rankomis užtrunka, laikas sulygintas su šaltiniais.
- `kavos-granita` (laikas-per-ilgas): Šaldiklyje masė maišoma kas 30 min. 3–4 kartus – šie laikai skaičiuojami bendrame laike.
- `ramenas` (laikas-suma): Sultinys verda 2 val., o tuo pačiu metu troškinama šoninė ir verdami kiaušiniai – laikai sutampa.

## Visi radiniai


## Visi kritiniai ir dideli radiniai

