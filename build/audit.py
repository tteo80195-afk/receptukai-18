#!/usr/bin/env python3
"""Automatinė receptų patikra: randa įtartinus receptus, kuriuos verta sulyginti su šaltiniais pirmiausia.

Tikrinama (kiekvienas radinys turi kodą, svarbą ir paaiškinimą):
  veg-*     vegetariškumo žymė prieštarauja ingredientams
  laikas-*  žingsnių laikai nesuderinami su bendru laiku, naktinis marinavimas neįskaičiuotas
  temp-*    orkaitės / aliejaus temperatūros už protingų ribų arba nenurodytos
  kiekis-*  neįtikėtini kiekiai: druska, mielės, želatina, kepimo milteliai, milžiniški skaičiai
  ing-*     ingredientas nepanaudotas žingsniuose; žingsnyje minimas produktas, kurio nėra sąraše
  need-*    produktų žymės (need) neatitinka ingredientų

Svarba: 3 = kritinė (gali pakenkti ar sugadinti patiekalą), 2 = didelė, 1 = vidutinė (verta pažiūrėti).

Paleisti:
  python3 build/audit.py              -> santrauka ekrane
  python3 build/audit.py --write      -> ir docs/AUDITAS.md, data/audit.json
  python3 build/audit.py --id kugelis -> vieno recepto radiniai
"""
import json, os, re, sys, unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEV_NAME = {3: "kritinė", 2: "didelė", 1: "vidutinė"}
KEEP_ACCEPTED = False


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def fold(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return "".join(c for c in s if not unicodedata.combining(c))


WORD = re.compile(r"[a-z]+")


def words(s):
    return WORD.findall(fold(s))


DERIV = ("in", "el", "ut", "uk", "ait", "yn")
SHORT_STEMS = {"med", "vyn", "soj", "fet", "alu", "act", "sod", "rom", "tun", "lap"}


def _alt(w):
    """t/č ir d/dž kaita prieš i: krevetės = krevečių, brendis = brendžio."""
    return re.sub(r"(?<=\w)dz(?=i[aeouy])", "d", re.sub(r"(?<=\w)c(?=i[aeouy])", "t", w))


def same_word(a, b):
    """Ar du (sulankstyti) lietuviški žodžiai yra to paties žodžio linksniai: bendra pradžia >= 4 raidės,
    likusios galūnės <= 4 raidės ir prasideda balse (arba yra „s“): bulvių = bulvėmis, cukraus = cukrų,
    grietinė = grietinės, bet grietinė != grietinėlė, avienos != avietės, sultys != sultinys."""
    a, b = _alt(a), _alt(b)
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    ta, tb = a[n:], b[n:]
    if n < 4 and not (n == 3 and a[:3] in SHORT_STEMS and len(ta) <= 3 and len(tb) <= 3):
        return False
    if min(len(a), len(b)) >= 7 and n < min(len(a), len(b)) - 3:
        return False  # ilgiems žodžiams bendra dalis per trumpa: granola != granatai
    for t, u in ((ta, tb), (tb, ta)):
        if len(t) > 4 or (t and t != "s" and t[0] not in "aeiouyj"):
            return False
        if not u and len(t) > 3:
            return False  # vynu != vynuogės
        if len(t) >= 3 and t.startswith(DERIV) and not u.startswith(t[:2]):
            return False  # priesagos: sultys != sultinys, grietinė != grietinėlė
    return True


# ---------- gyvūniniai produktai (vegetariškumui) ----------
MEAT_GROUPS = {"Mėsa", "Paukštiena", "Žuvis ir jūros gėrybės"}
# žodžių šaknys, rodančios mėsą / žuvį / želatiną / mėsos sultinį ingredientų tekste
MEAT_TEXT = [
    r"\bmes(a|os|ą|a)\b", r"kiaulien", r"jautien", r"versien", r"avien", r"erien", r"vistien", r"kalakutien",
    r"\bantien", r"\bantis\b", r"\bzasi", r"sonine", r"lasinia", r"lasiniu", r"kumpi", r"desr", r"karbonad",
    r"farsas", r"farso", r"kepen", r"taukai", r"tauku", r"zelatin", r"anciuv", r"vorcester", r"zuvies padaz",
    r"zuvu padaz", r"zuvies sultin", r"mesos sultin", r"vistienos sultin", r"jautienos sultin",
    r"lasis", r"menk", r"silk", r"skumbr", r"tun(as|o|u)\b", r"krevet", r"midij", r"kalmar", r"krab", r"astuonkoj",
    r"sardin", r"upetak", r"\bkarp", r"lydek", r"dorad", r"plekšn", r"pleksn", r"salami", r"prosciutt", r"chorizo",
    r"pancett", r"bekon", r"sukutes", r"sukuciu",
]
MEAT_TEXT_RE = re.compile("|".join(MEAT_TEXT))
# frazės, kurios atrodo kaip mėsa, bet ja nėra
NOT_MEAT = re.compile(r"darzoviu sultin|grybu sultin|daržovių sultin|kokos|vegetarisk|be mesos|"
                      r"kepenele(s)? pyrag|mesos (ar|arba) darzoviu|kumpio formos|"
                      r"pomidoru padaz|braskiu|\bkarpy|karpykite|lasis?a?tes")


# ---------- kiekių skaitymas ----------
NUM = r"(\d+(?:[.,]\d+)?|½|¼|¾|\d+\s*/\s*\d+)"
QTY = re.compile(r"^\s*(?:apie\s+)?" + NUM + r"(?:\s*[–-]\s*" + NUM + r")?\s*(kg|g|ml|l|v\.\s*š\.|a\.\s*š\.)(?=\s|$|\))",
                 re.I)


def num(s):
    s = s.replace(" ", "")
    if s in ("½", "¼", "¾"):
        return {"½": .5, "¼": .25, "¾": .75}[s]
    if "/" in s:
        a, b = s.split("/")
        return float(a) / float(b) if float(b) else 0
    return float(s.replace(",", "."))


def grams(line, density=1.0):
    """Grąžina apytikslę masę gramais (g, kg, ml, l, šaukštai) arba None."""
    m = QTY.match(line)
    if not m:
        return None
    v = num(m.group(1))
    u = m.group(3).lower().replace(" ", "")
    if u == "kg":
        return v * 1000
    if u == "g":
        return v
    if u == "ml":
        return v * density
    if u == "l":
        return v * 1000 * density
    if u.startswith("v."):
        return v * 15 * density
    if u.startswith("a."):
        return v * 5 * density
    return None


def has(line, *roots):
    f = fold(line)
    return any(r in f for r in roots)


# ---------- laikai žingsniuose ----------
DUR = re.compile(r"(\d+(?:[.,]\d+)?)(?:\s*[–-]\s*(\d+(?:[.,]\d+)?))?\s*(min|val|sek|par|d\.|dien)", re.I)
NIGHT = re.compile(r"per nakt|nakčiai|naktį|visą naktį|iki ryto", re.I)


OPTIONAL = re.compile(r"geriausia|galima|jei |nebūtina|nebutina|arba|laikykite.*iki|ilgiausiai|dar geriau|"
                      r"išsilaiko|issilaiko|laikyti|patiekite|likučius|likucius|suvalgykite per|sunaudokite per|"
                      r"šaldyt\w* .*atitirp|atitirpinkite", re.I)


STORAGE = re.compile(r"suvalgykite per|sunaudokite per|išsilaiko|issilaiko|laikykite.*iki|laikyti|likučius|likucius", re.I)


def step_minutes_all(step):
    """Kaip step_minutes, bet skaičiuoja ir nebūtinus laikus („bent 4 val., geriausia per naktį“) – tik be laikymo trukmių."""
    total = 0.0
    for part in re.split(r"(?<=[.!?])\s+(?=[A-ZĄČĘĖĮŠŲŪŽ])", step):
        if not STORAGE.search(part):
            total += _part_minutes(part, after_po=True)
    return total


def step_minutes(step):
    """Mažiausia privaloma žingsnio trukmė minutėmis: sumuojami paminėti laikai, išskyrus „kas 10 min.“,
    „likus 5 min.“, laikus skliaustuose ir sakiniuose su „galima“, „geriausia“, „arba“, „laikykite iki“."""
    total = 0.0
    step = re.sub(r"\([^)]*\)", " ", step)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-ZĄČĘĖĮŠŲŪŽ])", step)
    for part in parts:
        if OPTIONAL.search(part):
            continue
        total += _part_minutes(part)
    return total


