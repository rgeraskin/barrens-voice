-- The blacklist (the «Чёрный список…» button on «Каналы и чтение», Options.lua): words and phrases, one a line;
-- a line of a numbered channel or a yell that holds one is not read (Core.lua ns.Blocked). A window of its own
-- with the text in a framed box, as the dictionary's (DictionaryWindow.lua).
local _, ns = ...
local UI = ns.UI

local W = {}
ns.BlacklistWindow = W

local window, edit

local function Create()
    window = UI.Window("BarrensVoiceBlacklistWindow", "Чёрный список", 460, 380)
    local _, height = UI.Text(window, "GameFontHighlight", 18, -32, 424, "Строки общих каналов и криков с этими "
        .. "словами не читаются — например, реклама порталов и чар. Слово или фраза — часть строки, большие и маленькие "
        .. "буквы и ё/е не важны. Шёпот, гильдия, группа и твои строки читаются всегда.\n\nПо слову или фразе на "
        .. "строку, «#» в начале — комментарий.")
    local box = UI.Box(window)
    box:SetPoint("TOPLEFT", 14, -32 - height - 10)
    box:SetPoint("BOTTOMRIGHT", -14, 16)
    local scroll = CreateFrame("ScrollFrame", "BarrensVoiceBlacklistScroll", box, "UIPanelScrollFrameTemplate")
    scroll:SetPoint("TOPLEFT", 10, -10)
    scroll:SetPoint("BOTTOMRIGHT", -30, 10)
    edit = CreateFrame("EditBox", nil, scroll)
    edit:SetMultiLine(true)
    edit:SetAutoFocus(false)
    edit:SetMaxLetters(0)
    edit:SetFontObject(ChatFontNormal)
    edit:SetTextInsets(4, 4, 2, 2)
    edit:SetWidth(380)
    edit:SetScript("OnEscapePressed", edit.ClearFocus)
    -- the box holds every "|" as "||", as the dictionary's (Dictionary.lua D.Escaped): out of it unescaped
    edit:SetScript("OnTextChanged", function(self, userInput)
        if userInput then ns.db.blacklist = (self:GetText():gsub("||", "|")) end
    end)
    scroll:SetScrollChild(edit)
    scroll:SetScript("OnSizeChanged", function(_, w) edit:SetWidth(w) end)
    box:EnableMouse(true)
    box:SetScript("OnMouseDown", function() edit:SetFocus() end)
    window:SetScript("OnShow", function() edit:SetText(((ns.db.blacklist or ""):gsub("|", "||"))) end)
    window:SetScript("OnHide", function() if edit:HasFocus() then edit:ClearFocus() end end)
end

--- Show the window, or hide it when it is shown.
function W.Toggle()
    if not window then Create() end
    if window:IsShown() then window:Hide() else window:Show() end
end
