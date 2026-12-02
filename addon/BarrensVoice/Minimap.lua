-- The minimap button (on the minimap ring - on the edge of a square minimap - dragged around it) and the entry in the
-- client's addon compartment. Left click: the settings window; right click: reading on/off; the mouse wheel over
-- the button: the volume, as the slider on «Общее»; a settings frame takes it to the launcher, so the line playing
-- follows at once.
--
-- The button's frame and textures, its drag round the ring and the square minimap's placement (the table of shapes by
-- quarters and the ray to the rectangle's edge, ns.MiniOffset there) follow CatQuest's minimap button (CatQuest,
-- Hub.lua; MIT, its text in THIRD_PARTY_NOTICES.txt); the table of shapes is the common one (LibDBIcon-1.0's
-- minimapShapes too). The wheel, the tooltip and the addon compartment's entry are Barrens Voice's own.
local _, ns = ...

local M = {}
ns.Minimap = M

local ICON = "Interface\\AddOns\\BarrensVoice\\Icon"
local button, icon

M.VOLUME_STEP = 5           -- percent a notch of the wheel, as the game's own volume sliders; the slider's range 0..200
M.VOLUME_MAX = 200

--- One notch of the wheel (+1 up: louder, -1 down: quieter): the volume setting moved within its range, and the
--- slider in the settings follows. The new volume.
function M.Wheel(delta)
    local now = tonumber(ns.db.volume) or 100
    local value = math.max(0, math.min(M.VOLUME_MAX, now + (delta > 0 and 1 or -1) * M.VOLUME_STEP))
    ns.db.volume = value
    if ns.Options.Refresh then ns.Options.Refresh() end
    M.SendSoon()
    return value
end

local pending
--- The settings to the launcher a moment after the wheel stops (one frame for a quick turn of several notches): the
--- line already playing gets the new volume at once, not only the next one.
function M.SendSoon()
    if pending then return end
    pending = true
    local function send() pending = false; ns.SendControl() end
    if C_Timer then C_Timer.After(0.15, send) else send() end
end

-- The minimap's shape by quarters, as the minimap addons tell it: GetMinimapShape(), the common agreement (no such
-- function: round). OneForAll's square minimap says "SQUARE", and the button went round it as if it were round (the
-- player, 01.12.2026); CatQuest's button follows the edge so, and this follows it (see the top). Quarters: 1 bottom right, 2 bottom left, 3 top right,
-- 4 top left; true - that quarter is round.
local SHAPES = {
    ROUND = { true, true, true, true },
    SQUARE = { false, false, false, false },
    ["CORNER-TOPLEFT"] = { false, false, false, true },
    ["CORNER-TOPRIGHT"] = { false, false, true, false },
    ["CORNER-BOTTOMLEFT"] = { false, true, false, false },
    ["CORNER-BOTTOMRIGHT"] = { true, false, false, false },
    ["SIDE-LEFT"] = { false, true, false, true },
    ["SIDE-RIGHT"] = { true, false, true, false },
    ["SIDE-TOP"] = { false, false, true, true },
    ["SIDE-BOTTOM"] = { true, true, false, false },
    ["TRICORNER-TOPLEFT"] = { false, true, true, true },
    ["TRICORNER-TOPRIGHT"] = { true, false, true, true },
    ["TRICORNER-BOTTOMLEFT"] = { true, true, false, true },
    ["TRICORNER-BOTTOMRIGHT"] = { true, true, true, false },
}

--- The button's offset from the minimap's centre at `angle` (degrees), `w` and `h` half its width and height (and the
--- gap): on the circle in a round quarter, on the rectangle's edge in a square one. An unknown shape is round.
function M.Offset(angle, w, h, shape)
    local x, y = math.cos(math.rad(angle)), math.sin(math.rad(angle))
    local quarters = SHAPES[shape or "ROUND"] or SHAPES.ROUND
    if quarters[(x < 0 and 2 or 1) + (y > 0 and 2 or 0)] then return x * w, y * h end
    local k = 1 / math.max(math.abs(x), math.abs(y))     -- the ray to the square's edge: the larger projection is 1
    return x * k * w, y * k * h