def _norm_times(t):
    """„1 val. 20 min.“ -> „80 min.“, „80 min.–90 min.“ -> „80–90 min.“, „parą“ -> „1 par.“."""
    t = re.sub(r"(\d+)\s*val\.?\s*(\d+)\s*min", lambda m: f"{int(m[1]) * 60 + int(m[2])} min", t)
    t = re.sub(r"(\d+(?:[.,]\d+)?)\s*(min|val)\.?\s*[–-]\s*(\d+(?:[.,]\d+)?)\s*\2", r"\1–\3 \2", t)
    return re.sub(r"\b(parai|parą|para)\b", "1 par.", t)


def _part_minutes(step, after_po=False):
    step = _norm_times(step)
    total = 0.0
    for m in DUR.finditer(step):
        before = fold(step[max(0, m.start() - 16):m.start()])
        after = fold(step[m.end():m.end() + 30])
        if re.search(r"\bkas\s*$|likus\s*$|paskutin\w*\s*$|pirm\w*\s*$|kiekvien\w*\s*$|kas\s+\w+\s*$", before):
            continue
        if re.search(r"\biki\s*$", before) and re.search(r"\bnuo\b", fold(step[:m.start()])):
            continue  # „nuo 30 min. iki 2 val.“ – skaičiuojama tik apatinė riba
        if not after_po and re.search(r"\bpo\s*$", before) and not re.match(r"\.?\s*(is|iš) kiekvienos puses", after):
            continue  # „po 2 val. sudėkite“ = praėjus 2 val.
        v = num(m.group(1))
        u = m.group(3).lower()
        mins = v * {"min": 1, "val": 60, "sek": 1 / 60, "par": 1440, "d.": 1440, "dien": 1440}[u if u in ("min", "val", "sek", "par", "dien") else "d."]
        if re.match(r"\.?\s*(is|iš) kiekvienos puses", after):
            mins *= 2
        total += mins
    if NIGHT.search(step) and not DUR.search(step):
        total += 480
    return total


TEMP = re.compile(r"(\d{2,3})\s*°\s*C")


# ---------- pagrindinė patikra ----------
STOP = set(words(
    "didelis didelė dideli didelės nedidelis nedidelė nedideli vidutinis vidutinė vidutiniai vidutinės šviežių šviežia "
    "šviežios švieži maltų maltos maltas kapotų kapotos smulkiai stambiai virtų virti virtos kietai minkšto minkštas "
    "šalto šaltas šalto kambario temperatūros juodųjų baltųjų raudonasis raudonoji raudonojo raudonųjų žalioji žalių "
    "prinokę prinokęs rūgštūs rūgštus saldžiųjų aitriųjų sausų sausas sauso skystas skysto kokybiško gero geros "
    "riebumo riebus riebaus pagal skonį patiekti papuošti kepti virti sutepti nebūtina arba apie maždaug kelios "
    "keli kelių sauja saujelė žiupsnelis žiupsnelio kuokštelis šakelės šakelių skiltelės skiltelių vnt "
    "gabalėlis gabalas riekės riekelės lapeliai lapelių lapų stiklinė stiklinės pakelis pakelio skardinė skardinės "
    "dalis dalies storio plono plonai ilgas ilgio mažas mažo naminis naminio pirktinis pirktinio tarkuoto tarkuotų "
    "galima geriau geriausia tinka laisvai pasirinktinai kambario išlydyto lydyto atšaldyto kubeliais griežinėliais "
    "plonais storais tešlai įdarui padažui sriubai salotoms kepimui pabarstyti apibarstyti paruoštos paruoštų "
    "mėsos daržovių"))
STOP_STEPS = set(words("arba viską visą visas visus visa kiekvieną kitą kitas pora porą porų poros duonos riekelę "
                       "pastovėti sausoje sausai kepimo"))
WATER = {"vandens", "vanduo", "vandeniu", "ledo", "ledukai", "ledukų"}


CATEGORY_WORDS = [
    (("pievagryb", "baravyk", "voverait", "kreivabud", "grybu", "grybai"), ("gryb",)),
    (("pistacij", "migdol", "lazdyn", "graikin", "riesut"), ("riesut",)),
    (("salier", "svogun", "mork", "petrazoles", "poro", "porai"), ("darzov", "sakn")),
    (("petrazol", "krap", "bazilik", "kalendr", "metu", "metos", "ciobrel", "rozmarin", "raudonel", "salavij", "laiskin"),
     ("zolel", "zalumyn", "lapel", "salotas")),
    (("pipiru", "cinamon", "imbier", "gvazdik", "muskat", "ciberzol", "kmynu", "kuminu", "paprik", "kardamon", "raudonel", "ciobrel"),
     ("prieskon", "pagardin", "papipir")),
    (("avietu", "braskiu", "melyniu", "serbent", "silauog", "uogu", "vysniu", "spanguol", "bruknu"), ("uog",)),
    (("menkes", "lasisos", "dorad", "pleksn", "tuno", "karpio", "lydek", "upetak", "skumbr", "silk", "zuvies"), ("zuv", "file")),
    (("kiaulienos", "jautienos", "avienos", "versienos", "erienos", "farso", "maltos"), ("mes", "fars", "kukul", "kotlet", "kepsn")),
    (("penne", "spageci", "rigaton", "makaron", "fusill", "tagliatel", "lakstin"), ("makaron", "past")),
    (("parmezan", "pekorin", "pecorin", "kamamber", "suri", "surio", "mocarel", "feta", "fetos"), ("sur", "pecorin", "pekorin", "parmezan")),
    (("alaus",), ("alu", "alaus", "alum")),
    (("kiausin",), ("tryn", "baltym", "kiaus")),
    (("manu", "soru", "kruop"), ("kruop", "man", "sor")),
    (("porai", "poru", "porus"), ("por",)),
    (("batono", "duonos", "bandel", "pitos", "pita", "riekes", "bageti"), ("duon", "skrebut", "bandel", "pit", "paplotel", "riek")),
    (("cukraus", "rudojo"), ("cukr", "saldik", "glaist")),
    (("vongol", "midij"), ("moliusk", "kriaukl", "vongol", "midij")),
    (("briuselio",), ("kopust",)),
    (("aitrio", "aitriu", "cili"), ("cili", "aitr")),
    (("kavos",), ("kav", "espres")),
    (("metu", "metos"), ("met",)),
]


