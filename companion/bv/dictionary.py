"""The addon's slang dictionary, applied here: whole words, phrases and stems ("дамагер*"), and the
regular expressions ("~pattern=replacement").

The default dictionary is read straight from the addon's Dictionary.lua (its `D.DEFAULT = [[...]]`)
and read again as soon as that file changes - so a change to the default works at once, with no
/reload (the client reads an addon's files only when it loads it). The player's own edits - their
layer over the default: entries changed or added, and default entries deleted - come from the addon
over the strip (kind "dict", in parts), and until then from its saved variables. A fresher default from
GitHub (bv/online_dictionary.py) replaces the addon's when its revision is newer (`use_online`).
"""
from __future__ import annotations

import re
from pathlib import Path

from .morph import KEEP     # what marks a «=!» replacement for the inflector

SAVED = "BarrensVoice.lua"
# The player's layer the addon keeps for us in its saved variables (as it sends it over the strip).
LUA_USER = re.compile(r'\["dictionaryUser"\]\s*=\s*"((?:[^"\\]|\\.)*)"', re.S)
DEFAULT_BLOCK = re.compile(r"D\.DEFAULT\s*=\s*\[\[(.*?)\]\]", re.S)     # its first part: what launchers up to beta 19 read
# its parts after that: "]] .. [[", Lua's line comments between them allowed (default_text)
DEFAULT_MORE = re.compile(r"(?:\s|--[^\n]*)*\.\.(?:\s|--[^\n]*)*\[\[(.*?)\]\]", re.S)
REVISION = re.compile(r"^D\.REVISION\s*=\s*(\d+)", re.M)      # the default's revision (tools/release.py)
# D.RENAMED as Dictionary.lua writes it: long strings, "[ [[old]] ] = [[new]]" or "= { [[new]], [[new]] }"
# (an empty one "{}" ends where it starts, not at the next table's "}"); read with Lua's comments taken out
RENAMED_BLOCK = re.compile(r"^D\.RENAMED\s*=\s*\{(?:\s*\}|(.*?)^\})", re.M | re.S)
# Lua's comments - a block "--[[ ]]", a line "--" - and its long strings, kept whole (a "--" in one is no comment)
LUA_COMMENT = re.compile(r"--\[(=*)\[.*?\]\1\]|--[^\n]*|(\[(=*)\[.*?\]\3\])", re.S)
RENAMED_ENTRY = re.compile(r"\[\s*\[\[(.*?)\]\]\s*\]\s*=\s*(\[\[.*?\]\]|\{(?:\s*\[\[.*?\]\]\s*,?)*\s*\})", re.S)
LONG_STRING = re.compile(r"\[\[(.*?)\]\]", re.S)
WORD = re.compile(r"[^\W_]+")
# a key that is a Russian name with an apostrophe («ун'горо», «зул'фаррак*»): it takes the name typed run together too -
# Latin ones do not («we're» would take «were»)
JOINED = re.compile(r"[^\W_]+(?:['’][^\W_]+)+")
CYRILLIC_KEY = re.compile(r"[а-яё]", re.IGNORECASE)
# a word joined to the one before or after it by an apostrophe: one word ("Лок'тар огар!" is no "лок")
APOSTROPHE_BEFORE = re.compile(r"[^\W_]['’]$")
APOSTROPHE_AFTER = re.compile(r"['’][^\W_]")
LUA_ESCAPE = re.compile(r'\\(\d{1,3}|.)', re.S)
SIMPLE = {"n": "\n", "t": "\t", "r": "\r", "a": "\a", "b": "\b", "f": "\f", "v": "\v"}


def unescape(body: str) -> str:
    """A Lua string literal's body as text (the game writes \\n, \\", \\\\ and \\ddd byte escapes)."""
    raw = bytearray()
    pos = 0
    for m in LUA_ESCAPE.finditer(body):
        raw += body[pos:m.start()].encode("utf-8")
        code = m.group(1)
        if code.isdigit():
            raw.append(int(code) & 0xFF)
        else:
            raw += SIMPLE.get(code, code).encode("utf-8")
        pos = m.end()
    raw += body[pos:].encode("utf-8")
    return raw.decode("utf-8", "replace")


