"""Exercise highlight slot pagination with a Lua 5.1 API stub."""
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


class AuraHighlightPaginationTest(unittest.TestCase):
    def test_pages_and_empty_results(self):
        lua = shutil.which("lua5.1")
        if not lua:
            self.skipTest("Lua 5.1 is required")
        harness = r'''
local module = {}
PitBull4 = {L = {}, new = function() return {} end, del = function() end}
function PitBull4:GetModule() return module end
table.wipe = function() end
local calls, seen = {}, {}
C_UnitAuras = {}
function C_UnitAuras.GetAuraSlots(unit, filter, maxSlots, token)
    assert(unit == "target" and maxSlots == nil)
    calls[#calls + 1] = {filter, token}
    if filter == "HELPFUL" then
        if token == nil then return 42, 1, 2 end
        assert(token == 42)
        return nil, 3
    end
    assert(filter == "HARMFUL" and token == nil)
    return nil
end
function C_UnitAuras.GetAuraDataBySlot(unit, slot, ...)
    assert(select("#", ...) == 0)
    if slot == 2 then return nil end
    return {auraInstanceID = slot}
end
function C_UnitAuras.IsAuraFilteredOutByInstanceID(unit, id, filter)
    assert(filter == "HELPFUL|PLAYER")
    return id == 3
end
function C_UnitAuras.GetAuraDispelTypeColor() end
'''
        checks = r'''
function module:HighlightFilter(db, entry, frame)
    seen[#seen + 1] = entry
end
module:HighlightFilterIterator({unit = "target"}, {}, true)
assert(#calls == 2 and calls[2][2] == 42)
assert(#seen == 2 and seen[1].id == 1 and seen[2].id == 3)
assert(seen[1].isPlayerAura and not seen[2].isPlayerAura)
assert(seen[1].isHelpfulAura and not seen[1].isHarmfulAura)
module:HighlightFilterIterator({unit = "target"}, {}, false)
assert(#calls == 3 and #seen == 2)
module:HighlightFilterIterator({}, {}, true)
assert(#calls == 3)
'''
        source = (ROOT / "Modules/Aura/Highlight.lua").read_text()
        subprocess.run([lua, "-"], input=harness + source + checks,
                       text=True, check=True, cwd=ROOT)


if __name__ == "__main__":
    unittest.main()