def ingredient_used(line, steps_words, title_words):
    ws = [w for w in words(re.sub(r"\(.*?\)", "", line)) if len(w) >= 4 and w not in STOP]
    if not ws:
        return True
    if any(w in WATER for w in ws):
        return True
    # bendriniai žodžiai: žingsnyje „sudėkite grybus“ tinka pievagrybiams, „žoleles“ – petražolėms ir pan.
    for w in ws:
        for group, prefs in CATEGORY_WORDS:
            if any(w.startswith(g) for g in group) and any(s.startswith(prefs) for s in steps_words):
                return True
    if re.search(r"patiek|pagal skon|papuoš", fold(line)) and any(s.startswith(("patiek", "papuos", "pabarst", "paragauk", "pagardin", "skon"))
                                                                for s in steps_words):
        return True  # patiekimo / skonio eilutės, kai žingsnyje yra patiekimo ar skonio derinimo žodis
    syn = {"druskos": ("pasud", "sud", "druskin", "skon"), "pipiru": ("pipiruok", "pagardin", "prieskon", "skon", "paskanin"),
           "jautienos": ("mes",), "kiaulienos": ("mes",), "avienos": ("mes",), "vistienos": ("mes", "paukst"),
           "erienos": ("mes",), "versienos": ("mes",), "kalakutienos": ("mes", "paukst"),
           "vyno": ("vyn",), "acto": ("act", "rugst"), "medaus": ("med",)}
    for w in ws:
        for k, pref in syn.items():
            if same_word(w, k) and any(s.startswith(pref) for s in steps_words):
                return True
    for w in ws:
        for s in steps_words:
            if s[0] == w[0] and same_word(w, s):
                return True
    return False


GENERIC = set(words("augalinis baltasis rūkyta rūkyti sūdyta maltos malta visa dalimis kita balta kietasis natūralus "
                    "džiovinti džiovintos konservuoti konservuotas raudonieji raudonasis juodasis juodieji pieninis "
                    "lapiniai gumbiniai lapkotiniai žalieji žalioji kvapieji kreminis lydytas pelėsinis ožkos šviežios "
                    "pakeliai pasta padažas lakštai tešla tešlos troškinimui"))
# papildomi pavadinimai, kuriais produktas vadinamas ingredientuose (laisvai paieškai need -> ingredientai)
ALIASES = {
    "baltasis-vynas": ["vyno", "vynas"], "raudonasis-vynas": ["vyno", "vynas"], "cili": ["čili", "aitriųjų", "aitrioji", "aitrusis"],
    "saldzioji-paprika": ["paprikos", "paprikų", "paprika"], "pomidorai-konservuoti": ["pomidorų", "pomidorai", "pasata"],
    "malta-mesa": ["maltos", "faršo", "faršas"], "malta-jautiena": ["maltos", "faršo"], "malta-vistiena": ["maltos", "faršo"],
    "salierai-lapkotiniai": ["saliero", "salierų", "salierai"], "salierai-gumbiniai": ["saliero", "salierų"],
    "muskatas": ["muskato", "muskatinio"], "romas": ["romo", "brendžio", "konjako", "likerio"], "alus": ["alaus"],
    "kario-prieskoniai": ["kario", "garam", "masala"], "jautienos-kepsnys": ["jautienos"], "kietasis-suris": ["sūrio", "sūris"],
    "vyno-actas": ["acto", "balzamiko"], "actas": ["acto"], "salotos": ["salotų", "salotos", "romaninių", "lapų"],
    "makaronai": ["spagečių", "makaronų", "penne", "fusilli", "lakštinių", "vermišelių", "makaronėlių"],
    "lakstiniai-makaronai": ["makaronų", "lakštinių", "tagliatelle", "fettuccine", "pappardelle", "makaronai"],
    "kepimo-milteliai": ["sodos", "soda", "kepimo"], "aliejus": ["aliejaus", "aliejus", "aliejumi"],
    "pipirai": ["pipirų", "pipirai"], "druska": ["druskos"], "cukrus": ["cukraus"], "kvietiniai-miltai": ["miltų"],
    "tunas": ["tuno", "tunų"], "duona": ["duonos", "batono"], "sultys": ["sulčių", "sultys"],
    "saldytos-uogos": ["uogų", "uogos"], "batonas": ["batono", "bagetės", "duonos"], "astrus-padazas": ["čili", "aštraus"],
    "svogunu-laiskai": ["laiškų", "laiškai"], "laimai": ["laimo", "laimų"], "rukyta-sonine": ["šoninės", "lašinių", "pančetos"],
    "sonine": ["šoninės", "lašinių"], "kava": ["kavos", "espreso"], "tortilijos": ["tortilijų", "lavašo", "paplotėlių"],
    "kiausiniai": ["kiaušinių", "trynių", "trynio", "baltymų", "baltymo", "kiaušinis", "kiaušinio"],
    "miskos-grybai": ["grybų", "baravykų", "voveraičių", "grybai"], "sultinys": ["sultinio", "sultinys"],
    "rudasis-cukrus": ["cukraus"], "metos": ["mėtų", "mėtos"], "feta": ["fetos", "baltojo", "sūrio"],
    "sojos-padazas": ["sojų", "sojos"], "medus": ["medaus"], "raudonelis": ["raudonėlio", "oregano"],
    "vanile": ["vanilės", "vanilinio", "vanilės"], "kreminis-suris": ["maskarponės", "kreminio", "sūrio"],
}
STRICT_ALIASES = {
    "saldzioji-paprika": ["maltų saldžiųjų paprikų", "maltos saldžiosios paprikos", "paprikos miltelių", "saldžiosios paprikos", "rūkytos paprikos", "maltos paprikos", "maltų paprikų"],
    "malta-mesa": ["maltos mėsos", "faršo"], "kreminis-suris": ["maskarponės", "kreminio sūrio"],
    "kietasis-suris": ["kietojo sūrio", "fermentinio sūrio", "tarkuoto sūrio"],
    "aliejus": ["aliejaus"], "alyvuogiu-aliejus": ["alyvuogių aliejaus"],
    "jautienos-kepsnys": ["jautienos didkepsniai", "jautienos didkepsnio", "jautienos antrekoto", "jautienos nugarinės", "jautienos išpjovos", "jautienos kepsnio"],
    "versiena": ["veršienos kumpio", "veršienos nugarinės"], "malta-mesa": ["maltos mėsos", "faršo", "maltos kiaulienos"],
    "kiaulienos-nugarine": ["kiaulienos nugarinės"], "sonine": ["kiaulienos šoninės", "guanciale", "pancetta"],
    "sardines": ["ančiuvių filė", "ančiuvių", "šprotų"], "svogunai": ["askaloninis česnakas", "askaloninių česnakų", "askaloninio česnako"],
    "versiena": ["veršienos kumpio", "veršienos nugarinės"], "kalakutiena": ["kalakutienos krūtinėlės", "kalakutas"],
    "uogiene": ["abrikosų džemo", "džemo", "uogienės"],
    "astrus-padazas": ["aitriųjų paprikų padažo", "kajeno paprikų padažo", "aitraus kajeno paprikų padažo", "čili padažo"],
    "vynuogiu-lapai": ["vynuogių lapų", "vynuogių lapai"],
}
IGNORE_LINE = re.compile(r"žand|ryžių vyn|(avienos|jautienos|veršienos)\s+(\w+\s+)?kumpio|arba kumpio|pupel\w* daig|raugo|kepimo popier|iešmeli|iesmeli|dantų krapštuk|sulči|sultys|sausa pupelė|figūrėl|"
                         r"vyšnių degtin|edamame|riešutų sviest|traškuč|raugint\w* duon|degtin|likeri|prosecco|marsal|"
                         r"džiovintų obuolių|petražolės šakn|mėsos virimo sultin|druskos sultiniui|batono arba gruzdint", re.I)