GAMES = {"forever": "_forever_", "retail": "_retail_"}


def game_of(config: dict) -> str:
    """The game the companion works with: "forever" (default) or "retail" (config.json `game`, or
    the --retail / --forever switch)."""
    game = str(config.get("game") or "forever").lower()
    return game if game in GAMES else "forever"


def fixed_drives() -> list[str]:
    """The letters of the computer's local disks (not network, CD or USB sticks); C-H off Windows."""
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        mask = kernel32.GetLogicalDrives()
        return [d for i, d in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
                if mask >> i & 1 and kernel32.GetDriveTypeW(f"{d}:\\") == 3]      # DRIVE_FIXED
    except (AttributeError, OSError):
        return list("CDEFGH")


COMMON = ("World of Warcraft", "Games/World of Warcraft", "Program Files (x86)/World of Warcraft",
          "Program Files/World of Warcraft", "Blizzard/World of Warcraft", "Battle.net/World of Warcraft")


def wow_roots(config: dict) -> list[Path]:
    """The folders where this game (_forever_ or _retail_, as `game` says) may be, best first: the
    one the launcher found (`game_dirs`), `wow_dir` (the game folder or the World of Warcraft folder
    above it), then the usual places on every local disk - only this game's: with both installed,
    the other one's addon and saved variables must not be taken for this one's."""
    game = game_of(config)
    flavor = GAMES[game]
    roots = []
    known = (config.get("game_dirs") or {}).get(game)
    if known:
        roots.append(Path(known))
    if config.get("wow_dir"):
        given = Path(config["wow_dir"])
        roots.append(given.parent / flavor if given.name.lower().startswith("_") else given / flavor)
    for drive in fixed_drives():
        for base in COMMON:
            roots.append(Path(f"{drive}:/") / base / flavor)
    return roots


def find_saved(config: dict) -> Path | None:
    """The newest BarrensVoice.lua under WTF/Account/*/SavedVariables of the WoW installs we know."""
    found = []
    for root in wow_roots(config):
        account = root / "WTF" / "Account"
        if account.is_dir():
            found += [p for p in account.glob(f"*/SavedVariables/{SAVED}") if p.is_file()]
    return max(found, key=lambda p: p.stat().st_mtime) if found else None


def saved_voices(config: dict) -> str | None:
    """The voices last chosen in the addon ("f5" or "sapi") as its saved variables keep them; None
    when there are none yet."""
    path = find_saved(config)
    if path is None:
        return None
    match = re.search(r'\["voices"\]\s*=\s*"(\w+)"', path.read_text(encoding="utf-8", errors="replace"))
    return match.group(1) if match else None


def saved_flag(config: dict, name: str) -> bool | None:
    """An on/off setting of the addon (`fadeChat`, ...) as its saved variables keep it - as of the last
    logout or /reload; None when there is none."""
    path = find_saved(config)
    if path is None:
        return None
    match = re.search(r'\["' + re.escape(name) + r'"\]\s*=\s*(true|false)', path.read_text(encoding="utf-8", errors="replace"))
    return None if match is None else match.group(1) == "true"


PLURAL = re.compile(r"(\d+)(\s*)\[([^\[\]|]+)\|([^\[\]|]+)\|([^\[\]|]+)\]")
WORD_BEFORE = re.compile(r"(?<![\w'+-])([а-яё]+(?:-[а-яё]+)?)\s+$", re.IGNORECASE)


def plural_form(n: int, one: str, few: str, many: str) -> str:
    """Russian noun form after a number: 1, 21 - one; 2-4, 22-24 - few; 0, 5-20, 25-30 - many."""
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


ORDINAL = re.compile(r"<(\d{1,4})>")


