# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

> MAJOR is still 0 ([spec item 4](https://semver.org/spec/v2.0.0.html#spec-item-4)): MINOR carries everything that is not purely a fix — new features and BREAKING changes alike — and PATCH is fixes and docs only (0.2.1 predates this rule and added features too). Every breaking change is titled `BREAKING:` — a name, a command, a file or a setting that no longer works as it did — so `grep BREAKING` over this file lists them all.
>
> Release dates are the GitHub release's publication date (UTC). Versions before 0.4.0 had no GitHub release: their date is the release commit's, and their tags were set later on those commits.

## [0.7.0] - Unreleased

### Added

- A search in the dictionary

  «Найти» over the «Словарь» tab's list (~1300 lines with CatChat's entries): the box scrolls to the place and highlights it, Enter or «Далее» the next one, «3 из 12» or «не найдено»; the case, ё/е and the stress marks not counted («копи» finds «к+опи»).

- A blacklist: channel and yell lines with its words are not read

  «Каналы и чтение» → «Чёрный список…»: words and phrases, one a line, a part of the line, the case and ё/е not counted; whispers, the guild, the group and one's own lines are always read. With «Прятать окно чата» such a line still shows the window (a repeat does not). A portal seller's advert was read 14 times an evening.

- Repeats are not read

  «Не читать повторы» (on): the same line of a player in the numbered channels and yells is read once - an advert sent at once to «Общий», «Торговля» and «Оборона» was read four times in 8 s - and again only 10 minutes after it was read (`repeatMinutes`).

### Changed

- A stretched word is read as typed normally

  «нееееет», «спасииибаааа», «goooo», «МУуууууууу», «почеМУУУУ» went to the voice as typed (88 lines of 6637 in the logs): a letter three times or more in a row is one now, before the dictionary, so «спасибооо» is found as «спасибо»; a word of one letter keeps three («ммм»), a word pymorphy knows («длинношеее»), short Latin («www») and Roman numbers stay. A word in mixed case keeps its case as typed («почеМУ»).

- Numbers: units, fractions, thousands, ordinals

  «10 мин», «через 2 ч» are «десять минут», «через два часа» (was «десять мин»); «1.5к» «полторы тысячи», «3.5 к хп» «три тысячи пятьсот здоровья», «1.5 минуты» «полторы минуты», «до 1.5 мин» «до полутора минут» (was «один.пять»); «1к2» 1200; «10 000» one number (was «десять ноль»); «3ья» «третья», «в 90е» «в девяностые», «5м уровне» «пятом уровне»; a number with no noun after it takes the preposition's case: «за 1000» «за одну тысячу», «по 1» «по одному».

- Roles after a search or a need are said as a sentence

  «лф танк хил» is «ищу танка, хила»; «лф2м хил» «ищем ещё двоих хилов», «LF2M heal» the same; «нид сова» «нужна сова» (was «нужно сова»), «нид хилы» «нужны хилы»; «LFG BRD» «ищу группу в Глубины Чёрной горы»; «бфд» is BFD. Roles have their own forms (pymorphy takes «танк» for a thing); Latin roles are Russian only after LF, LFM, need.

- More addon lines are not read with «Не читать сообщения аддонов»

  A name of two or three Latin words before the colon («RestedXP Guides: Flying to…», «Deadly Boss Mods:»), Polestar, RXP, Questline, LittleWigs, Attune, Deathlog and more; a quest's progress with no addon name (a counter and a quest link in one line) and a damage meter's line («1. Имя 12.3K (45.2%)»).

- «8)» after a word is a smile, said as «8-)» is

  «перерос 8)» was «перерос восемь» (every «8)» after a word in the logs, 17.11-02.12, was a smile): now «…И улыбается.», unless the word before it is one a number follows («нас 8)», «сбор в 8)», «лвл 8)», «осталось 8)», a preposition, a number) or it closes a bracket («сбор сегодня (в 8)») - then as typed; after a word that ends a phrase («ура! 8)») it is a smile. «8))» a smile, «8)))» a laugh. Glued to a Russian word, «ещё8)» was «ещёвосемь»: the smile too, «лвл8)» a level.

- A window shown for a line that is read stays up while it is read

  With «Прятать окно чата» and «Показывать при…», a guild, group or whisper line showed its window for 10 s from its coming, and the window went before the voice had said it (six guild lines in 30 s, a long line in two parts, lines waiting for CatQuest). The addon keeps a clock of the program's queue: 9 signs a second for race voices and 14 for Windows voices at «Скорость» 100, the sound 2.5 and 0.7 s after a line comes (0.6.0b2-b3's logs); the window stays till the line's estimated end and 2 s more, 10 s at least, a minute at most.

- «Что нового» closes with a button

  «Закрыть окно» at the right end of the window's bottom row, a little apart from the changelog's «Копировать» and «Открыть»; the row's name «Изменения» goes (the line above says it) and the window is 620 wide (was 580), so the address keeps its room.

### Removed

- `f5_first_sentence` in config.json

  A race voice's line of several sentences always starts with its first part (0.6.0's default); the key in an old config.json does nothing, and a bug report leaves it out (and `audio_wasapi`).

### Fixed

- Slang shouted in capitals is read as a word, not letter by letter

  «ПРОДАМ СТАК РУДЫ» was «эс-тэ-а-к+а», «ДРОП» «дэ-эр-о-п+э»: a word in capitals pymorphy does not know that begins with two consonants was taken for an abbreviation. Two consonants a Russian word starts with («ст», «др», «тр», «пл», «шм»…), then a vowel, in a word of four letters or more are a syllable now; «ППС», «МВД», «ПТУ», «СМИ» are still spelt.

- «РОГА» in capitals reads «р+ога», not «р+огА»

  The rogue's entry was a regex that gave back the ending as typed; each form is an entry of its own now («рога», «рогу», «рогами»…).

