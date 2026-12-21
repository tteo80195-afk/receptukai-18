# Recipe-writing brief (Lithuanian recipe site, 300 recipes) – v1

You are writing one chunk of recipes for a Lithuanian-language recipe website. The reader is a home cook in Lithuania.
Everything you write into the JSON is in **natural, correct Lithuanian** (full diacritics: ą č ę ė į š ų ū ž).

## The reliability rule (the site owner's explicit requirement)
Never trust a single recipe. For EVERY dish:
1. Search the web. Find at least **3 independent recipes** for the dish (different websites). Run a second, differently worded
   query (other language, "authentic", "ingredients grams") if the first one does not give quantities from three sources.
   Lithuanian dishes: search in Lithuanian. International dishes: English or the dish's own language.
2. Compare them: ingredient list, key ratios (flour:butter:sugar:eggs, liquid:rice, meat:onion, salt, gelatin, yeast...),
   oven temperature, cooking time, yield.
3. Write ONE consolidated recipe = the most realistic version: quantities most sources agree on, an outlier ingredient or a
   suspicious quantity is dropped or corrected, authentic/traditional method preferred over shortcuts.
   Sanity-check the result with your own culinary knowledge: it must actually work in a home kitchen
   (dough hydrates, custard sets, cake fits the stated tin, meat is cooked through, seasoning is plausible, time adds up).
4. Record in `sources` the bare domains (e.g. "lamaistas.lt", "seriouseats.com") of the >=3 recipes you really compared.
   Only domains that actually appeared in your search results. Never invent one.
Write the method in your own words - do not copy sentences from the sources.

## Output
A JSON array, one object per dish. Fields:

{
  "id": "obuoliu-pyragas",
  "desc": "...",                        // 1-2 appetising sentences, 60-230 characters
  "origin": "Lietuva",                  // country or region of origin, in Lithuanian
  "prep": 25,                           // active hands-on minutes (integer)
  "total": 75,                          // total minutes incl. baking, simmering, rising, chilling, marinating (>= prep)
  "serves": "8 gabalėliai",             // yield as text: "4 porcijos", "12 vnt.", "1 kepalas", "24 cm pyragas"
  "level": 2,                           // 1 = lengva, 2 = vidutinė, 3 = sudėtinga
  "veg": true,                          // true only if no meat, poultry, fish, seafood, gelatin or meat stock
  "ingredients": [                      // 1-4 groups; title "" when there is a single group
    {"title": "Tešlai", "items": ["250 g kvietinių miltų", "150 g šalto sviesto", "1 kiaušinis", "žiupsnelis druskos"]},
    {"title": "Įdarui", "items": ["1 kg rūgščių obuolių", "80 g cukraus", "1 a. š. cinamono"]}
  ],
  "steps": ["...", "..."],              // 4-9 steps, each 1-3 full sentences
  "tip": "...",                         // one genuinely useful practical tip (30-400 characters)
  "sources": ["a.lt", "b.com", "c.com"] // >= 3 different bare domains
}

## Style rules
- Metric units only: g, kg, ml, l, cm, °C. Spoons: `v. š.` (valgomasis šaukštas, 15 ml), `a. š.` (arbatinis šaukštelis, 5 ml). Pieces: `vnt.`
  Convert cups/ounces/Fahrenheit. Round to sensible kitchen numbers.
- Ingredient line = quantity, then ingredient in the genitive, then an optional short note:
  "500 g bulvių", "2 v. š. alyvuogių aliejaus", "1 didelis svogūnas", "3 česnako skiltelės", "druskos ir pipirų pagal skonį".
  Use ingredients a Lithuanian shop sells; when something is hard to find, give the substitute in brackets.
- Every ingredient used in the steps is in the list, and every listed ingredient is used. Salt, oil for frying, water for dough are listed.
- Steps: polite imperative plural ("Įkaitinkite orkaitę iki 180 °C.", "Supjaustykite", "Kepkite 35–40 min."). Each step says what to do,
  how long, at what temperature / heat level, and the cue that tells the cook it is done ("kol paviršius gražiai paruduos").
  Oven temperatures are for a conventional oven (viršus–apačia) unless you say otherwise.
- Lithuanian typography: decimal comma (0,5 l), ranges with an en dash (10–12 min.), quotes „ “, "min." and "val." for time.
- Dish names stay as in the list; do not repeat the dish name as the first words of `desc`.
- No brand names, no nutrition numbers, no health claims, no emojis.