# žodžiai, kurie žingsnyje nėra produktas („grietinės tirštumo“, „kaip majonezas“, „kepimo pupelės“)
NOT_PRODUCT_CONTEXT = re.compile(
    r"(\w+\s+)?(storio|ilgio)(\s+\w+)?|primin\w*(\s+\w+){1,2}|(\w+)\s+(tirštumo|tirstumo|konsistencij\w*|spalvos|dydžio|dydzio)|kaip(\s+\w+){1,2}|kepimo\s+(pupel\w*|svarel\w*)|"
    r"(\w+)\s+krakmol\w*|krakmol\w*\s+(nusės|nuses|nusistov\w*|padės|sutirštins)|sluoksn\w*|(sausų|džiovintų)\s+(žirnių\s+ar\s+)?pupel\w*|"
    r"burokėlių\s+tark\w*|makaron\w*\s+(mašinėl\w*|kočiojimo)|(storio|ilgio)\s+\w+|šonin\w*\s+krašt\w*|bulvių\s+grūstuv\w*|"
    r"panaš\w*\s+į(\s+\w+){1,2}|\([^)]*\)|„[^“]*“", re.I)
EXTRA_ALIASES = {
    "raudonelis": ["mairūno", "mairūnų"], "melynes": ["šilauogių", "šilauogės", "uogų"], "braskes": ["uogų", "uogomis"],
    "parmezanas": ["pekorino", "pecorino"], "laimai": ["laimo", "laimų", "žaliųjų citrinų", "žaliosios citrinos"],
    "duona": ["bandelių", "bandelės", "skrebučių", "riekių", "riekės", "bagelių", "pitos", "riestainiai", "riestainių", "beigeliai", "beigelių"], "batonas": ["bandelės", "bandelių", "bagetės"],
    "astrus-padazas": ["aitriųjų", "čili", "sriračos", "tabasko"], "menke": ["žuvies", "dorados", "plekšnės", "liežuvio"],
    "midijos": ["vongolių", "moliuskų", "kriauklių"], "zirneliai": ["edamame", "žirnelių"], "figos": ["figų"],
    "kario-prieskoniai": ["kario", "laksos"], "pelesinis-suris": ["kamamberas", "kamambero", "brie"],
    "rukyta-desra": ["salami", "dešros", "pepperoni"], "desreles": ["dešrelių", "dešros", "dešra"], "zelatina": ["želatinos", "drebučių"],
    "krienai": ["vasabio", "wasabi"], "graikiskas-jogurtas": ["jogurto", "tzatziki", "cacik"], "romas": ["kiršo", "degtinės"],
    "kava": ["espresso"],
    "dziovinti-grybai": ["džiovintų baravykų", "džiovintų grybų"], "laimai": ["žaliosios citrinos", "žalioji citrina", "žaliųjų citrinų"],
    "cili": ["kajeno"], "svogunu-laiskai": ["laiškinių česnakų", "laiškinio česnako"], "tortilijos": ["kukurūzų traškučių", "traškučių"],
    "sardines": ["šprotų", "šprotai"], "graikiskas-jogurtas": ["dzadzikio"], "zelatina": ["želė"], "figos": ["figa"],
    "rukyta-desra": ["saliamio"], "makaronai": ["rigatoni", "lazanijos", "ravioli", "tagliatelle", "linguine"], "tunas": ["tunas"],
    "baltasis-vynas": ["marsalos", "šerio", "chereso"], "sojos-padazas": ["tamari"], "uogiene": ["džemo", "džemas"],
}
for _k, _v in EXTRA_ALIASES.items():
    ALIASES.setdefault(_k, []).extend(_v)
EQUIV = [{"actas", "vyno-actas"}, {"sonine", "rukyta-sonine"}, {"cili", "paprikos"}]   # „žalioji čili paprika“ = cili   # vienas kitą pakeičiantys raktai need-truksta patikrai
STRICT_SKIP = {"sultinys", "sultys", "arbata", "kepimo-milteliai", "sausainiai", "viskis", "duona"}


