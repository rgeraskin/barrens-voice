"""Roles in a search or a need, as said («лф танк хил» - «ищу танка, хила», «лф2м хил» - «ищем ещё двоих хилов»,
«нид сова» - «нужна сова»), before the dictionary and unmask: the typed «лф3м» is still there.

After «ищу», «ищем», «лф», «LF» (and «лфм» right before a role) the roles are the accusative of a person - pymorphy
takes «танк» for a thing, so the forms are listed here; after «лф2м», «LF3M» - «ищем ещё двоих, троих» - the genitive
plural; roles typed one after another get commas. After «нид», «need» the verb agrees with the first role («нужен хил»,
«нужна сова», «нужны хилы», «нужны хил и танк»); before a number it stays the dictionary's «нужно». A role followed by
«есть» is there already, not sought («ищем танк, хил есть»). Latin roles («tank», «heal», «dps») are said in Russian
only there. A place the dictionary knows, in capitals, right after «LFM», «LFG», «LF2M» gets «в» («LFG BRD» - «ищу
группу в Глубины Чёрной горы»): the dictionary then declines it after the preposition.

The forms are marked as a dictionary replacement not to be declined (morph.MARKED, morph.KEEP): the dictionary leaves
marked text alone - in «м+ага» it found «ага», in «шам+ана» «шам». So a player's own entry for «хант» does not change
«ищу ханта»: these forms are this file's."""
from __future__ import annotations

import re

from .morph import KEEP

# a role: (nominative, accusative singular, genitive plural, nominative plural, gender), stressed; the class names
# are the dictionary's («прист» - «жрец», «лок» - «чернокнижник»)
FORMS = {
    "танк": ("т+анк", "т+анка", "т+анков", "т+анки", "m"),
    "хил": ("х+ил", "х+ила", "х+илов", "х+илы", "m"),
    "хилер": ("х+илер", "х+илера", "х+илеров", "х+илеры", "m"),
    "дамагер": ("дам+агер", "дам+агера", "дам+агеров", "дам+агеры", "m"),
    "рдд": ("д+альний дам+агер", "д+альнего дам+агера", "д+альних дам+агеров", "д+альние дам+агеры", "m"),
    "мдд": ("бл+ижний дам+агер", "бл+ижнего дам+агера", "бл+ижних дам+агеров", "бл+ижние дам+агеры", "m"),
    "маг": ("м+аг", "м+ага", "м+агов", "м+аги", "m"),
    "лок": ("чернокн+ижник", "чернокн+ижника", "чернокн+ижников", "чернокн+ижники", "m"),
    "вар": ("в+оин", "в+оина", "в+оинов", "в+оины", "m"),
    "рога": ("р+ога", "р+огу", "р+огов", "р+оги", "f"),
    "хант": ("ох+отник", "ох+отника", "ох+отников", "ох+отники", "m"),
    "пал": ("палад+ин", "палад+ина", "палад+инов", "палад+ины", "m"),
    "прист": ("жр+ец", "жрец+а", "жрец+ов", "жрец+ы", "m"),
    "шам": ("шам+ан", "шам+ана", "шам+анов", "шам+аны", "m"),
    "друид": ("дру+ид", "дру+ида", "дру+идов", "дру+иды", "m"),
    "сова": ("сов+а", "сов+у", "с+ов", "с+овы", "f"),
    "мункин": ("м+ункин", "м+ункина", "м+ункинов", "м+ункины", "m"),
}
# what is typed -> (the role, typed in the plural)
TYPED = {}
for role, words in {
    "танк": "танк tank", "хил": "хил хилл heal", "хилер": "хилер healer", "дамагер": "дд dd dps дамагер дамаг",
    "рдд": "рдд rdd rdps", "мдд": "мдд mdd mdps", "маг": "маг mage", "лок": "лок варлок lock warlock",
    "вар": "вар варр war warr warrior", "рога": "рога rogue", "хант": "хант hunt hunter", "пал": "пал pal pally paladin",
    "прист": "прист priest", "шам": "шам шаман sham shaman", "друид": "друид дру друль druid dru",
    "сова": "сова boomkin", "мункин": "мункин moonkin",
}.items():
    for w in words.split():
        TYPED[w] = (role, False)
for role, words in {
    "танк": "танки tanks", "хил": "хилы хиллы heals", "хилер": "хилеры healers", "дамагер": "дамагеры",
    "маг": "маги mages", "лок": "локи", "вар": "вары", "рога": "роги rogues", "хант": "ханты hunters", "пал": "палы",
    "прист": "присты priests", "шам": "шамы шаманы", "друид": "друиды druids", "сова": "совы",
}.items():
    for w in words.split():
        TYPED[w] = (role, True)

COLLECTIVE = {1: "одного", 2: "двоих", 3: "троих", 4: "четверых", 5: "пятерых", 6: "шестерых", 7: "семерых",
              8: "восьмерых", 9: "девятерых"}