def ordinals(text: str) -> str:
    """"<60>" -> "шестидесятый" (num2words; the declension after a preposition comes later)."""
    try:
        from num2words import num2words
    except ImportError:
        return ORDINAL.sub(r"\1", text)
    return ORDINAL.sub(lambda m: num2words(int(m.group(1)), lang="ru", to="ordinal"), text)


def plurals(text: str) -> str:
    """"5 [дамагер|дамагера|дамагеров]" -> "5 дамагеров" (written by the dictionary's regexes). After a
    preposition that asks the genitive, 2-4 take the plural too ("для 2 танк" - "для 2 танков", said
    "двух"): the form for 2-4 is the nominative count's, which the numbers would read as an ordinal
    ("для второго танка"); not after "нет", which may be an answer ("нет 2 танк" - "нет, два танка")."""
    from .text import GOVERNS

    # the same offsets; «=!»'s KEEP too, or a number right after it has no preposition before it (D12N1)
    unmarked = text.replace("\x02", " ").replace("\x03", " ").replace(KEEP, " ")

    def form(m):
        n, one, few, many = int(m.group(1)), m.group(3), m.group(4), m.group(5)
        before = WORD_BEFORE.search(unmarked, 0, m.start())
        if before is not None and before.group(1).lower() != "нет" and GOVERNS.get(before.group(1).lower()) == {"gent"}:
            few = many
        return m.group(1) + (m.group(2) or " ") + plural_form(n, one, few, many)
    return PLURAL.sub(form, text)


KEEP_CASE = "!"   # a replacement starting with it is never declined after a preposition: «скачки=!ск+ачки»


def default_text(lua: str) -> str | None:
    """The default dictionary in Dictionary.lua's text: D.DEFAULT's long strings joined, as Lua joins them
    («[[…]] .. [[…]]»). The entries a launcher before «=!» must not see (it would read «!» aloud) are in a part after
    the first: it read the first only. None when there is no D.DEFAULT."""
    first = DEFAULT_BLOCK.search(lua)
    if not first:
        return None
    parts, at = [first.group(1)], first.end()
    while True:
        more = DEFAULT_MORE.match(lua, at)
        if not more:
            return "".join(parts)
        parts.append(more.group(1))
        at = more.end()


def keep_case(value: str) -> tuple[str, bool]:
    """A replacement without its «!» and whether it had one (to stay as written: morph.KEEP)."""
    return (value[1:], True) if value.startswith(KEEP_CASE) else (value, False)


def parse(dictionary: str, log) -> list[tuple[re.Pattern, str]]:
    rules = []
    for line in dictionary.splitlines():
        line = line.strip()
        if not line.startswith("~") or "=" not in line:
            continue
        pattern, replacement = line[1:].rsplit("=", 1)
        try:
            compiled = re.compile(pattern.strip(), re.IGNORECASE)
        except re.error as e:
            log(f"словарь: регулярка «{pattern}» с ошибкой: {e}")
            continue
        try:
            compiled.sub(replacement.strip(), "")   # a bad group reference ("\\2"): said once, not on every line
        except (re.error, IndexError) as e:
            log(f"словарь: замена «{replacement.strip()}» регулярки «{pattern}» с ошибкой: {e}")
            continue
        rules.append((compiled, replacement.strip()))      # «!» kept: apply() reads it (keep_case)
    return rules


def norm(word: str) -> str:
    return word.lower().replace("ё", "е")


def key_of(line: str) -> str | None:
    """The identity of a dictionary line, as the addon's D.KeyOf: its normalised words ("*" for a
    stem), or for a regex its pattern (all before the last "="); None for a line that is no entry."""
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    if line.startswith("~"):
        return line.rsplit("=", 1)[0].rstrip() if "=" in line else line
    if "=" not in line:
        return None
    key = line.split("=", 1)[0].strip()
    star = key.endswith("*")
    words = [norm(w) for w in WORD.findall(key[:-1] if star else key)]
    return " ".join(words) + ("*" if star else "") if words else None


def renamed_to(new) -> list[str]:
    """The new keys of a renamed default entry (a value of the addon's D.RENAMED): a key, a list of
    keys, or keys joined by "\n" (as dictionary.json and `addon_renamed` carry a list)."""
    return [key for key in (new if isinstance(new, list) else str(new).split("\n")) if key]