## [0.6.0] - 2026-12-03

### Added

- The addon's third-party parts and their licences in one file

  `THIRD_PARTY_NOTICES.txt` in the addon folder says what comes from other addons and carries their MIT texts: from CatQuest (daniilcathey) the minimap button's frame, drag and square placement, the «Помощь» tab's address box and two lines of the dictionary's code; from CatChat 615 chat abbreviations. Everything else is Barrens Voice's own.

- With the detailed log, each line's sound is kept

  `log_details`, on by default - so every install keeps them: the sound of each chat line as it goes to the sound device, before the volume, in `logs\heard\` (the newest 50, named by date and time; the device check at the start and a line played again after a pause are not kept). As a line starts to play the log says «звук: heard\… — Вася: начало строки», a long line's parts with «(2/3)»: with a queue it comes after other lines' «к синтезу», so the name and the first words pair it. A line heard cut is found so: a cut in the file is the synthesis's, a whole file points at the playing. A folder that cannot be written is said once in the log, and the lines play on.

- The installer puts the addon into the games

  After installing, a page «Аддон в игры» lists the World of Warcraft clients found (Forever and retail, found as the launcher finds them), each with its folder and the addon there («установлен 0.4.0, обновится до 0.6.0», «аддон не установлен»), every box ticked; with retail found, a line under the list says the addon is little tested there. Next installs the addon into the ticked ones; one that fails is said, with the launcher's «установить аддон» to try again. No game found, or a silent install: no page.

- The log says how soon a line was heard

  With `log_details` each race voice line gets «до звука 0.83 с (MME, задержка выхода 120 мс)» under it: from the line's arrival to its first sound, and the output. A take made again for an ending too near its end is said without Whisper too («конец впритык, ещё раз длиннее (без Whisper)»), so the logs tell how often that is. And «к синтезу» (the text F5 gets) is logged for every line, one F5 gets as typed too, so the verdicts under it are that line's. The sound stays on MME's sound mapper: WASAPI, tried in the betas (`audio_wasapi`), brought no gain to be seen in the logs and did not follow Windows' default output; it is gone (docs/adr/0010).

- The installer takes the CUDA build only where it runs

  The CUDA build's libraries are CUDA 13: they need a driver for CUDA 13 (R580 or newer) and a GeForce 16, 20 or newer. The installer reads both from nvidia-smi (the CUDA version in its header; the driver's number when the header has none) right after Python is downloaded, before the libraries. A driver too old: it asks «Обновить драйвер NVIDIA?» - yes (the default) opens NVIDIA's driver page and stops, to be run again after the update; no installs the DirectML build (the game may stutter while a line is made). A card too old for CUDA 13: the DirectML build, said why. Before, any NVIDIA driver got the CUDA build, and an old one left the race voices off. A driver too old to know the card's compute capability is asked again without it. Updates keep the build an install was made with: an install that got CUDA on an old driver gets DirectML by running the installer again.

- The installer's steps on its own page, not in a console window

  «Скачиваю Python и библиотеки…» and «Скачиваю модели голосов…» each with the line it is at below (uv's, the program's), all of it in Setup's log. A step that fails asks to go again (what is downloaded is not downloaded again); a program not installed gets no addon page and no launcher, models not downloaded are fetched at the first start. Before, a failure left a console window paused.

- The sound device is checked at the start

  A tenth of a second of silence through the output when the program starts: a device that does not open is said then (the log, the launcher's yellow line), not at the first chat line.

- «Голоса рас: Качество · Баланс · Скорость» in the launcher's settings

  F5's steps a line (`f5_steps`): 10 (Качество, the default), 8 (Баланс) or 6 (Скорость), the number in each choice's hint. 8 and 6 are the same model with its step tables put on a coarser grid (after the fork sokol-rc/barrens-voice): a line is made about a fifth (8) or half again (6) sooner and the video card is freed sooner. With DirectML each step is one hitch of the game's frame, about 70 ms (up to 110) whatever the number of steps: 8 has a fifth fewer of them, 6 about 40 % fewer (measured with DirectML on an NVIDIA card and a stand-in for the game; with CUDA there are none), and the hints say so. By ear nearly the same; a stress on the wrong syllable now and then is F5's own at any number of steps, 10 too (docs/bugs.md), and at 6 a long line has some noise now and then. The rewritten model is made at the first choice (a couple of seconds) and kept in the cache, about 660 MB: another number replaces it, 10 removes it; a rewrite that fails falls back to 10, said in the log. Each choice's hint says what it brings. The program gets the `onnx` package for it.

### Changed

- A race voice's take is made again only when its speech runs into its last 20 ms

  `CUT_TAIL` 0.06 → 0.02 s: with 0.06 the game made again 76 % of the lines (0.6.0b2–b3's logs, 1391 of 1839), a second longer each, and the player heard every such take of the lab whole, under 0.02 s too. In the lab 0.02 catches a third of the takes at the program's length, 0.06 half. A line heard cut is found in `logs\heard\` (the detailed log) to see where.

- A dictionary key with an apostrophe takes the name typed run together

  «ун'горо» takes «унгоро» too, a stem «зул'фаррак*» «зулфаррака»: players type the names so. It took «ун горо» and «Ун’Горо» already. An entry of its own that takes the word - exact or a stem («зулфаррак*», «унгор*») - wins; Russian keys only («we're» would take «were»).

- Stresses: RUAccent reads a line in lower case

  RUAccent looks a homograph up in its table as written, and the table is in lower case: a word with a capital missed its context model and got one default stress («Прид+ержите моё пиво», «Посл+е пары банов», «Аллея Чест+и», «Песни В+ойны», «Кат+я»). Now it reads as the same word typed in lower case. On 2125 chat lines from the log, 14 words came out better and 4 worse; of those, «Степи» (the zone, so a real steppe too: «в широкой степи») and «Леса Ночной Песни» are now in the dictionary, with the other names from the game's tables RUAccent misreads in lower case («Глуб+ины Чёрной горы», «Келебрас Пр+оклятый», «Остров+а Эха», «Пол+я Великанов», «Пл+ети»), and «БРД» got its «Глуб+ины». The marks go back onto the text as written, so the speech gets the same letters.

- A race voice's line of several sentences starts sooner: its first part plays while the rest is made

  `f5_first_sentence` in config.json (on; not in the launcher's settings). The line is cut where it is made in parts anyway (a question after statements), else after its first sentence only when it and the rest have four words each: every extra piece costs F5 nearly a short line's work, so «привет) го в данж» stays whole. A short pause after the first part. `false`: the line made whole and played as one, as in 0.5.0.

- Dictionary

  «хуево» as «хуёво» in every form («хуевый», «хуёвина», «до хуев»): the «ё» list the program restores from has no swear words. «хуева туча» (a lot) stays «х+уева т+уча» in its forms, «хуевато» is «хуев+ато».

  «чекну» (check) as «ч+екну» in every form («чекни», «чекнул»), «чекать» as «ч+екать».

  «морока» as «мор+ока» in its five forms, not declined («без мороки»): RUAccent took it for «м+орок».

  «т.е.» as «то есть» (glued to the next word too: «т.е.я пас»), «емае» as «ёма+ё», not declined («о емае»).

  «т1», «t2» (an armour set's tier, 0 to 21: retail's go that far) as «тэ один», «тэ два» - they were «тодин»; a word on its own only, not «5т1». The number is spelt by the rule, so it does not agree with the next word («т2 сет» is «тэ два сет», not «тэ второй сет»).

  «усе» as «всё», not declined («за усе спасибо»).

  «нзч», «незачто» and «не за что» typed in full as «н+езачто», one word as it is said: RUAccent left «не» unstressed and stressed «что», and it was heard as «ни за что́». «np» is «без проблем» now, as «нп» (it was «не за что» too).

  A Latin «c» after a number reads as the Cyrillic «с» does: silver («50c», «50 c», «2g50c»), seconds after a cooldown or a cast, after «через» and before «кд» («кд 5c»), and copper after a silver amount, the Cyrillic «м» too («2g 50s 30c», «50с 30м» - «тридцать меди») - «50c» sounded «пятьдесят си». Rules of their own before the «с» ones, so those keep their keys.

  «аук» (the auction house) as «аукци+он», as its other forms: it was «аукц+ион».

  «Огри», «Оргри» (Orgrimmar) as «+Огри», «+Оргри», «Андер» (the Undercity) as «+Андер» in its forms, not declined: RUAccent said «огр+и», «анд+ер».

  «Ун'Горо» as «Ун'Г+оро» (uhn-GOH-roh, warcraft.wiki.gg), typed with an apostrophe, a space, a dash or as one word, not declined: RUAccent left it unstressed.

  «Зул'Фаррак» typed in full in its forms («из Зул'Фаррака») and run together («зулфаррак»), «ЗФ» and «ZF» as «Зул'Фарр+ак», the stress at the end as in «Зул'Гур+уб» and «Ан'Кир+адж», as the player says: «ЗФ» was «Зул'Ф+аррак», after the English.

  615 entries from the dictionary of the CatChat addon (MIT, (c) 2026 Daniil (daniilcathey), its text in the addon's `THIRD_PARTY_NOTICES.txt`): chat abbreviations («крч» «короче», «пхд» «походу», «спсб» «спасибо»), «-нибудь» typed «нить» («кто нить», «ктонить»), places, dungeons and characters in Latin as players say them, classes and combat, trade, letter abbreviations. Only those read the same in any context; their readings brought to ours («auc» «аукци+он», «ogri» «+Огри», «ук» «П+одгород», letters as «эн-пэ-+эс»), and «спд», «чип», the Cyrillic «ан'кираж», «хпс», «фпс», «бафф», «сл», `org` and `w me` left out (spell damage; a Russian word; RUAccent's «Ан'Кир+аж» kept; our rules want «хпс», «фпс» as typed - «2 к хпс», «скачки фпс»; our stems say «б+аффы»; «сл» is «следующий» in chat; `org` took «wowhead.org», `w me` «go w/ me»). «рди», «реди», `ready` read «р+еди», not «готов» («все готов?»). Entries that declined badly after a preposition - phrases («из гуда джоб», «из Таррена Милл»), letters («с дэ-бэ-+эмами»), words pymorphy takes for plurals («с айтемами», «в офферы») - are «=!», in the dictionary's second part.

  Names stressed as the player says them, in every form: «Ар+ати», «Тан+арис», «Лордер+он», «Дрен+ор», «+Артас», «Сульф+урас», «Дарн+ас», «Терам+ор», «таур+ен», «м+урлок» (RUAccent: «+Арати», «Танар+иса», «Л+ордерон», «Др+еноре», «Арт+аса», «Сульфур+аса», «Д+арнас», «Тер+амора», the last two unstressed). Entries whose reading holds one get it too («АБ» «Низина Ар+ати», «goa» «дар +Артаса»): a replacement is not read by the dictionary again.

  «Мулгор» as «М+улгор» in its forms, the stress the player says: RUAccent said «Мулг+ор», and nothing in its other forms.

  «прокает», «прокнуло» (a proc) and their forms as «пр+окает», «пр+окнуло»: RUAccent said «прок+ает», «прокн+уло». Form by form, not a stem: «прокачка», «прокат» stay.

  «по чем» typed apart as «почём» (a price): it was read «по чем». One word, «почем», had its «ё» already.

  PvE and ПВЕ as «пэвэ+е», PvP and ПВП as «пэв+э п+э», as a player chose by ear: PvE was spelt «пэ-вэ-й+е», and declined after a preposition («для пве» was «для пэ-вэ-йи», «в пве» «в пэ-вэ-йю»). Neither is declined now («для пвп», «в пве»): the entries are in the dictionary's second part, as every «=!» one. «пвпшник», «пвпшер» stay as they were. ВК and VK (VKontakte) as «вэк+а», not declined either («в вк», «из вк»).

  A Roman number II to IV or VI to VIII after a Russian word - a rank in an enchant's or an item's name («ловкость IV») - as a word («чет+ыре»): F5 read the Latin letters. In capitals only; «I» stays (it is the English «I» too), and «V» (a key: «жми V»).

- The addon is marked for retail 12.1.7

  `## Interface: 16001, 120107` (was 120105, 12.1.5): retail lists it as up to date again.

