"""Exercise alternate mana visibility with public and restricted maximum power."""
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


class AltManaRestrictedTest(unittest.TestCase):
    def test_maximum_power(self):
        lua = shutil.which("lua5.1")
        if not lua:
            self.skipTest("Lua 5.1 is required")
        source = (ROOT / "Modules/AltManaBar/AltManaBar.lua").read_text()
        function = source.split('function PitBull4_AltManaBar:GetValue(frame)', 1)[1].split('\nfunction PitBull4_AltManaBar:GetColor', 1)[0]
        harness = r'''
local secret = setmetatable({}, {__eq = function() error("secret comparison") end})
local maximum, checked_secret = 0, false
local PitBull4 = {Utils = {IsSecretValue = function(value)
    if rawequal(value, secret) then checked_secret = true; return true end
    return false
end}}
local PitBull4_AltManaBar = {}
local SPELL_POWER_MANA, player_class, DISPLAY_INFO = 0, "DRUID", {[1] = true}
function UnitPowerType() return 1 end
function UnitHasVehiclePlayerFrameUI() return false end
function UnitPowerMax() return maximum end
function UnitPowerPercent() return 0.75 end
'''
        checks = r'''
assert(PitBull4_AltManaBar:GetValue({unit = "player"}) == nil)
maximum = 100
assert(PitBull4_AltManaBar:GetValue({unit = "player"}) == 0.75)
maximum = secret
assert(PitBull4_AltManaBar:GetValue({unit = "player"}) == 0.75)
assert(checked_secret)
'''
        subprocess.run([lua, "-"], input=harness + '\nfunction PitBull4_AltManaBar:GetValue(frame)' + function + checks,
                       text=True, check=True, cwd=ROOT)


if __name__ == "__main__":
    unittest.main()