def addon_renamed(lua: str) -> dict[str, str]:
    """The addon's D.RENAMED from the text of its Dictionary.lua, as dictionary.json carries it (several
    new keys joined by "\\n"): the table written with long strings, as that file writes it (a test holds
    it to what LuaJIT makes of the file)."""
    block = RENAMED_BLOCK.search(LUA_COMMENT.sub(lambda m: m.group(2) or "", lua))
    if not block or block.group(1) is None:
        return {}
    return {old: "\n".join(LONG_STRING.findall(new)) for old, new in RENAMED_ENTRY.findall(block.group(1))}


def merged(default: str, user: str, renamed: dict | None = None) -> list[str]:
    """The entry lines of the player's dictionary: the default's, with the player's layer on top -
    its lines replace the default's of the same key or add new ones, and a line "!<default line>"
    deletes that default entry. `renamed` (old key -> new keys of a default entry, as the addon's
    D.RENAMED): who edited or deleted the old entry does not get the new ones beside it."""
    touched = {key_of(line.strip()[1:] if line.strip().startswith("!") else line) for line in user.splitlines()}
    gone = {key for old, new in (renamed or {}).items() if old in touched for key in renamed_to(new)}
    lines: dict[str, list[str]] = {}
    for line in default.splitlines():
        key = key_of(line)
        if key and key not in gone:
            lines.setdefault(key, []).append(line.strip())
    own: dict[str, list[str]] = {}
    for line in user.splitlines():
        line = line.strip()
        if line.startswith("!"):
            lines.pop(key_of(line[1:]) or "", None)
            continue
        key = key_of(line)
        if key:
            own.setdefault(key, []).append(line)
    lines.update(own)
    return [line for group in lines.values() for line in group]


