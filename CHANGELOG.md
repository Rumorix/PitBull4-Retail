# Experimental P011 — unreleased

- Defer changed singleton unit attributes during combat and apply the current profile after combat; in-game validation is needed.
- Target Retail 12.1.7 interface 120107 for experimental testing, based on the maintainer’s build 71319 client report. This is not a compatibility sign-off.

- Fix aura highlighting to process all available aura-slot pages and ignore slots that disappear during an update.
- Avoid using restricted unit-comparison results in target highlights and borders, cast latency, pet experience, LuaTexts vehicle names, and aura helpers. Affected optional displays or actions may be suppressed while comparisons are restricted.
- Avoid comparing restricted maximum mana while updating the alternate mana bar.
- Allow startup without the optional LibDualSpec library; specialization-based profile switching still requires that library.
- Document the incomplete Retail 12.1.7 audit and missing packaging dependencies. Target-client compatibility, including DogTag, remains unverified.
