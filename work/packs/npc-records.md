title: NPC records: what can change in play
section: engine
branches: [prod, beta]
verified: 2026-11-12
evidence:
- "Controlled spike: 29 runs with techniques present in no prompt, 0 leaks, Sep 2026"
- "properName test: 3 of 3 live runs with no duplicate NPC, Nov 2026"
- "NPC-update output schema read from game logs, Sep 2026"
FACTS:
- An NPC's authored text is fixed in play: no trigger effect or script changes basicInfo, hiddenInfo, personality or abilities. The engine's NPC-update pass may only report death, relationship changes, renames, damage, healing and party joins/leaves; custom instructions cannot make it write text.
- What can change: relationship, health, party membership, portrait and placement. NPC tier, level and max HP are fixed; only party NPCs level with the party. To show growth, author separate stage records and swap them with triggers, with a story note at the swap so the change is shown once (it then carries forward).
- Fixed record text beats a contradicting per-turn note.
- Gating by absence works: a fact or technique that appears in no prompt was never used (0 leaks in 29 runs).
- Private chat with an NPC reads the record INCLUDING hiddenInfo plus some recent story, but not storage or trigger story notes, and it tends to hint at hiddenInfo secrets. Keep true secrets in narrator-only trigger notes instead.
- `properName` is the NPC's true name behind a public name (title or alias). Setting it stops the engine from creating a duplicate NPC when the story uses the real name (3 of 3 runs). Side effect: once the story says the real name, the displayed name and speaker label become the properName.
- Describing an NPC's looks in a story note ("a huge grinning man") makes the narrator describe them unnamed, and Voyage creates a stand-in NPC card. Give names only.