class Dictionary:
    def __init__(self, config: dict, log, addon: Path | None = None):
        self.config, self.log = config, log
        self.addon = addon                         # the addon's folder (found by the caller)
        self.default, self.default_stamp = "", None
        self.revision = 0                          # the addon's default's (D.REVISION)
        self.renamed: dict[str, str] = {}          # ... and its renamed keys (D.RENAMED)
        self.online: dict | None = None            # the default from GitHub (online_dictionary), if newer
        self.user, self.user_path, self.user_stamp = "", None, None
        self.rules: list[tuple[re.Pattern, str]] = []
        self.exact: dict[str, str] = {}
        self.stems: list[tuple[str, str]] = []
        self.phrases: dict[str, list[tuple[list[str], bool, str]]] = {}
        self.from_addon: str | None = None        # id of the layer the addon sent over the strip
        self.parts: dict[str, dict[int, str]] = {}

    # --- sources -----------------------------------------------------------------------------

    def receive(self, options: dict, text: str) -> None:
        """A part of the player's layer sent by the addon ("id=..;part=i;of=n"); used once complete.
        From then on the saved variables (stale until the next /reload) are not read."""
        set_id, part, total = options.get("id", ""), options.get("part", ""), options.get("of", "")
        if not (set_id and part.isdigit() and total.isdigit()):
            return
        if set_id == self.from_addon:
            return                                # resent unchanged
        parts = self.parts.setdefault(set_id, {})
        parts[int(part)] = text
        if len(parts) < int(total):
            return
        joined = "\n".join(parts[i] for i in sorted(parts))
        self.parts = {}
        self.from_addon = set_id
        self.user = "" if joined == "-" else joined
        self._rebuild("правки из игры")

    def refresh(self) -> None:
        """Re-read what changed (cheap: stat calls): the addon's Dictionary.lua - the default - and,
        until the addon has sent the player's layer, its saved variables."""
        changed = []
        lua = self.addon / "Dictionary.lua" if self.addon else None
        if lua and lua.exists():
            stamp = lua.stat().st_mtime
            if stamp != self.default_stamp:
                text = lua.read_text(encoding="utf-8", errors="replace")
                default = default_text(text)
                if default is not None:
                    revision = REVISION.search(text)
                    self.default, self.default_stamp = default, stamp
                    self.revision = int(revision.group(1)) if revision else 0
                    self.renamed = addon_renamed(text)
                    changed.append("стандартный")
        if not self.from_addon:
            path = self.user_path if self.user_path and self.user_path.exists() else find_saved(self.config)
            if path is not None:
                stamp = path.stat().st_mtime
                if path != self.user_path or stamp != self.user_stamp:
                    self.user_path, self.user_stamp = path, stamp
                    match = LUA_USER.search(path.read_text(encoding="utf-8", errors="replace"))
                    user = unescape(match.group(1)) if match else ""
                    if user in ("-",):
                        user = ""
                    if user != self.user:
                        self.user = user
                        changed.append("правки")
        if changed:
            self._rebuild(" и ".join(changed))

    def use_online(self, data: dict) -> None:
        """The default from GitHub (online_dictionary.load): used while it is newer than the addon's."""
        self.online = data
        self._rebuild(f"онлайн, {data.get('date') or data['revision']}")

    def base(self) -> tuple[str, dict]:
        """The default in use and its renamed keys: the online one when newer than the addon's. The
        addon's own renames count here too: an addon updated during play brings its new default at
        once, while the player's layer is the old addon's (D.Migrate runs at the next /reload)."""
        if self.online and self.online["revision"] > self.revision:
            return self.online["text"], self.online.get("renamed", {})
        return self.default, self.renamed

    def _rebuild(self, why: str) -> None:
        default, renamed = self.base()
        lines = merged(default, self.user, renamed)
        self.rules = parse("\n".join(line for line in lines if line.startswith("~")), self.log)
        self.exact, self.stems, self.phrases = {}, [], {}
        implied = []                                  # (word, star, value): JOINED keys' run-together spellings
        for line in lines:
            if line.startswith("~") or "=" not in line:
                continue
            key, value = (part.strip() for part in line.split("=", 1))
            star = key.endswith("*")
            words = [norm(w) for w in WORD.findall(key[:-1] if star else key)]
            if not words:
                continue
            if len(words) == 1 and not star:
                self.exact[words[0]] = value
            elif len(words) == 1:
                self.stems.append((words[0], value))
            else:
                self.phrases.setdefault(words[0], []).append((words, star, value))
                if JOINED.fullmatch(key[:-1] if star else key) and CYRILLIC_KEY.search(key):
                    implied.append(("".join(words), star, value))        # «унгоро», «зулфаррака»: players type them so
        for word, star, value in implied:
            # weaker than an entry of its own that takes the word, before or after it, an exact one or a stem (a
            # player's «зулфаррак*», «унгор*»)
            if word in self.exact or any(word.startswith(stem) for stem, _ in self.stems):
                continue
            if star:
                self.stems.append((word, value))
            else:
                self.exact[word] = value
        for group in self.phrases.values():
            group.sort(key=lambda e: -len(e[0]))
        self.stems.sort(key=lambda e: -len(e[0]))
        self.log(f"словарь ({why}): записей {len(self.exact) + len(self.stems) + sum(map(len, self.phrases.values()))}, "
                 f"регулярок {len(self.rules)}")

    # --- applying ----------------------------------------------------------------------------

    def knows(self, word: str, stems: bool = True) -> bool:
        """Whether `word` is an entry of its own («noob», «loot») or, with `stems`, takes a stem («бафнуть»): a word, not
        a typo."""
        word = norm(word)
        return word in self.exact or (stems and any(word.startswith(stem) for stem, _ in self.stems))

    def place(self, word: str) -> bool:
        """Whether `word` is the dictionary's for a place: its reading - an entry's, else a regex's («НП» in capitals
        only) - starts with a capital («BRD», «бфд» - «Глуб+ины Чёрной горы», «Непроглядная пучина»); a role's or a
        phrase's does not («дд» - «дам+агер», «LFM» - «ищем ещё»)."""
        from .morph import strip_marks
        value = self.exact.get(norm(word), "").lstrip("!")
        if not value:
            said = strip_marks(self.apply(word, mark=True)).lstrip("\x06")
            value = said if said != word else ""
        return value[:1].isupper()

    def apply_words(self, text: str) -> str:
        """`text` with the dictionary's words, phrases (longest first) and stems replaced. A
        replacement is marked (\\x02...\\x03) to be declined after a preposition - unless it took
        the ending typed in chat (a stem, a phrase ending in "*"): its case is right already. Discord's
        ":codes:" go first: their words are no entries (":lol:" became ":л+ол:", no code any more). Text marked
        already (roles.py's forms) is left as it is: «м+ага» is no «ага»."""
        from .morph import MARKED
        from .text import EMOJI_CODE
        text = EMOJI_CODE.sub(" ", text)
        if "\x02" in text:                       # each stretch between marked ones on its own: no phrase across them
            parts, last = [], 0
            for m in MARKED.finditer(text):
                parts += [self.apply_words(text[last:m.start()]), m.group()]
                last = m.end()
            return "".join(parts + [self.apply_words(text[last:])])
        tokens = list(WORD.finditer(text))
        out, last, i = [], 0, 0
        while i < len(tokens):
            t = tokens[i]
            word = norm(t.group())
            value = span = None
            took_ending = False
            for words, star, entry in self.phrases.get(word, []):
                suffix = self._match(words, star, tokens, i)
                if suffix is not None:
                    value, span, took_ending = entry.replace("*", suffix.lower()), len(words), star
                    break
            if value is None and word in self.exact:
                value, span = self.exact[word], 1
            if value is None:
                for stem, entry in self.stems:
                    if word.startswith(stem):
                        # the ending in lower case, as the replacement is: «ХУЕВО» is «хуёво», not «хуёвО»
                        value, span, took_ending = entry.replace("*", t.group()[len(stem):].lower()), 1, True
                        break
            if value is None or self._glued(text, t.start(), tokens[i + span - 1].end()):
                i += 1
                continue
            out.append(text[last:t.start()])
            value, keep = keep_case(value)
            out.append("" if value == "" else value if took_ending else "\x02" + (KEEP if keep else "") + value + "\x03")
            last = tokens[i + span - 1].end()
            i += span
        out.append(text[last:])
        return "".join(out)

    @staticmethod
    def _glued(text: str, start: int, end: int) -> bool:
        """Whether text[start:end] is part of a word with an apostrophe ("Лок'тар", "ок'ей"): no entry."""
        return bool(APOSTROPHE_BEFORE.search(text, 0, start) or APOSTROPHE_AFTER.match(text, end))

    @staticmethod
    def _match(words, star, tokens, i):
        """The suffix of a starred last word ("" if none) when `words` match the tokens from `i`."""
        if i + len(words) > len(tokens):
            return None
        for k, w in enumerate(words):
            token = tokens[i + k].group()
            if k == len(words) - 1 and star:
                if not norm(token).startswith(w):
                    return None
                return token[len(w):]
            if norm(token) != w:
                return None
        return ""

    def apply(self, text: str, mark: bool = False) -> str:
        """`text` through the regexes; with `mark`, each replacement wrapped in \\x02...\\x03 so it
        can be declined after a preposition, like the word replacements of `apply_words` - and so the
        regexes after it leave it alone ("уровень 40" made of "лок40" is no "40 к" for the "к" rule)."""
        for pattern, replacement in self.rules:
            replacement, keep = keep_case(replacement)
            try:
                if mark:     # «!»: still marked (no later regex touches it), but with morph.KEEP - not declined
                    text = pattern.sub(lambda m, r=replacement, k=keep: "\x02" + (KEEP if k else "") + m.expand(r) + "\x03",
                                       text)
                else:
                    text = pattern.sub(replacement, text)
            except (re.error, IndexError) as e:
                self.log(f"словарь: замена «{replacement}»: {e}")
        return plurals(ordinals(text))
