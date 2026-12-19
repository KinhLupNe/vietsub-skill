# vietsub-skill

**A Claude Code skill that takes a game from its original language to a finished, installable Vietnamese translation.**

Translating the text is the easy part of localizing a game. The hard part is everything around it: finding every string, getting past encryption, getting translated text to actually render in-game, fitting it into the UI, and shipping it so it can be installed and removed cleanly. This skill packs that whole workflow, along with lessons learned the hard way on real projects, into instructions Claude Code follows from first inspection to final installer.

- **Source languages:** Japanese, Spanish, English (extensible via `ngon_ngu/`)
- **Engines:** Unity, Mono and IL2CPP (verified on real projects); Unreal Engine 4/5 (general guidance, not yet verified)
- **Scope:** includes adult (18+) Japanese titles, adult characters only
- **Language of the skill files:** Vietnamese

## What it does

- **Surveys the game** and extracts every source-language string into Excel, including strings hardcoded in scripts, scenes and prefabs.
- **Handles encrypted data** by finding the keys, typically by hooking the game while it decrypts its own assets.
- **Builds the injection pipeline**: mod loader, translation plugins and a Vietnamese font.
- **Translates in character**: builds a personality profile and a pronoun/address table for each character before translating any dialogue.
- **Covers the rest of the game**: redraws text baked into images and buttons, fixes text overflow, adds subtitles for unsubtitled voice lines, and adds a credits screen.
- **Tests in-game, then ships**: an `.exe` installer (Inno Setup) and a matching uninstaller.

The whole project runs as a 15-phase plan with a report at the end of each phase. It is built to need as little input from you as possible: one upfront questionnaire with suggested answers, and after that Claude plans, runs and checks its own work.

## Hard problems it solves

| Problem | How the skill handles it |
|---|---|
| Text scattered everywhere: data files, scenes, code, runtime-assembled strings, images | A checklist of every place text can live, plus a runtime plugin that catches anything static extraction missed |
| Encrypted assets and DLC | Key discovery by hooking the game's own decrypt calls |
| Translations that never appear on screen | A mandatory 10-line end-to-end test before bulk translation (learned after 51,257 translated lines never rendered) |
| Fonts with no Vietnamese diacritics | Glyphs injected into the original font atlas, so outlines and materials stay intact |
| Vietnamese runs much longer than Japanese | An overflow plugin that shrinks text down to a set minimum and widens boxes per element. Lines are never cut. |
| Inconsistent pronouns across parallel translation agents | Shared character profiles, plus scripts that count pronouns and flag deviations |
| Mods that leave the game in a mess | An installer built in phase 1; nothing touches the game folder except through it, so uninstalling leaves the game clean |

[18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md) lists 46 real mistakes, each as mistake → consequence → rule.

## Installation

**Windows (PowerShell)**
```powershell
git clone https://github.com/KinhLupNe/vietsub-skill.git "$env:USERPROFILE\.claude\skills\vietsub"
```

**macOS / Linux**
```bash
git clone https://github.com/KinhLupNe/vietsub-skill.git ~/.claude/skills/vietsub
```

Then restart Claude Code.

## Usage

1. Create a project folder **outside** the game directory and open Claude Code there.
2. Paste the starter prompt from [00_PROMPT_KHOI_DONG.md](00_PROMPT_KHOI_DONG.md), with paths adjusted to your machine.
3. Answer the one-time questionnaire. Every question comes with a suggested answer, so you can accept all or change a few. Claude then writes the plan and works through it, stopping only where your approval is required.

> Some paths in the skill, such as `D:\Viethoa\CongCu\` for the shared tools folder, are on the author's machine. Change them to match yours.

---

Made by **Kính Lúp**, [Facebook](https://web.facebook.com/KinhLupNe)
