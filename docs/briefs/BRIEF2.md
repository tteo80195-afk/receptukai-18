# Brief: "What's in my fridge?" recipe site (Lithuanian, ~800 dishes, mostly European) – v2

The site is a fridge tool. The user ticks the products they have at home, and the site lists the dishes where
(a) they have at least 2 of the dish's products and (b) no CORE product is missing. For each dish the site then says
what is missing (only optional items) and what can be swapped, e.g. "grietinė → graikiškas jogurtas".
So every recipe needs a machine-readable product list, `need`, built from ONE shared product vocabulary (data/products.json).
Recipe text format and Lithuanian style: BRIEF.md sections "Output" and "Style rules".

## The `need` list
One entry per product in the recipe (water excluded): {"p": "<product key>", "core": true|false, "alt": ["<key>", ...]}
(in data/recipes.json stored as ["<key>", 1|0, ["<alt>", ...]])
- core: true  = without it the dish cannot be made or stops being that dish: the main meat/fish, the base starch (potatoes in
  cepelinai, flour in a dough, rice in risotto), the defining vegetable or fruit (apples in apple cake, beetroot in borscht),
  eggs or gelatin where they hold the dish together, the dairy that IS the dish (varškė in varškėčiai).
- core: false = the dish still works without it: herbs, most spices, garnishes, toppings, onion/garlic in most dishes,
  serving extras (sour cream on the side, bread to serve), small flavour additions.
- alt = keys that a home cook could REALISTICALLY use instead IN THIS RECIPE. Examples: grietine -> graikiskas-jogurtas, jogurtas;
  sviestas (for frying) -> aliejus; grietinele (in sauce) -> grietine; menke -> lydeka; vistienos-krutinele -> kalakutiena;
  pievagrybiai -> miskos-grybai; makaronai -> lakstiniai-makaronai; parmezanas -> kietasis-suris; citrinos -> laimai.
  Leave alt [] when no sensible swap exists. A core item with an alt counts as satisfied when the user has the alt.
- One entry per product.
- Pantry staples (druska, pipirai, cukrus, aliejus, kvietiniai-miltai, actas, kepimo-milteliai) are assumed at home; still list them
  when used, with the right core value.
- Every recipe must have at least 2 non-staple products and at least 1 non-staple core product.
- If a needed product has no key, first pick the closest existing key (e.g. "porcini" -> miskos-grybai, "pancetta" ->
  rukyta-sonine, "gouda" -> kietasis-suris, "crème fraîche" -> grietine). Add a new product only if nothing is close.

## New dishes
- European cuisine, home-cookable, ingredients sold in Lithuanian shops. Popular, recognisable dishes first.
  Do not duplicate an existing dish or a close variant of it.
- Each new recipe has all fields from BRIEF.md "Output" PLUS: "name" (Lithuanian dish name), "en" (English name, ideally its
  English Wikipedia article title), "cat" (category key), "need".
- id: lowercase ascii kebab-case from the Lithuanian name, unique.
- Quantities and method must be realistic and sensible (the cook will rely on them).
  `sources`: bare domains of recipes actually compared, else []. Never invent a domain.