# pavadinimai, kurių „A / B C“ forma automatiškai suskaidoma neteisingai („Rūkyta / sūdyta lašiša“ ≠ „Rūkyta“)
STRICT_OVERRIDE = {
    "vyno-actas": ["vyno actas", "vyno acto", "balzamiko actas", "balzamiko acto"],
    "malta-vistiena": ["malta vištiena", "maltos vištienos", "malta kalakutiena", "maltos kalakutienos"],
    "rukyta-lasisa": ["rūkyta lašiša", "rūkytos lašišos", "sūdyta lašiša", "sūdytos lašišos", "šaltai rūkytos lašišos"],
    "pieninis-sokoladas": ["pieninis šokoladas", "pieninio šokolado", "baltasis šokoladas", "baltojo šokolado"],
    "rauginti-agurkai": ["rauginti agurkai", "raugintų agurkų", "marinuoti agurkai", "marinuotų agurkų", "sūdytų agurkų"],
    "rukyta-sonine": ["rūkyta šoninė", "rūkytos šoninės", "lašiniai", "lašinių"],
    "cili": ["aitriosios paprikos", "aitrioji paprika", "aitriųjų paprikų", "čili", "jalapeno", "kajeno", "jalapeno paprikų",
             "aitriosios paprikos miltelių", "aitriųjų paprikų dribsnių", "ancho paprikos", "pasilla"],
    "svogunu-laiskai": ["svogūnų laiškai", "svogūnų laiškų", "laiškinių česnakų", "laiškinio česnako", "laiškinių svogūnų"],
}


def product_stems(products):
    out = {}
    for p in products:
        if p["k"] in STRICT_OVERRIDE:
            out[p["k"]] = [words(a) for a in STRICT_OVERRIDE[p["k"]]]
        else:
            base = re.sub(r"\(.*?\)", "", p["n"])
            alts = [x.strip() for x in base.split("/")]
            out[p["k"]] = [ws for ws in ([w for w in words(a) if len(w) >= 4] for a in alts) if ws]
        out[p["k"]] += [words(a) for a in STRICT_ALIASES.get(p["k"], [])]
    return out


def product_loose(products):
    """Laisvas žodžių rinkinys kiekvienam produktui: visi pavadinimo žodžiai (ir skliaustuose) be bendrinių + sinonimai."""
    out = {}
    for p in products:
        ws = {w for w in words(p["n"].replace("(", " ").replace(")", " ")) if len(w) >= 3 and w not in GENERIC}
        ws |= {fold(a) for a in ALIASES.get(p["k"], [])}
        out[p["k"]] = ws
    return out


def line_product(line, stems):
    """Kurį produktą reiškia ingrediento eilutė: lietuviškoje frazėje pagrindinis žodis paskutinis
    („alyvuogių aliejaus“ = aliejus, „vištienos sultinio“ = sultinys), todėl imamas vėliausiai prasidedantis
    atitikmuo, o lygiaverčių – ilgiausias."""
    head = re.split(r"\(|,| su | be | pagal | patiekti| patiekimui| kepti| virti", " " + line + " ")[0]
    tw = [w for w in words(head) if w not in STOP_STEPS]
    best = None
    for k, groups in stems.items():
        if k in ("sultys", "arbata"):
            continue
        for group in groups:
            n = len(group)
            for i in range(len(tw) - n + 1):
                if all(tw[i + j][0] == group[j][0] and same_word(group[j], tw[i + j]) for j in range(n)):
                    pref = sum(len(os.path.commonprefix([group[j], tw[i + j]])) for j in range(n))
                    cand = (i + n - 1, n, pref, -len(k), k)
                    if best is None or cand[:4] > best[:4]:
                        best = cand
    return best[4] if best else None


def mentions(stem_groups, text_words):
    """Ar tekste (žodžių sąraše) yra bent viena produkto pavadinimo alternatyva: visi jos žodžiai iš eilės."""
    tw = list(text_words)
    for group in stem_groups:
        n = len(group)
        for i in range(len(tw) - n + 1):
            if all(tw[i + j][0] == group[j][0] and same_word(group[j], tw[i + j]) for j in range(n)):
                return True
    return False


BRINE_WORDS = ("sudyt", "sūdyt", "rauginti", "raugint", "marinuot", "surym", "sūrym", "gravlaks", "fermentuot",
               "druskos plutoje", "druskos pluta", "druskos plutė", "sudymui", "konservuot")


# radiniai, kuriuos žmogus patikrino ir pripažino teisingais (receptas geras); ataskaitoje rodomi atskirai
ACCEPTED = {
    ("ramenas", "laikas-suma"): "Sultinys verda 2 val., o tuo pačiu metu troškinama šoninė ir verdami kiaušiniai – laikai sutampa.",
    ("kavos-granita", "laikas-per-ilgas"): "Šaldiklyje masė maišoma kas 30 min. 3–4 kartus – šie laikai skaičiuojami bendrame laike.",
    ("idarytos-alyvuoges-allascolana", "laikas-per-ilgas"): "30 alyvuogių įdarymas rankomis užtrunka, laikas sulygintas su šaltiniais.",
}


