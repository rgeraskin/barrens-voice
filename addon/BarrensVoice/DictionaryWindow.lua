-- The slang dictionary (the "Словарь" tab of the settings window, Options.lua): the text in a framed
-- box with padding, a search over it, the "?" help, back to the default and a line to try.
local _, ns = ...
local UI = ns.UI

local W = {}
ns.DictionaryWindow = W

-- The help ("?"): every kind of entry and a short regular expression cheat sheet.
local HELP = {
    "|cffffd100Простые записи|r",
    "|cffffd100WTS=продам|r — слово. Регистр и ё/е не важны",
    "|cffffd100мертвые копи=мёртвые к+опи|r — фраза из нескольких слов",
    "|cffffd100дамагер*=дам+агер*|r — основа со звёздочкой:",
    "     «дамагера» прочитается как «дам+агера»",
    "|cffffd100+|r перед гласной — ударение",
    "|cffffd100!|r в начале замены — не склонять её после предлога:",
    "     |cffffd100скачки=!ск+ачки|r: «после скачки» не станет «после скачек»",
    "Пустая замена удаляет слово, |cffffd100#|r в начале строки — комментарий.",
    "При следующем открытии записи сами выстроятся по алфавиту:",
    "     сначала русские, потом латиница и цифры, регулярки — в конце.",
    "",
    "|cffffd100Регулярные выражения|r",
    "Строка |cffffd100~регулярка=замена|r. Это Python, без учёта регистра.",
    "Шаблон от замены отделяет последний «=».",
    "Применяет их лаунчер: аддон передаёт их ему сразу после правки.",
    "",
    "|cffffd100Знаки в регулярках|r",
    "|cffffd100\\d|r цифра,   |cffffd100\\w|r буква или цифра,   |cffffd100\\s|r пробел,   |cffffd100.|r любой символ",
    "|cffffd100+|r один или больше,   |cffffd100*|r ноль или больше,   |cffffd100?|r необязательно",
    "|cffffd100{2,3}|r от 2 до 3 раз,   |cffffd100\\b|r граница слова,   |cffffd100^ $|r начало и конец строки",
    "|cffffd100а||б|r или,   |cffffd100[абв]|r один из,   |cffffd100[^0-9]|r любой, кроме цифр",
    "|cffffd100( )|r группа, в замене |cffffd100\\1|r или |cffffd100\\g<1>|r — её текст",
    "",
    "|cffffd100Примеры|r",
    "|cffffd100~(\\d+)\\s*к\\b=\\g<1>000|r",
    "     «5к» прочитается как «5000» — «пять тысяч»",
    "|cffffd100~\\bго+\\b=го|r",
    "     «гоооо» прочитается как «го»",
    "|cffffd100~(ха){3,}=смеётся|r",
    "     «хахахаха» прочитается как «смеётся»",
    "|cffffd100~\\b(\\d+)\\s*дд\\b=\\1 [дамагер||дамагера||дамагеров]|r",
    "     «2дд» прочитается как «2 дамагера». В [ ] три формы слова:",
    "     после 1, после 2-4 и после 5 и больше. Нужная выберется по числу.",
    "|cffffd100~\\b(\\d+)\\s*лвл\\b=<\\1> уровень|r",
    "     «60 лвл» прочитается как «шестидесятый уровень»: <\\1> — число словом, порядковое.",
    "     После предлога склоняется: «до 60 лвл» — «до шестидесятого уровня».",
}

function W.HelpTooltip(widget)
    widget:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        GameTooltip:AddLine("Словарь сленга", 1, 1, 1)
        GameTooltip:AddLine(" ")
        for _, line in ipairs(HELP) do
            if line == "" then GameTooltip:AddLine(" ") else GameTooltip:AddLine(line, 0.9, 0.9, 0.9) end
        end
        GameTooltip:Show()
    end)
    widget:SetScript("OnLeave", GameTooltip_Hide)
end

local window, edit

