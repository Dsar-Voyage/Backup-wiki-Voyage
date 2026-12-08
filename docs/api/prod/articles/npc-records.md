---
title: "NPC records: what can change in play"
section: engine
branches: [prod, beta]
verified: 2026-11-12
evidence:
  - "Controlled spike: 29 runs with techniques present in no prompt, 0 leaks, Sep 2026"
  - "properName test: 3 of 3 live runs with no duplicate NPC, Nov 2026"
  - "NPC-update output schema read from game logs, Sep 2026"
summary: "In Voyage, an NPC's authored text stays fixed during play."
---
In Voyage, an NPC's authored text stays fixed during play. Knowing what can change and what stays locked helps you plan character growth, secrets, and naming without working against the engine.

## What stays fixed and what can change

No trigger effect or script changes `basicInfo`, `hiddenInfo`, `personality`, or `abilities`. Custom instructions cannot make the engine's NPC-update pass write text either. That pass may only report death, relationship changes, renames, damage, healing, and party joins/leaves.

An NPC's tier, level, and max HP are also fixed. Only party NPCs level with the party.

| Category | What it covers |
| --- | --- |
| Fixed authored text | `basicInfo`, `hiddenInfo`, `personality`, `abilities` |
| Fixed values | Tier, level (only party NPCs level with the party), max HP |
| Can change in play | Relationship, health, party membership, portrait, placement |
| NPC-update pass may report | Death, relationship changes, renames, damage, healing, party joins/leaves |

Fixed record text beats a contradicting per-turn note.

## Showing growth and gating facts

Since you cannot rewrite an NPC's authored text in play, show growth by authoring separate stage records and swapping them with triggers. Include a story note at the swap so the change is shown once. After that, the change carries forward.

If you want to keep a fact or technique out of play, leave it out of every prompt. Gating by absence works: a fact or technique that appears in no prompt was never used (0 leaks in 29 runs).

## Secrets and private chat

Private chat with an NPC reads the record, including `hiddenInfo`, plus some recent story. It does not read storage or trigger story notes.

> **Warning**: Private chat tends to hint at `hiddenInfo` secrets. Keep true secrets in narrator-only trigger notes instead.

## Names, aliases, and story notes

How you handle names in records and story notes helps prevent duplicate NPCs and stand-in NPC cards:

- **Set `properName` for an NPC's true name.** `properName` is the NPC's true name behind a public name (title or alias). Setting it stops the engine from creating a duplicate NPC when the story uses the real name (3 of 3 runs). Side effect: once the story says the real name, the displayed name and speaker label become the `properName`.
- **Give names only in story notes.** Describing an NPC's looks in a story note ("a huge grinning man") makes the narrator describe them unnamed, and Voyage creates a stand-in NPC card. Give names only.

## Summary

- Authored text (`basicInfo`, `hiddenInfo`, `personality`, and `abilities`) is fixed in play, and fixed record text beats a contradicting per-turn note.
- Tier, level, and max HP are fixed (only party NPCs level with the party). Relationship, health, party membership, portrait, and placement can change.
- To show growth, author separate stage records and swap them with triggers, adding a story note at the swap so the change is shown once and carries forward.
- Gating by absence works (0 leaks in 29 runs). Keep true secrets in narrator-only trigger notes, because private chat reads `hiddenInfo` plus some recent story and tends to hint at those secrets.
- Set `properName` for a true name behind a title or alias to avoid duplicate NPCs (3 of 3 runs), and give names only in story notes so Voyage does not create stand-in NPC cards.