WORD = re.compile(r"[^\W_]+|[,/+&]")
SEEK = {"ищу", "ищем", "лф", "lf"}
SEEK_MORE = {"лфм", "lfm"}                 # «ищем» before a role, else the dictionary's
GROUP = {"лфг", "lfg"}
NEED = {"нид", "need"}
NUMBERED = re.compile(r"\b(?:лф|lf)\s?([1-9])\s?(?:м|m)\b", re.IGNORECASE)
CAPITALS = re.compile(r"[A-ZА-ЯЁ]{2,5}")
FILLER = {"и", ",", "/", "+", "&", "ещё", "еще", "or", "and", "плюс"}
JOIN = {"and": " и ", "or": " или "}       # between roles in Russian; a bare gap, «+», «плюс», «/», «&» - a comma
HAVE = {"есть", "имеется", "имеются"}      # «хил есть»: there already


def _mark(form: str) -> str:
    return f"\x02{KEEP}{form}\x03"


def _roles_after(tokens: list[re.Match], i: int, place) -> list[int]:
    """Indexes of the role tokens that follow tokens[i] (fillers, a place before the first, «в/на X» after one between
    them), or [] when the next word is not a role - a number, «группу», «кто». A role «есть» after is not sought."""
    found, j = [], i + 1
    while j < len(tokens):
        word = tokens[j].group()
        low = word.lower()
        if low in TYPED:
            after = [t.group().lower() for t in tokens[j + 1:j + 3]]
            if after[:1] and (after[0] in HAVE or after[:2] == ["уже", "есть"]):
                break                                     # «ищем танк, хил есть»
            found.append(j)
        elif low in FILLER or (not found and place and CAPITALS.fullmatch(word) and place(word)):
            pass
        elif low in ("в", "на") and j + 1 < len(tokens) and found:
            j += 1                                        # «ищу танка в бфд»: the place, then maybe more roles
        else:
            break
        j += 1
    return found


def roles(text: str, place=None) -> str:
    """`text` with the roles after a search or a need in the forms the sentence asks for (see the module). `place`
    tells a place's name (dictionary.Dictionary.place); without it no «в» is put before one."""
    text = NUMBERED.sub(lambda m: f"ищем ещё {COLLECTIVE[int(m.group(1))]}", text)
    tokens = list(WORD.finditer(text))
    edits = []                                            # (start, end, new text)

    def join(a: re.Match, b: re.Match, form: str):
        gap = text[a.end():b.start()].strip().lower()
        if gap in ("", "+", "плюс", "/", "&"):
            edits.append((a.end(), b.end(), ", " + form))   # «танк хил» - «танка, хила»
        elif gap in JOIN:
            edits.append((a.end(), b.end(), JOIN[gap] + form))
        else:
            edits.append((b.start(), b.end(), form))

    for i, tok in enumerate(tokens):
        low = tok.group().lower()
        if low in COLLECTIVE.values() and i >= 2 and tokens[i - 1].group().lower() == "ещё":
            mode = "one" if low == "одного" else "many"  # «ищем ещё двоих» (made above)
        elif low in SEEK | SEEK_MORE:
            mode = "acc"
        elif low in NEED:
            mode = "need"
        elif low in GROUP:
            mode = "group"
        else:
            continue
        nxt = tokens[i + 1] if i + 1 < len(tokens) else None
        if (mode in ("one", "many", "group") or low in SEEK_MORE) and nxt is not None and place and \
                CAPITALS.fullmatch(nxt.group()) and place(nxt.group()) and text[tok.end():nxt.start()].isspace():
            edits.append((nxt.start(), nxt.start(), "в "))   # «LFG BRD» - «LFG в BRD»
        if mode == "group":
            continue
        found = _roles_after(tokens, i, place)
        if not found:
            continue
        if mode == "need":
            first, plural = TYPED[tokens[found[0]].group().lower()]
            verb = "нужны" if plural or len(found) > 1 else "нужна" if FORMS[first][4] == "f" else "нужен"
            edits.append((tok.start(), tok.end(), verb))
        elif low in SEEK_MORE and found[0] == i + 1:
            edits.append((tok.start(), tok.end(), "ищем"))   # «лфм хил» - «ищем хила»
        for n, j in enumerate(found):
            role, many = TYPED[tokens[j].group().lower()]
            if mode == "need":
                form = FORMS[role][3 if many else 0]
            else:
                form = FORMS[role][2 if mode == "many" or many else 1]
            if n:
                join(tokens[found[n - 1]], tokens[j], _mark(form))
            else:
                edits.append((tokens[j].start(), tokens[j].end(), _mark(form)))
    taken = []                                            # one edit per stretch of the text: the first made wins
    for start, end, new in edits:
        if any(start < b and a < end or (start == end and a < start < b) for a, b, _ in taken):
            continue
        taken.append((start, end, new))
    for start, end, new in sorted(taken, key=lambda e: (e[0], e[1]), reverse=True):
        text = text[:start] + new + text[end:]
    return text
