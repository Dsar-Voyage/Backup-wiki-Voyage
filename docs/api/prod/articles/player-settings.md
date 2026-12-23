---
title: "What players control"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "Voyage progress updates on Discord, copied on this wiki's changelog page: Beta is retiring on December 28 (December 21, 2026) and Updated Voyage Assistant, beta (December 23, 2026); neither change tested by us"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 15, Aug 25, Sep 3, Sep 28, Oct 12, Oct 26, Oct 27, Nov 9, Dec 2 and Dec 5, 2026), Beta (May 21 and Jun 29, 2026)"
  - "Blank-world snapshot for each branch: otherSettings.visualNovelModeByDefault, 2026-12-08"
  - "Tester runs on default display settings, Nov 2026 (area art), described in Region maps"
  - "World Voice notes in Voices and voice tags"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 10, 2026), Imagination Cloud suggestions"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), narration button, Use any AI provider and image models, gameplay safety rating and blocked-response messages; Beta (Dec 9 and Dec 14, 2026) for the narration button and image models"
summary: "Display, audio, model and safety settings that players choose for themselves, and what they change about how your world looks and sounds."
---
Players choose a lot about how your world looks and sounds. Two players in the same world can see different pictures, hear different voices or none, and play on a different AI model than the one you tested with. None of these settings are in your world file, so you can't turn them on for a player.

This page lists the player settings that change how your world comes across, with their defaults where the patch notes give one. Each one links to the release post. Use the list in two ways: test your world with the defaults, and ask a player about their settings before you change your world over a report. Game modes, difficulty, solo or multiplayer, and Creative mode are covered in [Game modes and difficulty](game-modes.md#what-players-and-hosts-choose).

## Display

**Visual Novel Mode.** The game shows characters as cut-outs over full-screen location art. [Since September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870), new worlds open in this mode by default. You can turn the default off for your world in the world editor under Other Settings, and players can switch it in the game menu. In the world file this is `otherSettings.visualNovelModeByDefault` ([otherSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/otherSettings.html)), which is `true` in a blank world on all three branches. [Since December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037), a player's own choice carries over to every game they start. Your world's default only applies until they make one.

**Location images.** [Since June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971), location image pop-ups are off by default. Players can open a location's image by hand or turn automatic pop-ups back on in Display settings. Display settings also have a Location Image Embed option ([May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221)). The notes only name it. In our tester runs on default settings, players saw the location's image and not the area's own art. Area art appeared only after a display option was turned on. See [Region maps](region-maps.md).

**Next Step bar.** The current quest objective shows above the action box as "Next Step". Players can hide it in Display settings ([June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971)).

**Action ideas.** The Imagination Cloud turns a tapped idea into a full action ([October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). [Since December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037), the action goes into the action box for the player to edit instead of being sent. Players can turn one-tap sending back on. On alpha, General and Travel suggestions offer concrete next steps toward the active quest objective, and the Cloud keeps complete suggestions while it retries missing or cut-off ones ([Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897)).

**Background depth effect.** The play screen's background moves slightly. Players can turn it off in Settings ([August 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1538399754801905674)).

## Audio

**Voices.** [Since December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964), new players start with narration voices off. They can turn them on in Audio settings; the separate narration button in the dialogue box was removed, and the main audio button shows when sound is muted (on production, a speaker with an X) ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Muting narration from the game screen stops it fully ([October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)), and turning voices off simply mutes narration ([December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). Many players will never hear your World Voices, so put anything that matters in the text.

**Audio engine.** Audio settings let a player pick the text-to-speech engine ([August 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1538399754801905674)). Your World Voice tuning does not apply when a player uses Gemini voices. See [Voices and voice tags](voices.md).

**Narration speed.** Players set narration speed on a slider from 0.5× to 2.0× when they start a game ([September 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1545151882748760137)).

## AI models and images

**Story and character models.** Players can choose which AI models write the story and play the NPCs. Your instructions run on whichever model a player picks, so test the moments that matter on more than one model. [On December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037), Voyage marked the State Engine choice as deprecated and reset anyone who had picked one to the default.

**Memory Depth.** The beta notes of [May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221) added a Memory Depth control to Usage settings. Standard is the usual cost, and Enhanced and Deep remember more context for more Usage per turn. A player on Standard may lose track of details sooner than you did in testing.

**Image model.** Image generation in play uses the image model in the player's settings. The default became GPT Image 2 Low [on August 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1538399754801905674). [On October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067), GPT Image 2 was retired: players and worlds that used it now get GPT Image 2.5 Flare Low images. [On November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084), the retired GPT Image 2 Low and Medium options were removed from the picker. Players can pick other models, so generated pictures can look different from the ones you saw while testing. With the "Use any AI provider" privacy setting off, the image model list offers only models that don't keep the player's data, and images set to use another model are drawn by a different one ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).

**In-game assistant model.** On beta, the updated assistant lets a player choose its model in every mode (ask, assistant or studio), keeps much more context as an assistant, and has an unlimited studio model option in the game only ([announcement, December 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/changelog.html#a-assistant-beta-2026-12-23)). It has not been announced for production yet, and we have not tested it.

## Safety and branch

**AI safe mode.** Accounts without a saved setting default to Safe ([August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). A world written for mature play will read differently under Safe. Since December 2026, mild swearing and nonsexual undressing no longer raise a gameplay safety rating on their own, and checks on sexual content involving minors are stricter; when a response is blocked whatever the safety settings, the message names the guideline it broke ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).

**Release channel.** Players choose Production or Beta in their settings, and a beta player gets beta features first. That ends when beta closes on December 28, 2026 at 00:00 UTC: beta players move to alpha with their account, adventures and saves unchanged, and alpha releases go straight to production, more often ([announcement](https://dsar-voyage.github.io/Backup-wiki-Voyage/changelog.html#a-beta-retiring-2026-12-28)). If a report doesn't match what you see, ask which branch they play on. See [Branch comparison](https://dsar-voyage.github.io/Backup-wiki-Voyage/changes.html).

## What this means for your world

- Put everything a player must know in the story text. Don't rely on voices, area art or a pop-up.
- Test once with the defaults a new player gets: voices off, pop-ups off, and Visual Novel Mode as your world sets it.
- Test key scenes on more than one story model.
- Before you change your world over a player report, ask about their display settings, voices, model and branch. See [Troubleshooting](troubleshooting.md#players-reports).

## Summary

- Players control display, audio, model, image and safety settings that your world file can't set.
- New players start with voices off. Location pop-ups are off by default, and area art needs a display option.
- Visual Novel Mode follows your world's default only until a player makes their own choice.
- Players choose the AI models. Gemini voices ignore World Voice tuning.
- Put what matters in the text, test with the defaults, and ask about settings before you act on a report.

**Read more:** [Game modes and difficulty](game-modes.md), [Region maps](region-maps.md), [Voices and voice tags](voices.md), [Troubleshooting](troubleshooting.md), [Changelog](https://dsar-voyage.github.io/Backup-wiki-Voyage/changelog.html).