def audit_recipe(r, prod, stems, meat_keys, loose):
    out = []

    def add(sev, code, msg):
        out.append({"sev": sev, "code": code, "msg": msg})

    lines = [x for g in r["ing"] for x in g["i"]]
    ing_text = " \n".join(lines)
    steps = r["steps"]
    steps_text = " \n".join(steps)
    all_text = fold(ing_text + " " + r["name"])
    keys = [n[0] for n in r["need"]]

    # --- vegetariškumas ---
    meat_need = [k for k in keys if k in meat_keys]
    meat_txt = []
    for line in lines:
        f = fold(line)
        if NOT_MEAT.search(f):
            f = NOT_MEAT.sub(" ", f)
        m = MEAT_TEXT_RE.search(f)
        if m:
            meat_txt.append(line)
    alt_only = meat_txt and all(re.search(r"darzoviu\s+(ar|arba)\s+\w+\s+sultin|\w+\s+(ar|arba)\s+darzoviu\s+sultin", fold(l))
                                for l in meat_txt) and not meat_need
    if r["veg"] and alt_only:
        add(1, "veg-alternatyva", "Vegetariškas tik su daržovių sultiniu: " + ", ".join(meat_txt[:2]))
    elif r["veg"] and (meat_need or meat_txt):
        add(3, "veg-zyme", "Pažymėtas vegetarišku, bet yra: " + ", ".join(meat_need + meat_txt[:3]))
    if not r["veg"] and not meat_need and not meat_txt:
        add(1, "veg-galbut", "Nepažymėtas vegetarišku, nors mėsos, žuvies ar želatinos ingredientuose nerasta")

    # --- laikai ---
    smin = sum(step_minutes(s) for s in steps)
    total = r["total"]
    no_par = re.sub(r"\([^)]*\)", " ", steps_text)
    if any(NIGHT.search(p) and not OPTIONAL.search(p) for p in re.split(r"(?<=[.!?])\s+", no_par)) and total < 360:
        add(2, "laikas-naktis", f"Žingsniuose minima „per naktį“, bet bendras laikas tik {total} min")
    elif smin > total * 1.25 + 10:
        sev = 2 if smin > total * 1.6 + 20 else 1
        add(sev, "laikas-suma", f"Žingsniuose nurodytų laikų suma ≈{round(smin)} min, o bendras laikas {total} min")
    sall = sum(step_minutes_all(s) for s in steps)
    if total >= 90 and sall < total * 0.3 and total - sall > 60:
        add(1, "laikas-per-ilgas", f"Bendras laikas {total} min, o žingsniuose nurodyta tik ≈{round(sall)} min")
    if r["prep"] > 120 and r["prep"] > total * 0.8:
        add(1, "laikas-prep", f"Aktyvaus darbo {r['prep']} min – patikrinti, ar neįskaičiuotas laukimas")

    # --- temperatūros ---
    temps = [int(t) for t in TEMP.findall(steps_text)]
    oven = re.search(r"orkait", fold(steps_text))
    for s in steps:
        fs = fold(s)
        for t in TEMP.findall(s):
            t = int(t)
            if t > 300:
                add(3, "temp-per-auksta", f"Temperatūra {t} °C neįtikėtina: „{s[:90]}…“")
            elif "orkait" in fs and t < 50:
                add(2, "temp-orkaite-zema", f"Orkaitės temperatūra {t} °C per žema: „{s[:90]}…“")
            if re.search(r"aliej\w* (ikaitin|iki)|gruzdin|frityr", fs) and "orkait" not in fs and t > 200:
                add(2, "temp-aliejus", f"Aliejus {t} °C – virš saugios gruzdinimo ribos (≈190 °C)")
    if oven and re.search(r"(ikaitin|įkaitin)\w* orkait|orkait\w* (ikaitin|įkaitin)|kepkite orkait|orkaiteje", fold(steps_text)) \
            and not temps and not re.search(r"grilio|griliu|virsutin\w* kaitin", fold(steps_text)):
        add(1, "temp-nenurodyta", "Kepama orkaitėje, bet temperatūra nenurodyta")

    # --- kiekiai ---
    mass = 0.0
    for line in lines:
        g = grams(line)
        if g:
            mass += g
            if g > 6000:
                add(2, "kiekis-milziniskas", f"Labai didelis kiekis: „{line}“")
        m = QTY.match(line)
        if m and num(m.group(1)) == 0:
            add(2, "kiekis-nulis", f"Nulinis kiekis: „{line}“")
        pcs = re.match(r"^\s*(\d+)\s+(kiaušin|svogūn|morkų|morkos|česnako galv|citrin)", line)
        if pcs and int(pcs.group(1)) > 24:
            add(2, "kiekis-vienetai", f"Daug vienetų: „{line}“")
    brine = any(w in all_text or w in fold(steps_text) for w in map(fold, BRINE_WORDS))
    salt = 0.0
    for line in lines:
        if re.match(r"^[^(]*\bdrusk", fold(line)) and "nuvalyti" not in fold(line):
            g = grams(line, density=1.2)
            if g:
                salt += g
    water_salt = any(re.search(r"drusk", fold(st)) and re.search(r"vanden", fold(st)) for st in steps)  # sūdytas virimo vanduo
    coverage = sum(1 for l in lines if grams(l)) / max(len(lines), 1)
    if mass > 300 and salt and not water_salt and coverage >= 0.6:
        pct = salt / mass * 100
        if pct > 3.5 and not brine:
            add(2, "kiekis-druska", f"Druskos ≈{salt:.0f} g ({pct:.1f} % visos masės) – gali būti per sūru")
        elif pct > 8 and not r.get("chk") and len(r["src"]) < 2:
            add(1, "kiekis-druska-surymas", f"Druskos ≈{salt:.0f} g ({pct:.1f} %), sūdymas/marinavimas – patikrinti santykį")
    flour = sum(grams(l) or 0 for l in lines if re.search(r"\bmilt", fold(l)) and not has(l, "kukuruz", "migdol"))
    liquid = sum(grams(l) or 0 for l in lines if re.match(r"^[^(]*\b(pien|vanden|grietinel|sultinio|sulciu|vyno|kokosu pien|kefyr)", fold(l))
                 and QTY.match(l) and re.search(r"\b(ml|l)\b", l))
    for line in lines:
        f = fold(line)
        g = grams(line)
        if not g:
            continue
        if "miel" in f and flour > 100:
            head = fold(line.split("(")[0])
            fresh = not re.search(r"sausu|greitai|dziovint|aktyviu|momentin", head)
            pct = g / flour * 100
            lo, hi = (1, 8) if fresh else (0.4, 3)
            if pct > hi * 1.6:
                add(2, "kiekis-mieles", f"Mielių {g:.0f} g {flour:.0f} g miltų ({pct:.1f} %) – daug ({'šviežios' if fresh else 'sausos'})")
            elif pct < lo / 2:
                add(1, "kiekis-mieles-mazai", f"Mielių {g:.0f} g {flour:.0f} g miltų ({pct:.1f} %) – mažai")
        if "zelatin" in f and liquid > 150 and "lapel" not in f and "jei " not in f:
            pct = g / liquid * 100
            if pct > 5:
                add(2, "kiekis-zelatina", f"Želatinos {g:.0f} g {liquid:.0f} ml skysčio ({pct:.1f} %) – per kieta")
            elif pct < 0.5:
                add(2, "kiekis-zelatina-mazai", f"Želatinos {g:.0f} g {liquid:.0f} ml skysčio ({pct:.1f} %) – gali nesustingti")
        if re.search(r"kepimo milt|sodos|soda\b", f) and flour > 100:
            pct = g * (0.8 if "milt" in f else 1.0) / flour * 100
            lim = 7 if "milt" in f else 3
            if pct > lim:
                add(2, "kiekis-kildiklis", f"Kildiklio {g:.0f} g {flour:.0f} g miltų ({pct:.1f} %) – daug, gali kartoti")
    m = re.search(r"(\d+)", r["serves"])
    if m and mass and r["cat"] in ("mesa", "paukstiena", "zuvis", "makaronai", "vegetariski", "sriubos"):
        per = mass / int(m.group(1))
        unit = fold(r["serves"])
        if ("porcij" in unit or "asmen" in unit) and per > 1400:
            add(1, "kiekis-porcija", f"≈{per:.0f} g vienai porcijai – patikrinti išeigą „{r['serves']}“")

    # --- ingredientai ir žingsniai ---
    sw = set(words(steps_text + " " + r["tip"]))
    tw = set(words(" ".join(g["t"] for g in r["ing"])))
    generic_all = re.search(r"vis(us|ą|a)\s+(\w+\s+)?ingredient|visk(ą|a)\s+(kartu\s+)?sumaišyk", steps_text, re.I)
    for g in r["ing"]:
        for line in g["i"]:
            if generic_all and g["t"]:
                continue  # „sumaišykite visus padažo ingredientus“ – grupės eilutės laikomos panaudotomis
            if not ingredient_used(line, sw, tw):
                add(1, "ing-nepanaudotas", f"Ingrediento nėra žingsniuose: „{line}“")
    iw = words(ing_text)
    serving = re.compile(r"patiek|tinka prie|tinka su|šalia tinka|skaniausia su|skanu su|puikiai dera|prie .{0,20}patiekal|pagal norą|jei norite", re.I)
    clean_steps = NOT_PRODUCT_CONTEXT.sub(" ", " ".join(p for p in re.split(r"(?<=[.!?])\s+", steps_text) if not serving.search(p)))
    name_words = set(words(r["name"]))
    stw = [w for w in words(clean_steps) if w not in STOP_STEPS and w not in name_words]
    iws = set(iw)
    for k, st in stems.items():
        if k in ("druska", "pipirai", "aliejus", "cukrus") or k in STRICT_SKIP or not st:
            continue
        lw = loose.get(k, set())
        in_ing = mentions(st, iw) or any(any(t[0] == w[0] and same_word(w, t) for t in iws) for w in lw if len(w) >= 4)
        if k == "krakmolas" and "bulv" in fold(ing_text):
            continue  # bulvių krakmolas – pačių bulvių
        if mentions(st, words(r["name"])) or any(kk != k and same_word(kk.split("-")[0].replace("vistienos", "vistiena"), k.split("-")[0].replace("vistienos", "vistiena")) for kk in keys):
            continue  # patiekalo pavadinimas („tortilija“) arba ta pati rūšis jau žymėse (vištiena ir jos dalys)
        if mentions(st, stw) and not in_ing:
            add(1, "ing-truksta", f"Žingsniuose minimas „{prod[k]['n']}“, bet jo nėra ingredientuose")

    # --- need ir ingredientai ---
    loose_words = set(words(ing_text + " " + r["name"]))
    for n in r["need"]:
        k = n[0]
        lw = loose.get(k, set())
        phrase = any(" " in a and fold(a) in fold(ing_text) for a in ALIASES.get(k, []))
        if lw and not phrase and not any(any(t[0] == w[0] and same_word(w, t) for t in loose_words) for w in lw):
            add(1, "need-be-eilutes", f"Produktų žymė „{k}“ neranda ingrediento eilutės")
    for line in lines:
        if re.search(r"vandens|vanduo|ledo", fold(line.split("(")[0])) or IGNORE_LINE.search(line):
            continue
        k = line_product(line, stems)
        if not k or k in keys:
            continue
        if any(k in (n[2] if len(n) > 2 else []) for n in r["need"]):
            continue
        # artimas raktas jau yra (pvz. vistienos-krutinele, kai rasta vistiena; malta-mesa, kai rasta kiauliena)
        if re.search(r"\bmalt|farš", line, re.I) and any(kk.startswith("malta") for kk in keys):
            continue
        if any({k, kk} <= grp for kk in keys for grp in EQUIV):
            continue
        root = k.split("-")[0]
        if any(kk.split("-")[0] == root or root in kk for kk in keys):
            continue
        add(1, "need-truksta", f"Eilutė „{line}“ atrodo kaip „{prod[k]['n']}“, bet šio produkto nėra žymėse (need)")
    accepted = [f for f in out if (r["id"], f["code"]) in ACCEPTED]
    out = [f for f in out if (r["id"], f["code"]) not in ACCEPTED]
    for f in accepted:
        f["ok"] = ACCEPTED[(r["id"], f["code"])]
    return (out, round(smin), round(mass)) if not KEEP_ACCEPTED else (out + accepted, round(smin), round(mass))


