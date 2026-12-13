"""Exercise singleton unit attribute deferral without suppressing frame updates."""
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


class UnitFrameCombatAttributeTest(unittest.TestCase):
    def test_deferred_unit_uses_current_profile(self):
        lua = shutil.which('lua5.1')
        if not lua:
            self.skipTest('Lua 5.1 is required')
        source = (ROOT / 'UnitFrame.lua').read_text()
        helper = source.split('local function update_singleton_unit_after_combat', 1)[1].split('--- Update all details', 1)[0]
        update = source.split('function UnitFrame:Update(same_guid, update_layout)', 1)[1].split('--- Check the guid', 1)[0]
        harness = r'''
local UnitFrame = {}
local combat, queued, calls = false, {}, 0
local PitBull4 = {}
function InCombatLockdown() return combat end
function PitBull4:RunOnLeaveCombat(f, frame) table.insert(queued, function() f(frame) end) end
function PitBull4:IterateEnabledModules() return function() end end
local frame = setmetatable({is_singleton=true, classification_db={unit="target"}, layout_db={}, attribute="player"}, {__index=UnitFrame})
function UnitFrame:GetAttribute() return self.attribute end
function UnitFrame:CanChangeAttribute() return not combat end
function UnitFrame:ProxySetAttribute(_, value) assert(not combat); self.attribute=value; calls=calls+1 end
'''
        checks = r'''
frame:Update(); assert(frame.attribute == "target" and calls == 1)
combat = true
frame.classification_db.unit = "focus"
frame:Update(); frame:Update()
assert(frame.attribute == "target" and #queued == 1)
frame.classification_db = {unit="pet"}
combat = false; queued[1]()
assert(frame.attribute == "pet" and calls == 2 and not frame.pending_unit_attribute)
combat = true; frame.classification_db.unit = "focus"; frame:Update()
frame.classification_db = nil
combat = false; queued[2]()
assert(frame.attribute == "pet" and not frame.pending_unit_attribute)
'''
        subprocess.run([lua, '-'], input=harness + '\nlocal function update_singleton_unit_after_combat' + helper + '\nfunction UnitFrame:Update(same_guid, update_layout)' + update + checks, text=True, check=True, cwd=ROOT)


if __name__ == '__main__':
    unittest.main()