- A question is said as F5 says it: the question intonation is off

  By ear (four race voices, three takes each): the rise at a yes/no question's end made orcs and taurens rasp or crack and was no better on the clean voices, and a wrong stress at the end of a question («коп+и» for «к+опи») is in F5's own take, which the rise cannot mend; the peak on a question word («Кто идёт?») was barely heard, a little on women's voices only, and now and then rasped on the orc. `question_shaping` in config.json (`false`) turns both back on. A yes/no question now sounds more like a statement: F5 itself lifts its end in about one in twenty. The fixes below to how a question rises or falls (a question word after the speaker's name, «Почём стак?», a preposition before the question word) are heard with it on.

### Fixed

- A question with a question word falls after the speaker's name too

  With names said (the default) the name and the line are one piece for F5 («Вася спрашивает: Кто идёт?»), and the question word was looked for at «Вася»: never found, so every such question ended lifted, as a yes/no question. The question word is now looked for at the sentence's start, then after each colon in it («Вася спрашивает: Что лучше: меч или топор?»); a «?» alone after the name still ends lifted.

- A price question falls, as any question with a question word

  «Почём стак?» ended lifted, as a yes/no question: «почём» was not among the question words. It is now, and the peak goes to its «ё».

- A question with a preposition before its question word falls too

  «За сколько продашь?», «С кем идёшь?», «В чём дело?», «У кого есть ключ?» ended lifted, as yes/no questions: only particles («а», «ну») were skipped before the question word. One preposition is now skipped as well («до скольки», «вместо кого», «насчёт чего»), the question words are there in every case («чём», «ком», «какому», «скольки», «чьей») and as chat spells them («чё», «чо», «шо», «скок», «нафига»); «С кем-то идёшь?», «Знаешь, кто идёт?» stay yes/no questions.