def exposure(recipes, products, n=250, seed=7):
    """Kaip dažnai receptas patenka tarp 24 pirmų rezultatų su atsitiktiniais „tipiniais“ šaldytuvais.
    Tai populiarumo pakaitalas: dažniausiai rodomi patiekalai labiausiai paveikia vartotojus."""
    import random
    rnd = random.Random(seed)
    use = Counter(k for r in recipes for k in {x[0] for x in r["need"]})
    staples = {p["k"] for p in products if p.get("s")}
    common = [k for k, _ in use.most_common(90) if k not in staples]
    weights = [use[k] for k in common]
    seen = Counter()
    for _ in range(n):
        fridge = set()
        while len(fridge) < rnd.randint(6, 16):
            fridge.add(rnd.choices(common, weights)[0])
        owned = fridge | staples
        res = []
        for r in recipes:
            have = total = miss = 0
            ok = True
            for k, core, *alts in r["need"]:
                alts = alts[0] if alts else []
                st = k in staples
                if not st:
                    total += 1
                if k in owned or any(a in owned for a in alts):
                    if not st and (k in fridge or any(a in fridge for a in alts)):
                        have += 1
                    continue
                if core:
                    ok = False
                    break
                miss += 1
            if ok and have >= 2:
                res.append((miss, -have / max(total, 1), -have, r["total"], r["id"]))
        res.sort()
        for x in res[:24]:
            seen[x[-1]] += 1
    return {k: round(v / n, 3) for k, v in seen.items()}


SAFETY_HINT = re.compile(r"kiaušini|vištien|kalakut|malt\w* mės|pupel|stiklain|konserv|žali\w* žuv|tartar|sūdyt|marinuot")


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich import Enricher  # noqa: E402
EN = Enricher()


def run():
    recipes = load("recipes.json")
    products = load("products.json")
    prod = {p["k"]: p for p in products}
    stems = product_stems(products)
    loose = product_loose(products)
    meat_keys = {p["k"] for p in products if p["c"] in MEAT_GROUPS} | {"zelatina", "zuvu-padazas"}
    exp = exposure(recipes, products)
    rows = []
    for r in recipes:
        found, smin, mass = audit_recipe(r, prod, stems, meat_keys, loose)
        score = sum({3: 10, 2: 4, 1: 1}[f["sev"]] for f in found)
        sw = max([SAFETY_WEIGHT.get(c, 0) for c in EN.safety(r)] or [0])
        rows.append({"id": r["id"], "name": r["name"], "src": len(r["src"]), "checked": bool(r.get("chk")),
                     "safety": sw, "lt": r["origin"] == "Lietuva", "baking": r["cat"] in ("kepiniai", "desertai"),
                     "score": score, "exposure": exp.get(r["id"], 0.0), "issues": found})
    return rows


SAFETY_WEIGHT = {"konservavimas": 6, "zuvis-zalia": 6, "mesa-zalia": 6, "kiausiniai-zali": 5, "pupeles-sausos": 5,
                 "t-pauk": 5, "t-malta": 5, "t-kepenys": 5, "t-kiaul": 3, "t-jaut": 3, "t-zuvis": 3, "grybai": 2}


def priority(row):
    """Sulyginimo prioritetas: radinių balas + 30 × matomumas + maisto saugos svoris + lietuviškas patiekalas (populiarus
    vietoje) + kepiniai ir desertai (santykiai kritiški). Jau sulygintiems (≥2 šaltiniai) – 0,3 karto."""
    base = row["score"] + 30 * row["exposure"] + row.get("safety", 0) + (3 if row.get("lt") else 0) + (2 if row.get("baking") else 0)
    if row["src"] >= 2 or row["checked"]:
        base *= 0.3
    return round(base, 2)