--- Every place of `query` in `text` (the box's text), the case, ё/е and the stress marks not counted («копи» finds
--- «к+опи»): a list of {start, stop}, bytes from 1 in `text`. D.Norm keeps byte lengths; the marks are taken out of
--- both, and a place in the text without them is moved on by the marks before it. Spaces round the query do not
--- count; an empty one has no places. The normalised text is kept while the box's text stays the same: a search
--- runs at every key typed into the field, the dictionary is ~65 KB.
local lastText, lastHay, lastMarks
function W.Matches(text, query)
    local norm = ns.Dictionary.Norm
    local q = norm((query or ""):gsub("%+", ""):gsub("^%s+", ""):gsub("%s+$", ""))
    local out = {}
    if q == "" then return out end
    text = text or ""
    if text ~= lastText then
        local full = norm(text)
        local marks, k = {}, 0                       -- marks[k]: the bytes of the text without marks before the k-th
        for pos in full:gmatch("()%+") do k = k + 1; marks[k] = pos - k end
        lastText, lastHay, lastMarks = text, (full:gsub("%+", "")), marks
    end
    local hay, marks, m = lastHay, lastMarks, 0
    local function place(h)                          -- byte h of the text without marks, in the text; h only grows
        while m < #marks and marks[m + 1] < h do m = m + 1 end
        return h + m
    end
    local at = 1
    while true do
        local s, e = hay:find(q, at, true)
        if not s then break end
        out[#out + 1] = { place(s), place(e) }
        at = e + 1
    end
    return out
end

local function Save(text)
    ns.Dictionary.SetText(text)          -- kept as edits of the default (Dictionary.lua, layers)
end

--- Build the dictionary into `pane` (a frame the size of the tab).
function W.Create(pane)
    window = pane

    -- The short rules as a list; the rest is behind "?".
    local RULES = {
        "Одна строка — одна запись: |cffffd100ключ=как читать|r (WTS=продам)",
        "Регистр и ё/е не важны",
        "При следующем открытии записи выстроятся по алфавиту, регулярки — в конце",
        "Ударение — |cffffd100+|r перед гласной: дам+агер",
        "Строки с |cffffd100~|r — регулярные выражения, их применяет лаунчер",
        "Подробности и примеры — кнопка |cffffd100?|r справа",
    }
    local y = -6
    for _, rule in ipairs(RULES) do
        local line = window:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
        line:SetPoint("TOPLEFT", 20, y)
        line:SetPoint("RIGHT", -52, 0)
        line:SetJustifyH("LEFT")
        line:SetText("|cffffd100-|r  " .. rule)
        y = y - 18
    end
    local help = UI.Button(window, "?", 26, nil)
    help:SetPoint("TOPRIGHT", -18, -4)
    W.HelpTooltip(help)

    -- The search: «Найти» [query] «Далее» and where it is («3 из 12», «не найдено»), over the box
    local label = window:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    label:SetPoint("TOPLEFT", 20, y - 9)
    label:SetText("Найти:")
    local find = CreateFrame("EditBox", nil, window, "InputBoxTemplate")
    find:SetSize(200, 20)
    find:SetPoint("TOPLEFT", 78, y - 4)
    find:SetAutoFocus(false)
    UI.Tooltip(find, "Слово или часть записи — окно прокрутится к ней и выделит её. Регистр и ё/е не важны.\n\n"
        .. "Enter или «Далее» — следующее совпадение, после последнего — снова первое.")
    local onward = UI.Button(window, "Далее", 80, nil)
    onward:SetPoint("LEFT", find, "RIGHT", 8, 0)
    local where = window:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
    where:SetPoint("LEFT", onward, "RIGHT", 10, 0)

    -- The text in a framed box, with padding inside.
    local box = UI.Box(window)
    box:SetPoint("TOPLEFT", 14, y - 34)
    box:SetPoint("BOTTOMRIGHT", -14, 54)
    local scroll = CreateFrame("ScrollFrame", "BarrensVoiceDictionaryScroll", box, "UIPanelScrollFrameTemplate")
    scroll:SetPoint("TOPLEFT", 10, -10)
    scroll:SetPoint("BOTTOMRIGHT", -30, 10)
    edit = CreateFrame("EditBox", nil, scroll)
    edit:SetMultiLine(true)
    edit:SetAutoFocus(false)
    edit:SetMaxLetters(0)
    edit:SetFontObject(ChatFontNormal)
    edit:SetTextInsets(4, 4, 2, 2)
    edit:SetWidth(480)
    edit:SetScript("OnEscapePressed", edit.ClearFocus)
    -- the box holds every "|" as "||" (Dictionary.lua D.Escaped): out of it unescaped, into it escaped
    edit:SetScript("OnTextChanged", function(self, userInput)
        if not userInput then return end
        ns.Dictionary.SetText(ns.Dictionary.Unescaped(self:GetText()))
    end)
    -- Saved when editing is done; sorted only at the next showing (OnShow): a line just typed stays where it was
    -- typed while the window is open, instead of jumping to its place in the alphabet
    edit:SetScript("OnEditFocusLost", function(self)
        Save(ns.Dictionary.Unescaped(self:GetText()))
    end)
    scroll:SetScrollChild(edit)
    scroll:SetScript("OnSizeChanged", function(_, w) edit:SetWidth(w) end)

    -- a found place shown: the cursor put after it and the place highlighted; the box scrolls when the game says where
    -- the cursor went (OnCursorChanged, as Blizzard's ScrollingEdit does), the place in the middle of the view. The
    -- focus stays in the search field: a key typed with the place highlighted in the dictionary would replace it
    local seeking, at = false, 0
    edit:SetScript("OnCursorChanged", function(_, _, cursorY, _, height)
        if not seeking then return end
        seeking = false
        local view, range = scroll:GetHeight(), scroll:GetVerticalScrollRange()
        scroll:SetVerticalScroll(math.max(0, math.min(range, -cursorY - (view - height) / 2)))
    end)
    --- The place after byte `from` (the first one if none), or none: «n из N» or «не найдено».
    local function Seek(from)
        local places = W.Matches(edit:GetText(), find:GetText())
        if #places == 0 then
            at = 0
            edit:HighlightText(0, 0)
            -- «не найдено» for a query with something to find (not spaces or stress marks only)
            where:SetText(find:GetText():find("[^%s%+]") and "|cffff5555не найдено|r" or "")
            return
        end
        local n = 1
        for i, place in ipairs(places) do
            if place[1] > from then n = i; break end
        end
        local place = places[n]
        at = place[1]
        if edit:GetCursorPosition() ~= place[2] then seeking = true end   -- moved: OnCursorChanged scrolls to it
        edit:SetCursorPosition(place[2])
        edit:HighlightText(place[1] - 1, place[2])
        where:SetText(n .. " из " .. #places)
    end
    find:SetScript("OnTextChanged", function(_, userInput) if userInput then Seek(0) end end)
    find:SetScript("OnEnterPressed", function() Seek(at) end)
    find:SetScript("OnEscapePressed", find.ClearFocus)
    onward:SetScript("OnClick", function() Seek(at) end)
    box:EnableMouse(true)
    box:SetScript("OnMouseDown", function() edit:SetFocus() end)

    local reset = UI.Button(window, "Сбросить словарь", 170, function()
        ns.Dictionary.Reset()
        edit:SetText(ns.Dictionary.Escaped(ns.Dictionary.Text()))
    end)
    reset:SetPoint("BOTTOMRIGHT", -16, 20)
    UI.Tooltip(reset, "Вернуть стандартный словарь аддона.\n\nТвои записи и правки пропадут.")
    local try = CreateFrame("EditBox", nil, window, "InputBoxTemplate")
    try:SetHeight(20)
    try:SetPoint("BOTTOMLEFT", 24, 22)
    try:SetPoint("BOTTOMRIGHT", -296, 22)
    try:SetAutoFocus(false)
    try:SetText("WTS сумки, нужен дд в ОП")
    local function Say()
        if ns.Off() then return end
        local _, class = UnitClass("player")
        local _, race = UnitRace("player")
        -- an edit of the last 2 s is still waiting to be sent (Core.lua ns.DictionaryChanged): it goes
        -- first, so the line is read with the dictionary as it is now
        ns.SendDictionary(false)
        -- the sender the chat gives the player's own lines (Forever: with the surname «и фамилии» says): their name
        -- and voice; the name alone until the character has written a line the addon heard
        ns.Send("test", ns.PlayerSender() or UnitName("player"), race, UnitSex("player"), class, "", try:GetText())
        try:ClearFocus()
    end
    try:SetScript("OnEnterPressed", Say)
    local say = UI.Button(window, "Озвучить", 96, Say)
    say:SetPoint("LEFT", try, "RIGHT", 8, 0)
    UI.Tooltip(say, "Прочитать строку слева твоим голосом — со словарём и регулярками.")

    window:SetScript("OnShow", function()                  -- in order: the dictionary as saved, sorted
        edit:SetText(ns.Dictionary.Escaped(ns.Dictionary.Text()))
        find:SetText("")                                    -- a new text: the old places are gone
        where:SetText("")
        at = 0
    end)
    -- focus off when the window goes: every keystroke saved the text already (OnTextChanged). No second save here:
    -- were the box not filled (OnShow failed), it would save an empty text and drop every entry
    window:SetScript("OnHide", function()
        if edit:HasFocus() then edit:ClearFocus() end
    end)
end