- A dictionary word declined after a preposition keeps its own «е» and its stress

  pymorphy wrote «ё» where the word has «е», and the stress went with it: «для гномер» was «для Гномрёгана», «для ratchet» «для рэтчёта». The part the declined form shares with the replacement is now taken as the replacement writes it: «для Гномрег+ана», «для рэтчета».

- The minimap button follows the edge of a square minimap

  With a square minimap (OneForAll's «Квадратная миникарта», ElvUI and the like) the button went round it as if it were round. It now asks `GetMinimapShape()`, the minimap addons' common agreement, after CatQuest's button: on the edge in a square quarter, on the circle in a round one; no such function - round. The shape is asked again a second after login: a minimap addon loaded after this one (OneForAll) makes the minimap square at its own login, after ours. A minimap made square during the game moves the button at the next drag or `/reload`.

- The chat no longer starts a word in CatQuest's pause between quests taken in a row

  With «Ждать озвучку CatQuest/Wayfarer» the chat went on the moment the voice-over fell silent, and CatQuest pauses for a moment between the quests it reads one after another: the chat line began again, said a few letters or a word, and was cut by the next quest. Now the chat waits two seconds of silence after a quest or a story first (`QUIET_AFTER`); a quest that starts meanwhile keeps it waiting. An NPC's line has no such tail. A chain of quests is one pause now, so the addon says «pause» again every 30 s while it lasts, and the program counts its own 90 s limit from the last one: a chain longer than that no longer lets the cut line play over the third quest.

- A rollback says the voice-over of the new version did not start, with the versions as the window shows them

  After two failed starts the tray said «Новая версия лаунчера не запустилась, вернулся на 0.6.0b2», and the log «версия 0.6.0b3 не запускается»: the launcher had started, the voice-over had not, and every other line says «0.6.0 beta 2». Now «Озвучка новой версии не запустилась, вернулся на 0.6.0 beta 2» and «версия 0.6.0 beta 3 не запускается — вернулся на 0.6.0 beta 2».

- A name with an apostrophe gets one stress

  RUAccent stressed each part of «Мок'раша», «Вол'джин», «Ан'Кираж» («М+ок'р+аша»): now only its last mark stays - Warcraft's names mostly stress the part after the apostrophe (Zul'FARrak, Un'GOro, Vol'JIN). A single mark stays where it is, in the first part too («Др+ек'Тар»); a stress from the dictionary stays as it is. A part RUAccent wrote with «ё» («т+ёр'тал+ас» for «Тер'Талас») no longer costs the name its marks: words are matched with «ё» as «е».

- An apostrophe typed as «’» or «`» is the same sign as «'»

  RUAccent stressed no part of «Мок`раша» or «Мок’раша», and a dictionary key did not take «Лок`тар»: inside a word each such sign is «'» now, before the dictionary.

- A number glued to a Russian word is read as a word of its own

  «Чары300» was «Чарытрёхсотое», «Инч300» «Инчтриста»: now «Чары триста», a cardinal on its own («Чары300 оружие» is not «трёхсотое оружие»). After a preposition typed in small letters («до60», «от60») the number agrees as if typed apart («до шестидесяти»). A word that starts with a number («2х2», «5т1») stays as typed.

- Words joined by «/», «|» or «\» are read as two, with a pause

  «Оргри/Подгород», «наручи/чары», «Откровение||огненное оружие» (an enchanter's list in trade) were one word to RUAccent, and neither was stressed. With a letter on at least one side («3дд/1хил» too) such a sign is a comma now; between numbers («2/3») it stays, and a slash with a space before it only («пиши /w Вася», a slash command) too. «т/к», «б/у», «ч/з», «к/д» are dictionary entries: «так как», «бэ-+у», «через», «кулд+аун».

- A Latin name gets as much time as a Cyrillic one

  A race voice's line is given F5 at a length counted from its text's UTF-8 bytes: a Latin letter is one byte, a Cyrillic one two, and F5 says either as long. A line with a Latin name («Dolan Stormfist пишет: …») ran to the very end of its take in 47 takes of 72 in the lab, a Cyrillic one in 28, and was made again. A Latin letter now counts as two (`f5engine.text_size`), in the length and in where a long line is cut.

- A race voice's long line is made in pieces of up to 15 seconds

  F5 made a line's every part in one go, its reference voice included, and it was taught on clips of up to 30 seconds (upstream cuts at 22 with the reference): a long trade offer came out blurred at its end, at 6 and at 8 steps. A part longer than `f5_part_seconds` (config.json, 15 seconds, at least 5) is now cut where a speaker pauses - at sentence ends, else at commas and dashes, between words into runs of about equal length only for a clause still too long, not after «и», «не», «в» -, each piece made on its own with a short pause between; a short sentence before a long one goes with its head; a dash ending a piece is read as a comma; the next piece is made while one plays. By ear (beta 4, 8 and 6 steps) long lines now end whole.

- A word in capitals that a dictionary stem takes has its ending in lower case too

  «ХУЕВО» was «хуёвО», «БУРГЕРЫ» «б+ургерЫ» - a capital inside a word: the stem's replacement is lower case, the ending was kept as typed.

- The sound that does not play is said in Russian

  With every playback device in Windows off the launcher's yellow line said PortAudio's «звук не играет: Error querying device -1». Now «нет звукового устройства (все выходы Windows отключены?)»; a device not found or busy has its own words, another error «звуковое устройство не открылось». PortAudio's text is a detail under it, in the log and the «Журнал» window.

- The installer says why a step failed in the player's words, and the program's lines without their time

  Without the network the installer's window said «Не получилось: RuntimeError: uv sync завершился с кодом 2», or on a first install, while uv itself fetched Python, uv's last line («cause: …»). Now a sentence alone: «Python и библиотеки не скачались — проверь интернет.» when uv's output says the network failed, «…не поставились: на диске не хватило места.» for a full disk, «…не поставились.» else; the same for the models («Модели голосов не скачались — проверь интернет.», the network known by the error's kind too). The technical reason stays in Setup's log. Above the progress bar the models step's lines no longer show the log's time and level («12:00:01 INFO  модели: …»), and a failed step's traceback no longer replaces the last line there.

## [0.5.0] - 2026-11-23

### Added

- Smileys as words

  «и смайлики» under «Озвучивать имена» (on by default): a line of nothing but smileys is read as an emote — «)))», «:D», «xD» «Громмаш смеётся»; «)», «))», «:)», «8)», «:3», «^_^» «улыбается»; «(((», «:(» «грустит»; «T_T» «плачет»; «O_o» «удивляется»; «-_-» «хмурится»; «>_<» «морщится»; «<3» «показывает сердечко»; «=\», «:/» «в недоумении».

  At the end of a line the same feeling follows it, the smileys themselves not read out («<3» at the end is no longer «три»): two brackets for a smile or sadness, three for a laugh («И улыбается.», «И смеётся.»). One bracket or «:)» after a phrase stays the pause it was; a smile someone took the trouble to type («^_^», «:3», «8-)», not a quick «^^») is said («И улыбается.»).

  Not smileys: «8)» after a word is left as typed (it may be «в 8»), spaced brackets that pair up («( это шутка )») stay parentheses, faces mid-line («^_^», «T_T», «O_o», «-_-», «>_<») are a pause and count as whole words only («leo_orc», «10_000» stay), and a line of smileys names no place. Chosen from the chat's own logs: brackets and letters, no picture emoji.

- The volume by the mouse wheel over the minimap button

  A notch is 5 %, as the game's own volume sliders, within the slider's 0–200 %; the button's tooltip shows the volume, and the slider on «Общее» follows. The line already playing follows at once, louder and quieter: the launcher now plays a line as a stream (`sounddevice`, PortAudio) and applies the volume to every block of it, instead of a file through `winsound` at a volume fixed when it was made. The stream goes through Windows' sound mapper, as `winsound` did, so it follows the default output: headphones plugged in or out, a stream that fails or stalls is opened again on the list of devices read afresh and goes on from where it stopped. With no device at all the launcher's window says «звук не играет…» in yellow, and the next line tries again.

- The race voices' clips chosen by ear: a voice lab and `voice_picks.yaml`

  `python -m bv --voicelab <folder>` puts every line of every race voice from the client into its folder (`all/`), the lines its reference clip is made of (`used/`), the clip and a test line F5 speaks with it, and `voices.yaml` listing them all, the used ones uncommented: edit it and run again to hear the result. Carried to `companion/bv/voice_picks.yaml` (`-- --pick`: only the voices chosen otherwise than automatically, or with a text corrected), a voice listed there takes exactly those lines (an empty list drops the voice), each with its text from the file - the same on every machine, correctable by hand, no Whisper for it; the others are chosen as before. The picks of the game's own voices are part of the bank's stamp: once there are any, the race voices are collected again once, after the update that brings them; an empty file changes nothing.

- The CurseForge and Wago apps recognise the addon the launcher installed

  The addon's TOC names its projects (`X-Curse-Project-ID`, `X-Wago-ID`); the release workflow checks they are the repository's variables. A test build's addon goes without them: the sites have releases only.

### Changed

- Parentheses are read with a short pause either side

  «танк (опытный) нужен» is said «танк, опытный, нужен»; a line in parentheses has no pause at its ends. A lone bracket is still a smiley's pause, brackets inside a word («бл(и)н») go and the word is read, and a quest's number in its link («(3513)]») is still dropped.

- The addon's description in the game's addon list says what it does and that it needs Barrens Voice Launcher for Windows

  «Озвучка чата: у каждого игрока свой голос — голоса рас или голоса Windows. Нужна программа Barrens Voice Launcher для Windows.» Not «приложение-компаньон», without «F5-TTS» and without the strip, which the README and the welcome explain.

- «РЛ» and «БР» are read letter by letter

  «РЛ» is «эр-эл» wherever it stands, its ending as typed («РЛу» «эр-элу»), in agreement with a number («2 РЛ» «два эр-эла»), not declined after a preposition («к РЛ» «к эр-эл»): it was the Ruins of Lordaeron or the raid leader by the words around it, and often the wrong one («у РЛ спроси», «РЛ кинул инвайт»). «БР» is «бэ-эр» («есть 2 бр» «два бэ-эра»), not «боевое воскрешение» («бр, холодно»). A player's own edits of the plain, the endings' and the number's «РЛ» rules and of the word «бр» keep working; the two rules that read «РЛ» by the words around it are gone.

- Dictionary

  «форевер» (WoW Forever) as «фор+евер», «Гномреган» as «гномрег+ан», «бургер» as «б+ургер» in every form, «суманем» (summon) as «суман+ём», «стакается» (stacks) as «ст+акается», «качается» (levels up) as «кач+ается», «глобал» (the global channel) as «гл+обал», «димоны» as «д+имоны» (the plural only: «Димон» is a name), «новичек» as «новичёк», «Ониксия» as «он+иксия» in every form, «оня», «онька» as «Он+иксия» instead of «Логово Ониксии», «оню», «оньку» as «Он+иксию», «оне» («на оне») as «Он+иксии», «Ростов-на-Дону» as «Ростов-на-Дон+у».

  The greetings «дарова», «здарова», «даров», «дарово», «здаров», «здарово», «дароу», «здароу» with the stress on the «о» after «р» («дар+ова», «здар+ово»), not declined after «о,».

  The addon and its sites typed in Latin: «barrens voice», «curse forge», «wago» as «Б+эрренс В+ойс», «К+ёрс Ф+ордж», «В+аго», not declined.

  «баф» («бафает», «бафнул», «бафы», «дебаф», «ребаф», «ребафни») with the stress on «а» («Бафомет» on «е»).

### Fixed

- A whisper, guild or group line held while CatQuest or Wayfarer speaks shows its chat window again when it is read

  With «Показывать при шёпоте / строке гильдии / группы» on, the window showed as the line came and faded 10 s later, while the line waited for the quest voice-over (up to 40 s; longer, it is dropped) and was read with no window in sight. The addon holds such lines itself, so it knows when one goes to be read: the window that showed it shows again then. A line the program was already reading when the quest voice-over cut it in is read again after it without a second window.

- «Озвучить» in the dictionary window reads with the player's own name and voice

  It sent the character's name alone (on Forever without the surname «и фамилии» adds), so the line got another voice than the player's own chat lines. It now goes as the sender the chat gives the player's own lines, the name alone until the character has written one.

- A tester moving from the test builds to the release sees the release's «Что нового» once

  Every test build showed the release's entry and marked it seen, so the release, whose entry is rewritten for it, showed nothing. The first login on a release after its test builds shows its entry again, as the window for a big one; players from an earlier release and newcomers are unaffected.

## [0.4.0] - 2026-11-21

The first public release, and the first on GitHub: an installer, updates by themselves and a launcher window instead of a console, under a new name.

### Added

- Installer

  `BarrensVoice-Setup.exe` installs for the current Windows user without administrator rights (by default into `%LOCALAPPDATA%\BarrensVoice`): the program, Python and its libraries through uv (the CUDA build with an NVIDIA card, DirectML otherwise) and the models — about 6 GB with NVIDIA, 4 GB otherwise. Uninstalling asks whether to delete the settings, the voice bank and the models too.

- Automatic updates

  The launcher checks GitHub Releases at start and hourly, trusts a release only with its signed manifest (ed25519), prepares the new version beside the current one and switches when the game and the voice-over are not running, or at once on «Установить сейчас». A version that fails to start is rolled back and not taken again by itself. «Получать тестовые версии» takes the test builds (tag `v0.4.0-beta.5` is version `0.4.0b5`). The addon follows: an older one is replaced in each game that is not running, a newer one (from CurseForge, say) stays.

- Barrens Voice Launcher window instead of the companion's console

  The state of the voice-over, the game, the race voices and the link with the addon; the log, and «Журнал» with levels, search and «Копировать для отчёта»; the installed games with «установить аддон» / «обновить аддон»; «Играть»; settings with a folder per game (`game_dirs`); the start with Windows and waiting in the tray; «Помощь».

- The dictionary online

  CI publishes the default dictionary, signed, after the tests pass on master (branch `dictionary`); the launcher fetches it at start and hourly and uses it while it is newer than the addon's own, so words reach players without an addon update. `dictionary_online` in config.json turns it off.

- «Что нового»

  After an update, a few seconds after login and never in combat, a window with every release's entry in the players' words (or just a chat line for a release of fixes); `/bv news` and a button on «Помощь» open it any time, and «Окно «Что нового» после обновлений» leaves only the line. The entries live in `news.toml`, and the GitHub release's description is the same entry.

- «Помощь» in the addon's settings and the launcher

  Barrens Voice's community in Battle.net (opened in the game itself), Discord, Telegram and GitHub issues, each to copy or open.

- Where a line was said

  «Громмаш пишет в гильдии: …», «пишет в торговлю», «объявляет рейду»; said only when the place changes or after 30 s of quiet (on by default, under the names).

- «Что читать»

  Every channel on (also those no chat window shows), what the chat windows show (as before, the default), or only the selected chat tab, whisper tabs included.

- Battle.net whispers are read

  A friend in WoW by their character's name and race voice, otherwise by the BattleTag without its digits. The account's real name is never said or logged.

- One's own whispers are read with «Свои сообщения», in one's own voice, without the name of the one whispered to
- The hidden chat shows on group lines («при строке группы/рейда», on by default)

  «при шёпоте» and «при строке гильдии» are on by default now too: such lines are easy to miss by ear.

- A dictionary replacement can stay as written

  One starting with «!» is not declined after a preposition («скачки=!ск+ачки»).

- «Отладка» under «Дополнительно» in the addon's settings, as `/bv debug`
- A strip of another protocol is told apart from a covered one, with which side to update

  Lines skipped under a strip another addon partly covers are told in the log, with where to move ours.

- The hidden chat's `/reload`

  A launcher started after login says the hidden chat needs one, in the log and as a tray notice.

- Whisper can judge a line's ending

  Before a line is made again for its cut ending, Whisper listens whether the last word is heard (`f5_end_check: "whisper"`, about 1.5 GB of video memory; `"silence"` by default).

### Changed

- BREAKING: the mod is called Barrens Voice

  The addon's folder is `BarrensVoice`, its command `/bv`, its saved settings `BarrensVoiceDB`; the companion's package is `bv`. Nothing carries over from WoW Chat Voice by itself.

- BREAKING: the race voices run on ONNX Runtime instead of torch

  F5 and Whisper in ONNX: CUDA on NVIDIA, DirectML on any other DirectX 12 card (the game may stutter there while a line is made); a session put on the processor is refused and the chat is read with Windows voices. The Python environment is 2.8 GB with CUDA or 0.6 GB with DirectML instead of 6.4 GB. `requirements-f5.txt` and `nfe_step` are gone.

- BREAKING: the voice-over always ends with the game

  It frees the video memory; `exit_with_wow` («Закрываться вместе с игрой») now says whether the launcher closes too or waits for the next game.

- The program is called Barrens Voice Launcher («лаунчер»), what reads aloud in it «озвучка»

  The mod speaks to the player with «ты».

- The chat waits for NPC lines CatQuest and Wayfarer voice (a herald, a mob in a fight), as for quests

  The setting is «Ждать озвучку CatQuest/Wayfarer».

- The addon's word at login (whether the voice-over works) and the first run's welcome come 5 s after login, below other addons' lines

  Every addon line starts with its icon; long tooltips are in paragraphs.

- The strip is at the bottom edge by default
- The transparent chat fades only when the launcher ran at login or the last `/reload`

  Lines nobody reads would be lost.

- «Перераздать голоса» is `/bv reset-voices`
- A raid warning is «объявляет»

- The dictionary window keeps a line where it was typed

  It is sorted when the window shows again.

- On retail the «Каналы и чтение» tab says that dungeons, raids, boss fights, Mythic+ and PvP close the chat to addons

  CatQuest and Wayfarer (Forever's addons) are left out.

- Dictionary

  «95%», «кача», «рога», «рмт», «ЛИ», «пздц», «импрувед», «лк», «бк», «дс» (Discord), «спек», «<3» at a line's end (a smiley), «бтв», «скрафтить», «вендор», «нп», «скачки», «ниче», «темп», «лвл» in every case, «х2», «х3», «+-», «2х2», «2г50с», «см» after a number, years with «г».

### Removed

- BREAKING: `WowChatVoice-Retail.cmd`

  The game is chosen in the launcher's window, or with `--retail`.

### Fixed

- Numbers are read as meant

  Counts after prepositions of the genitive («у пяти игроков», «до пяти утра»), ordinals where they belong («с первого по пятый уровень», «на 4м этаже» — «на четвёртом»), ranges and dates («до двух-трёх человек», «до пятого мая»), years («в 2026 году»), times («20:00», «20-00»), «+» after a number («18+» — «восемнадцать плюс»), and thousands, gold and seconds after a number («10к хп» — «десять тысяч здоровья», «+5 к силе», «100г», «2 кк», «кд 30 с»).

- Units after a number are not taken for a preposition («5с кд», «10к хп»), and slang the declension knew only as a place name is not declined («для кача»)
- Spelt abbreviations keep their stress on a vowel («эм-вэ-д+э»)

  Windows voices read the «+» aloud.

- Discord's emoji codes, «*да*» and «@Вася» are not read out or unmasked into swear words, and «Лок'тар огар!» is not a dictionary entry
- A space between the speaker's name and the line («Вася пишет: привет», not «пишет:привет»)

- A character from another realm is named without the realm, and keeps their voice
- «спрашивает» for questions with «р», «Ц», «—» or «№»

- Lines another addon's chat filter hides are not read on Forever
- The hidden chat goes by the line each window shows, gives the edit box back its own alpha, and leaves retail's frames with a secret name alone

- Nothing stale after `/bv on`

  No old test lines or links, and lines held for a quest voice-over are dropped at `/bv off`.

- The dictionary window

  «Озвучить» right after an edit uses it, a typed «|» stays one «|», a line over 480 bytes is said, not sent cut.

- The strip

  A frame drawn from one edge while it moves, found at once after a restart mid-game, «полоска видна, но не читается» cleared when it reads again.

- Lines under another addon's strip (wow-ai) are no longer lost without a word
- The race voices

  An empty voice bank is an error, not silence; a failed load is not retried on every line; a damaged bank is made again; a Windows voice sample no longer unloads them; a very short question is read; a RUAccent download cut short is fetched again.

- The companion

  A line that fails to play no longer silences it, lines play again after the temporary folder is cleaned, a locked `VoiceList.lua` or a failing screen grab no longer stops it, and once it has stopped the addon no longer says at login that the voice-over works.

- config.json

  A file that does not parse is said in words and never written over, impossible values are replaced with a warning, a file with a BOM is read, `_help` is this version's.

- The game

  Only `Wow.exe` in a game's folder is the game (not WowUp), no second game is started, and the launch command is sent again when Battle.net was not running.

## [0.3.0] - 2026-11-15

### Added

- Retail WoW

  `WowChatVoice-Retail.cmd` (or `"game": "retail"`) for retail's folder, with a voice bank of its own; files retail has not downloaded yet are taken from an installed Forever.

- Retail's races speak with their own voices from the game's voice-over

  A race the client lacks speaks as its kin.

- Retail's closed chat (dungeons, raids, boss fights, Mythic+, PvP) is left alone without errors, and the addon says so once
- Skyborne speak with their own voices

- The chat waits for Wayfarer as for CatQuest
- The chat windows can stay out of sight while the mouse is not over them («Прятать окно чата»)

  A line not read aloud shows its window for 10 seconds.

- A box for each numbered channel

  General without Trade, say.

- Where to get more Windows voices

  RHVoice and Silero, opened in the browser.

- The chat says at login whether the reading works
- A welcome on the first run

- Other addons' messages are not read (Questie, DBM, BigWigs, Details!)
- «спрашивает» for a line of questions

- «ё» restored where only «ё» can be meant («ждём», «ещё»), `restore_yo` turns it off
- Library warnings in the companion's log, marked `[stderr]`

### Changed

- The settings window is in the game's own tabs

  «Общее», «Каналы и чтение», «Голоса», «Словарь».

- Everything on «Каналы и чтение» is on by default
- The speed and volume sliders' 100 % is the default sound

  Saved settings are converted once.

- The program learns where the strip is from the addon, and finds it anywhere in the window failing that
- One model cache (`hf_home`) for every model

- Dictionary

  «тг», «ага», «чиловая», «тикет», «хелло», «менеджмент», «др», «чето», «берёт», «ружьё», «РЛ» (Ruins of Lordaeron, or the raid leader where the words around say so), hyphenated words declined as one.

- «1 место» is a count («одно место»)

  «15 место» stays an ordinal.

### Removed

- BREAKING: `/wcv reset`

  The «Перераздать голоса» button does it.

- BREAKING: «Склонять замены после предлогов» and «Только то, что видно в окнах чата» are no longer settings

  Both are always on.

### Fixed

- `/wcv last` no longer loses lines, and remembers the last 50 over `/reload` and a restart

- The companion stops when the addon is not installed, saying where it looked
- The race voices option no longer says they come from CatQuest

## [0.2.1] - 2026-11-12

### Added

- One speech per character

  Several lines in a row from one character are read with the name only before the first.

- Where the strip is can be set

  The top edge, the bottom edge or a place of one's own, so another addon (wow-ai) does not cover it.

- `/wcv debug`

  Why a chat line is not read, in the program's log.

- Dropped lines are noted in the program's log
- Ordinals where only an ordinal fits

  «с 15 уровня» — «с пятнадцатого уровня», «на 2 этаже» — «на втором этаже».

### Changed

- The dictionary is applied by the program, which picks up a change without `/reload`

  A character's name is no longer run through it.

- CatQuest cuts in

  The chat stops at once and reads the cut line again from its start.

- Dictionary

  «че», «серега», «пикабу», «PvE», «аук», «Огненная пропасть», «танчить», «МСК», «кв», «шт».

### Fixed

- The chat no longer waits for a stuck CatQuest

- Item links and a colon before a Russian letter no longer garble the speech
- The strip is drawn above the rest of the interface

- The strip is as thick as the longest line needs
- A quest's number after its name is not read out

## [0.2.0] - 2026-11-11

### Added

- BREAKING: race voices come from the game client itself

  The Russian voice-over of the playable races, the character's voice and NPC voices, each also lower and higher; CatQuest is no longer needed. Voice names in `players` changed.

- The chat waits for CatQuest while it reads a quest
- Hidden swear words are read as the words they are

### Changed

- Slow voices speak faster, and each character at a tempo of their own

- The race voices load while the game starts
- Quest and item links read as their names

- Words in capitals are read as words

  Unknown abbreviations letter by letter.

- `assignments.json` forgets characters not heard for 60 days
- Dictionary

  Discord, «перекрёсток», «поножи», «ПС».

### Fixed

- Endings no longer get cut off

- Very high and very low voices no longer rasp in questions
- Numbers get their stress like other words

- A word the stress model splits keeps the line's other stresses
- A dictionary stem keeps the case typed in chat

## [0.1.0] - 2026-11-11

### Added

- The first release

  The addon sends the chat to a companion program on Windows, which reads it aloud with a voice of its own for every player — race voices (F5-TTS) or Windows voices — and a slang dictionary («WTS» — «продам», «дд» — «дамагер»).

[0.7.0]: https://github.com/rgeraskin/barrens-voice/compare/v0.6.0...HEAD
[0.6.0]: https://github.com/rgeraskin/barrens-voice/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/rgeraskin/barrens-voice/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/rgeraskin/barrens-voice/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/rgeraskin/barrens-voice/compare/v0.2.1...v0.3.0
[0.2.1]: https://github.com/rgeraskin/barrens-voice/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/rgeraskin/barrens-voice/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/rgeraskin/barrens-voice/releases/tag/v0.1.0