end

--- The button where its angle puts it, by the minimap's shape now (a minimap made square during the game: at the next
--- drag or /reload).
function M.Position()
    if not button then return end
    local ok, shape = pcall(function() return GetMinimapShape and GetMinimapShape() end)
    local x, y = M.Offset(ns.db.minimapAngle or 160, Minimap:GetWidth() / 2 + 5, Minimap:GetHeight() / 2 + 5,
        ok and type(shape) == "string" and shape or nil)
    button:ClearAllPoints()
    button:SetPoint("CENTER", Minimap, "CENTER", x, y)
end

local function ShowTooltip(self)
    GameTooltip:SetOwner(self, "ANCHOR_LEFT")
    GameTooltip:AddLine("Barrens Voice")
    GameTooltip:AddLine(ns.db.enabled and "|cff40ff40Озвучка чата включена|r" or "|cffff4040Озвучка чата выключена|r")
    GameTooltip:AddLine(("Громкость: |cffffd100%d%%|r"):format(tonumber(ns.db.volume) or 100))
    GameTooltip:AddLine("ЛКМ — настройки", 1, 1, 1)
    GameTooltip:AddLine("ПКМ — включить или выключить (выключение сразу обрывает фразу)", 1, 1, 1)
    GameTooltip:AddLine("Колёсико — тише или громче", 1, 1, 1)
    GameTooltip:AddLine("Перетащи, чтобы передвинуть", 0.6, 0.6, 0.6)
    GameTooltip:Show()
end

function M.Refresh()
    if icon then icon:SetDesaturated(not ns.db.enabled) end
end

function M.ToggleEnabled()
    ns.SetEnabled(not ns.db.enabled)
end

local function Create()
    button = CreateFrame("Button", "BarrensVoiceMinimapButton", Minimap)
    button:SetSize(31, 31)
    button:SetFrameStrata("MEDIUM")
    button:SetFrameLevel(8)
    button:RegisterForClicks("LeftButtonUp", "RightButtonUp")
    button:RegisterForDrag("LeftButton")
    button:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
    local border = button:CreateTexture(nil, "OVERLAY")
    border:SetSize(50, 50)
    border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
    border:SetPoint("TOPLEFT")
    local bg = button:CreateTexture(nil, "BACKGROUND")
    bg:SetSize(24, 24)
    bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
    bg:SetPoint("CENTER", 0, 1)
    icon = button:CreateTexture(nil, "ARTWORK")
    icon:SetSize(18, 18)
    icon:SetTexture(ICON)
    icon:SetTexCoord(0.07, 0.93, 0.07, 0.93)
    icon:SetPoint("CENTER", 0, 1)

    button:SetScript("OnClick", function(self, which)
        if which == "RightButton" then
            M.ToggleEnabled()
        else
            ns.Options.Toggle()
        end
        if self:IsMouseOver() then ShowTooltip(self) end
    end)
    button:EnableMouseWheel(true)
    button:SetScript("OnMouseWheel", function(self, delta)
        M.Wheel(delta)
        if self:IsMouseOver() then ShowTooltip(self) end    -- the new volume in the tooltip at once
    end)
    button:SetScript("OnEnter", ShowTooltip)
    button:SetScript("OnLeave", GameTooltip_Hide)
    button:SetScript("OnDragStart", function(self)
        GameTooltip_Hide()
        self:SetScript("OnUpdate", function()
            local mx, my = Minimap:GetCenter()
            local cx, cy = GetCursorPosition()
            local scale = Minimap:GetEffectiveScale()
            ns.db.minimapAngle = math.deg(math.atan2(cy / scale - my, cx / scale - mx))
            M.Position()
        end)
    end)
    button:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
    M.Position()
    M.Refresh()
end

function M.Update()
    if ns.db.minimapIcon and not button then Create() end
    if button then button:SetShown(ns.db.minimapIcon and true or false) end
end

-- The client's addon compartment (the button by the minimap that lists addons); named in the .toc.
function BarrensVoice_OnCompartmentClick(_, which)
    if which == "RightButton" then M.ToggleEnabled() else ns.Options.Toggle() end
end