def report(rows):
    cnt = Counter(f["code"] for r in rows for f in r["issues"])
    sev = Counter(f["sev"] for r in rows for f in r["issues"])
    flagged = [r for r in rows if r["issues"]]
    lines = ["# Automatinės receptų patikros ataskaita", "",
             "Sugeneruota `python3 build/audit.py --write`. Nekeiskite rankomis.", "",
             "Tai heuristinė patikra: ji randa *įtartinus* receptus, o ne įrodo klaidas. Vidutinės svarbos radiniai",
             "dažnai būna klaidingi aliarmai (pvz., ingredientas žingsnyje pavadintas kitu žodžiu).", "",
             f"Receptų: {len(rows)}. Su radiniais: {len(flagged)}. "
             f"Radinių: kritinių {sev[3]}, didelių {sev[2]}, vidutinių {sev[1]}.", "",
             "| Kodas | Kiekis |", "|---|---|"]
    lines += [f"| `{k}` | {v} |" for k, v in sorted(cnt.items())]
    lines += ["", "## Rizikingiausi ir dažniausiai rodomi (sulyginimo prioritetas)", "",
              "Prioritetas = radinių balas (kritinė 10, didelė 4, vidutinė 1) + 30 × matomumas + saugos svoris (žalia žuvis,",
              "konservavimas 6; paukštiena, malta mėsa, kepenėlės, žali kiaušiniai, pupelės 5; kiauliena, jautiena, žuvis 3)",
              "+ 3 lietuviškiems patiekalams + 2 kepiniams ir desertams.",
              "Matomumas – kokia dalis atsitiktinių „tipinių“ šaldytuvų parodo receptą tarp 24 pirmų.",
              "Receptų, jau sulygintų su ≥2 šaltiniais, prioritetas sumažintas.", "",
              "| # | Receptas | Šaltinių | Balas | Matomumas | Prioritetas | Radiniai |", "|---|---|---|---|---|---|---|"]
    top = sorted(rows, key=lambda r: -priority(r))[:120]
    for i, r in enumerate(top, 1):
        iss = "; ".join(f"{SEV_NAME[f['sev']]}: {f['msg']}" for f in sorted(r["issues"], key=lambda f: -f["sev"])[:3])
        lines.append(f"| {i} | {r['name']} (`{r['id']}`) | {r['src']}{' ✓' if r['checked'] else ''} | {r['score']} | "
                     f"{r['exposure']:.2f} | {priority(r)} | {iss.replace('|', '/')} |")
    lines += ["", "## Patikrinta rankiniu būdu ir pripažinta teisinga", ""]
    lines += [f"- `{i}` ({c}): {why}" for (i, c), why in sorted(ACCEPTED.items())]
    lines += ["", "## Visi radiniai", ""]
    for r in rows:
        if r["issues"]:
            lines.append(f"- **{r['name']}** (`{r['id']}`): " + "; ".join(f"{SEV_NAME[f['sev']]} – {f['msg']}" for f in r["issues"]))
    lines += ["", "## Visi kritiniai ir dideli radiniai", ""]
    for r in rows:
        big = [f for f in r["issues"] if f["sev"] >= 2]
        if big:
            lines.append(f"- **{r['name']}** (`{r['id']}`): " + "; ".join(f"{SEV_NAME[f['sev']]} – {f['msg']}" for f in big))
    return "\n".join(lines) + "\n"


def verify_report():
    """docs/SULYGINIMAS.md: kurie receptai sulyginti su šaltiniais, su kuo ir kas pakeista."""
    recipes = load("recipes.json")
    chk = [r for r in recipes if r.get("chk")]
    old = [r for r in recipes if not r.get("chk") and len(r["src"]) >= 2]
    one = [r for r in recipes if len(r["src"]) == 1]
    none = [r for r in recipes if not r["src"]]
    lines = ["# Receptų sulyginimas su šaltiniais", "",
             "Sugeneruota `python3 build/audit.py --write` iš `data/recipes.json`. Nekeiskite rankomis.", "",
             "Sulygintu vadinamas tik receptas, palygintas bent su 2 nepriklausomais receptais kitose svetainėse "
             "(kiekiai, santykiai, temperatūros, laikai, išeiga). Recepto tekstas visada parašytas savais žodžiais; "
             "`src` – tik domenai, kurių puslapiai tikrai perskaityti. Instrukcija: `docs/briefs/VERIFY_BRIEF.md`.", "",
             "| Būsena | Receptų |", "|---|---|",
             f"| Sulyginta šioje patikroje (`chk`) | {len(chk)} |",
             f"| Sulyginta rašant pirmąją versiją (≥2 šaltiniai, be `chk`) | {len(old)} |",
             f"| Remtasi 1 šaltiniu (nelaikoma sulygintu) | {len(one)} |",
             f"| Nesulyginta | {len(none)} |", "",
             "## Sulyginta šioje patikroje", "",
             "| Receptas | Data | Šaltiniai | Ką palyginome ir pakeitėme |", "|---|---|---|---|"]
    for r in sorted(chk, key=lambda r: r["name"]):
        lines.append(f"| {r['name']} (`{r['id']}`) | {r['chk']['d']} | {', '.join(r['src'])} | {r['chk']['n'].replace('|', '/')} |")
    return "\n".join(lines) + "\n"


def main():
    rows = run()
    if "--id" in sys.argv:
        i = sys.argv[sys.argv.index("--id") + 1]
        for r in rows:
            if r["id"] == i:
                print(json.dumps(r, ensure_ascii=False, indent=1))
        return 0
    sev = Counter(f["sev"] for r in rows for f in r["issues"])
    cnt = Counter(f["code"] for r in rows for f in r["issues"])
    print(f"Receptų {len(rows)}, su radiniais {sum(1 for r in rows if r['issues'])}; "
          f"kritinių {sev[3]}, didelių {sev[2]}, vidutinių {sev[1]}")
    for k, v in sorted(cnt.items()):
        print(f"  {k}: {v}")
    if "--write" in sys.argv:
        with open(os.path.join(ROOT, "docs", "AUDITAS.md"), "w", encoding="utf-8") as f:
            f.write(report(rows))
        slim = {r["id"]: {"score": r["score"], "exposure": r["exposure"], "priority": priority(r), "src": r["src"],
                          "issues": [[f["sev"], f["code"], f["msg"]] for f in r["issues"]]} for r in rows}
        with open(os.path.join(ROOT, "data", "audit.json"), "w", encoding="utf-8") as f:
            json.dump(slim, f, ensure_ascii=False, indent=0, sort_keys=True)
            f.write("\n")
        with open(os.path.join(ROOT, "docs", "SULYGINIMAS.md"), "w", encoding="utf-8") as f:
            f.write(verify_report())
        print("Įrašyta: docs/AUDITAS.md, docs/SULYGINIMAS.md, data/audit.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
