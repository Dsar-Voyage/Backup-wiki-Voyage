---
id: setting/death
kind: setting
title: "death"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# death

## What it is

The `death` setting controls what happens when the party reaches 0 health. `permadeath` chooses between a knock-out that the party recovers from and a real, final death. `instructions` is the text the narrator follows for the recovery scene (or, in a permadeath game, for the ending). Studio labels this field "Resurrection instructions".

## Where it lives

`initialGameState.death`, a top-level world setting (not inside `entities`). Related places:

- The health `Resource` (`isHealth: true`) carries its own death rules in `usageInstructions`.
- The ending text for a permadeath game is shared with the `endGame.lose` instructions (see Play).
- Music cues `near-death`, `dying`, `dead` and `recovery` follow the 0-health flow (see [gameplayMusicSettings](gameplay-music-settings.md)).

## Shape

| Field | Type | Required | Default (blank world, all branches) |
| --- | --- | --- | --- |
| `permadeath` | boolean | yes | `false` |
| `instructions` | string | yes | A knock-out text: the character is knocked out instead of dying, wakes the next day healed in a nearby city with the party, memories and items intact, then the adventure continues from the city. |

- Leaving out `instructions` fails with `Expecting string at 0.death.instructions`. Leaving out the whole setting fails too.
- An extra field (the wiki tried `resurrectionInstructions`) only draws the warning `game-state.schema.unknown-field` ("may have no effect").
- No length limit for `instructions` appears in any source.
- Survey of 2 real worlds per branch: both carry both fields.

```json
"death": {
  "permadeath": false,
  "instructions": "Narrate the character getting knocked out rather than dying. The next day, they wake healed in a nearby city with their party, memories intact and every item still in their possession."
}
```

This is the blank-world value with the text shortened. Not validated as written (shortened text); the full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Tested on a private production test world, engine v38, 2026-12-08 and 2026-12-09.

**`permadeath: false`.** A trigger set the player's health to 0. The game did not end.
1. A card "You Are Near Death" with a Continue button; the action box was disabled.
2. Continue led to "You Are Dying" with a Recover button; health still 0, box still disabled.
3. Recover played a knock-out scene. The story jumped to the next morning at the inn, the day counter went from 1 to 2, health came back to 28 of 80 (56 after the narration's own healing), and the closing line that the `death` instructions asked for appeared in that scene.
4. The player could type again.

**`permadeath: true`** (second game, same world).
1. "You Are Near Death" with Continue.
2. "You Are Dying" with Continue again; no Recover button.
3. The character was marked Dead. The narration described the death and then a past-tense epilogue. Its last line was the closing sentence from the `endGame.lose` instructions.
4. A "You Lost" banner with Play Again appeared; the text box was disabled and read-only.

Other live facts:
- Health stayed at 0 through the whole flow.
- The game setup offered no permadeath choice in either game (Customize Settings had only Difficulty, Narration and Narration Speed). The world setting alone decides.
- A `player-resource` condition on `health` with `lessThanOrEqual 0` matched on the turn health reached 0.
- Field notes (v37, 2026-10) saw the same three steps in an earlier world: "unable to act" with Continue, "You Are Dying ... Select Recover", then Recover wakes the character at about 35% health.

- Tested (v38, prod, round 6, Dec 9, 2026): a companion set to 0 with no revive trigger: strip badge "Near Death", then "Dying" next turn; she kept talking and stayed behind when the party moved on (party panel not readable). An off-scene NPC set to 0 got no card or story.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `instructions`: 4,000 characters pass publish, 5,001 fail (`game-state.limit.death-instructions`); the draft limit is 6,000.

Not tested yet: a companion knocked out in a real fight, ordinary non-lethal injury scenes, and rewritten health `usageInstructions`. Multiplayer is not tested by policy.

## Pitfalls

- **Expecting a player-facing permadeath toggle.** There is none; set `permadeath` in the world.
- **Rewriting the health Resource and losing the death rules.** The blank health resource's `usageInstructions` say healing clears Near Death/Dying, that in non-permadeath games explicit healing can revive a Dead character but rest cannot, that in permadeath games a Dead character cannot be revived, and that Recover/Revive restore 35% of max health. Keep what your world needs when you edit it.
- **Missing `instructions`.** Validator error `Expecting string at 0.death.instructions`. Send an empty string if you want none.
- **Old worlds.** The knock-out text became the default for new worlds in October; existing worlds keep what they saved.
- **Health losses follow the health resource's `usageInstructions`**, not the action-resolution instructions (`generateActionInfo`); a narrated injury counted as a deduction in tests.

## Branch notes

Same defaults, shape and validator answers on prod, beta and alpha (wiki field diff, 2026-12-08: no differences). Patch notes: Beta May 7 (solo permadeath downed flow shows Continue), Beta May 21 (recovery prompt in story feed, input stays editable), Alpha Aug 19 and Prod Aug 25 (AI-written denouement for permadeath, shared ending for permanent party deaths, same-turn damage and healing resolve as one total), Alpha Sep 23 / Beta Sep 25 / Prod Sep 28 ("Resurrection instructions" label and meaning), Alpha Oct 16 (new default text for new worlds). The tested flow is prod v38 only.

## Related

- [Endings, death and permadeath](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)
- [`endGame` setting](end-game.md)
- [`lose-game` effect](../effects/lose-game.md), [`end-game` effect](../effects/end-game.md), [`npc-health` effect](../effects/npc-health.md)
- [`player-resource` condition](../conditions/player-resource.md)
- [`Resource` record](../components/resource.md)
- [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)

## Evidence

- Blank-world defaults of `initialGameState.death` and the health Resource, prod/beta/alpha, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/death.json`; no differences between branches).
- `POST /validate` probes on the starter world, draft and publish, all three branches, Dec 8, 2026: missing `instructions`, unknown field (wiki article endings-and-death).
- Field survey, 2 real worlds per branch: both fields present in both worlds.
- Patch notes (wiki changelog): Prod Aug 25, Sep 28; Beta May 7, May 21, Sep 25; Alpha Aug 19, Sep 23, Oct 16.
- Live play, private production test world, v38, Dec 8, 2026/09: 0 health with `permadeath` false and true, as described above (wiki engine/endings-and-death evidence lines).
- Field notes, "0 HP flow" (v37).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 7-9, probe P05.
