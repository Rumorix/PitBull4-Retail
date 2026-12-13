# PitBull4 Retail — Community Mod

Community-maintained development fork of **PitBull Unit Frames 4.0** for *World of Warcraft Retail*. The main TOC identifies this working candidate as `Midnight-12.1.7-Lorenzo-P011-experimental`. The build marker matches the main TOC. P011 has been published as a regular release and tested by the maintainer in raids. Full client validation remains outstanding, including DogTag and dependency loading.

## Download

### Current version — WoW Retail 12.1.7

Download the latest ready-to-install version of PitBull4-Retail.

[![Download Latest Version](https://img.shields.io/badge/Download-Latest%20Version-brightgreen?style=for-the-badge)](https://github.com/Rumorix/PitBull4-Retail/releases/latest/download/PitBull4-Retail.zip)

### Previous version — WoW Retail 12.1 / 12.1.5

Download the previous regular release (P010) for the older WoW patch. **Legacy version — not the latest release and not recommended for WoW 12.1.7 or newer.**

[![Download Legacy P010](https://img.shields.io/badge/Download-Legacy%20P010-lightgrey?style=for-the-badge)](https://github.com/Rumorix/PitBull4-Retail/releases/download/P010/PitBull4-Retail.zip)

[View release notes and previous versions](https://github.com/Rumorix/PitBull4-Retail/releases)

Use the release ZIP rather than the GitHub-generated source archive. See the release notes for dependency requirements and known limitations.

## Areas of development

- Retail/Midnight WoW API compatibility, including combat-protected frames and secret values.
- Edit Mode integration, frame positioning and backup/restore support.
- Unit-frame customization, aura displays, Major Cooldown Auras and debuff visualization.
- Profile maintenance, localization and performance/regression fixes.

## Reporting bugs

Open [a bug report](../../issues/new/choose). Include your exact addon and WoW build, reproduction steps, expected versus actual behavior, and relevant error logs or screenshots. Please remove account or personal data from logs.

## Source tree and dependencies

This is a source overlay for local testing, not a self-contained package. `libs.xml` loads the included LibStub, CallbackHandler-1.0, LibDataBroker-1.1, LibUnitEvent-1.0 and SimpleSticky. Install compatible standalone **Ace3** (AceAddon, AceConfig, AceDB, AceDBOptions, AceEvent, AceGUI, AceHook, AceLocale and AceTimer) before testing. LibDBIcon-1.0 is needed for minimap controls; LibSharedMedia-3.0 and AceGUI-3.0-SharedMediaWidgets provide shared media and its configuration widgets. LibDualSpec-1.0 enables dual-spec profile support; LibSerialize and LibDeflate enable profile sharing. These feature dependencies and their own dependencies must be installed as compatible standalone addons. Optional integrations include LibBossIDs-1.0, LibPlayerSpells-1.0, Clique and Masque. Exact working versions and load behavior have not been verified on the target client.

DogTag is a separate load-on-demand addon: `.pkgmeta` moves `Modules/DogTagTexts` to `PitBull4_DogTagTexts` and its `load.xml` requires `Libs/LibDogTag-3.0/lib.xml` and `Libs/LibDogTag-Unit-3.0/lib.xml`. Those libraries are absent here; standalone DogTag libraries alone do not satisfy those explicit file includes. Leave DogTag disabled unless a separately assembled, compatible DogTag addon with both paths is available and tested. No package or DogTag library revision has been validated.

For a local overlay, exit WoW, back up the entire existing `Interface/AddOns/PitBull4` folder and the account's `WTF/Account/<account>/SavedVariables/PitBull4.lua` and `PitBull4.lua.bak` if present. Copy this candidate tree over a **copy** of the existing PitBull4 addon folder, preserving the folder name and any separately installed dependencies; do not overwrite the backup. Ensure the standalone addons above are installed and enabled. Start the 12.1.7.71319 client, enable out-of-date addons if needed, and test on a copied profile. The overlay may retain files from the prior install and is not a clean package test. Record errors, taint and dependency versions.

To roll back, exit WoW, replace the entire test `PitBull4` folder with its backup, and restore the backed-up SavedVariables files if profile changes should also be reverted. Restore any separately changed DogTag folder or dependencies from their own backups. Restoring SavedVariables discards changes made since the backup. Clean standalone startup, a built package, upgrades and rollback remain unverified in game.

## Release version history

The GitHub `P009` release/tag points to the previous P008-labeled source commit (`a4aad488a7c4`); the archived P009 ZIP's internal file contents and individual user installations have not been independently verified by this source audit. P010 establishes an explicit new version for the CombatText fix. Install the complete official GitHub Release ZIP, not GitHub-generated source archives.

## Development and releases

- Submit changes through a separate branch and pull request; do not push unreviewed fixes straight to `main`.
- WoW in-combat behavior, secret values, aura events and protected frame actions require actual in-game testing; static Lua checks cannot guarantee compatibility.
- Update release metadata (including `.toc` version fields), write English release notes, check dependencies, and obtain maintainer approval before publishing.
- Automated packaging/publishing workflows inherited from the upstream archive were deliberately removed from this initial import.
- Upstream publishing identifiers in `.toc`/`.pkgmeta` are **not** authorization to publish to the original project's CurseForge, Wago or WoWInterface listings.

## Upstream and attribution

This fork derives from the original **PitBull Unit Frames 4.0** project by its respective contributors, including the names preserved in the source metadata (`ckknight`, `Shekfi`, `Nebula`). All existing attributions are retained. **No new license is granted by this README.** Check applicable upstream rights and permissions before making this repository public or redistributing a package.
