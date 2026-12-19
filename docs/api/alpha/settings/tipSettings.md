# World setting `tipSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-19 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## tipSettings

### What it is

`tipSettings` controls the short tips shown while a turn loads: the list of tips, whether they show at all, and how often. Tips are off by default. [official]

### Where it lives

`initialGameState.tipSettings`, a top-level world setting. Players can also hide tips with their own Show New Player Tips setting. [official]

### Fields

- <a id="f-setting-tipSettings-tips"></a>`tips` (array): Blank-World Default: 59 tips (longest 140 characters), for example about typing freely, "Ask the Narrator", and `@` mentions
- <a id="f-setting-tipSettings-tipDisplayEnabled"></a>`tipDisplayEnabled` (boolean): Blank-World Default: `false`
- <a id="f-setting-tipSettings-tipTurnInterval"></a>`tipTurnInterval` (number): Blank-World Default: `5`
- <a id="f-setting-tipSettings-tipMinimumTurns"></a>`tipMinimumTurns` (number): Blank-World Default: `1`
- <a id="f-setting-tipSettings-tipMaximumTurns"></a>`tipMaximumTurns` (number): Blank-World Default: `50`

Official default [official]:

```json
{
 "tips": [
  "There are no rules about what you type. Describe what you want to do in your own words - be as creative or detailed as you want.",
  "Have a question about the world or the game? Use the 'Ask the Narrator' command!",
  "Can't remember the name of a character or place? Try writing '@' followed by the first few letters.",
  "Stuck with no idea what to do next? Use the 'Ask the Narrator' command to ask for suggestions.",
  "Worried about convincing someone? Try taking the conversation one line at a time.",
  "Be ambitious and creative: Voyage rewards those who dream big!",
  "How you phrase things matters: the game rewards you for stylish, clever actions.",
  "Coordinate with party members in combat for powerful combined effects.",
  "The world is your oyster: find and claim a place to call home.",
  "Family is worth fighting for. Having a family in the game can lead to great stories.",
  "You can attack multiple times per turn, and so can your allies.",
  "Tell people your hopes and goals: you never know who may share your dreams.",
  "Death is not always the end…",
  "If there's something you want to do, go out and give it a try!",
  "Try describing your actions in detail. They may not always work out the way you expect, but it will make things more interesting!",
  "If you can't beat 'em, persuade 'em. Try convincing an enemy to come over to your side - or go over to theirs!",
  "You can solve a problem any way you can think of: fight, bribe, trick, steal, befriend. The choice is yours.",
  "You may spend a long time with your party members. Choose them wisely!",
  "You can try to dodge, block and attack all in the same turn.",
  "You can use items and take other actions in the same turn.",
  "Skills are most likely to succeed when you use them as intended: in their natural domain.",
  "Don't forget to stock up on items. Shops often have very powerful equipment for sale.",
  "You can level up by taking almost any action, so feel free to play the game whatever way you want.",
  "Don't forget to check in on your party members! Ask them how they're doing - and tell them how you feel!",
  "Sometimes you can insta-kill enemies if you get creative with your inputs.",
  "Party members can learn new skills and abilities as you progress through the story together.",
  "Environmental conditions can add modifiers to your skill checks. Use the world to your advantage!",
  "Tired of action and fighting? Look for a tavern or other gathering spot to socialize and start new relationships.",
  "To prepare for a fight, try giving your party members orders to carry out in combat.",
  "Social skills are very powerful. Persuasion can save a lot of lives.",
  "Don't think you can win a fight? Try making a deal instead.",
  "You don't have to do it all yourself, you know: hire people to do jobs for you!",
  "Tired of traveling? Try learning how to fly or teleport or look for other forms of travel in the world.",
  "There's nothing you can't do if you put your mind to it, from starting a revolution to founding your own country!",
  "Turn order is determined by level and a random initiative value. Higher level characters tend to act first.",
  "Characters without targets (like those that are buffing or healing) act before characters who are targeting enemies.",
  "Multiple defensive effects stack multiplicatively. Layer your defenses!",
  "Damage reduction scales with level difference, but has diminishing returns.",
  "Different enemies can have different resistances, vulnerabilities, immunities or weaknesses, which will greatly affect the damage they take.",
  "Try different damage types to discover enemies' weaknesses!",
  "Healing actions use the same success strength as attacks; stronger successful outcomes heal more.",
  "Your equipment's damage bonus increases overall damage by 10% per point.",
  "Equipped items with an armor stat reduce incoming damage linearly: 1000 armor grants 90% damage reduction.",
  "Want a quest? Try asking an NPC about their problems!",
  "Most places and characters you meet have secrets to uncover: get exploring!",
  "Your Journal contains a wealth of information about the world's people, places and ideas.",
  "Want to learn more about the world? Try reading books or watching television or other media!",
  "Looking for cool gear? Don't forget to loot dead enemies and search areas where powerful items might be found!",
  "Need some help fighting? Recruit NPCs to join your party! Anyone you meet can become an ally—if you can convince them to take your side.",
  "Can't find the skill you want? Try asking NPCs about any new skill you can imagine. They just might be able to teach it to you.",
  "You can unlock custom abilities when your character does new things in the game.",
  "Need ideas about how to start your story off? Try feeding some basic concepts to the Background Generator and editing what you get back.",
  "Don't forget to explore. Open up the map and try going to a new location.",
  "Abilities give you bonuses to success and allow you to perform the actions they describe without ever needing any items.",
  "The memory system remembers. Reference past events, people you've met, and places you've been - even from many turns ago!",
  "Locations, NPCs, and quests generate dynamically based on your actions. Every playthrough creates unique content!",
  "Don't quit after failure! Mistakes, setbacks and even death can lead to memorable stories.",
  "Every action teaches you something. You gain XP from attempting things, not just succeeding at them.",
  "If you don't know what to do, press the submit button to continue without an action."
 ],
 "tipDisplayEnabled": false,
 "tipTurnInterval": 5,
 "tipMinimumTurns": 1,
 "tipMaximumTurns": 50
}
```

### Shape

- The validator checks types only. An empty list, 500 tips, a single 60,000-character tip, an interval of 0 or -1, and a minimum above the maximum all validated. [validator 2026-12-19]
- An unknown field is a `game-state.schema.unknown-field` warning. [validator 2026-12-19]
- Survey: both worlds per branch carry every field. [survey]

```json
"tipSettings": {
  "tips": ["Use the Ask the Narrator command when you are stuck."],
  "tipDisplayEnabled": true,
  "tipTurnInterval": 5,
  "tipMinimumTurns": 1,
  "tipMaximumTurns": 50
}
```

Not validated as written (shortened tip list, display switched on). The blank-world value validated at draft and publish on all three branches (2026-12-08). [validator 2026-12-08]

### How it works in play

Not tested yet. Patch notes only: tips stay off unless enabled (Prod Oct 19); turn tips follow these settings for whether they show, when they appear and how often they repeat, and skipped turns do not use up a tip (Alpha Oct 14); players who turn off Show New Player Tips also hide tips during turn loading (Prod Sep 28). No source defines what `tipMinimumTurns` and `tipMaximumTurns` bound exactly. Test: enable tips with a unique tip, interval 2, and watch loading screens across 10 turns in a new game; then vary the minimum and maximum. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: tips never showed, though the game state's Remaining Tips rotated (ONE,TWO,THREE to TWO,THREE,ONE). The a test account had New Player Tips off in Settings > User Interface, which may hide them. [tested 2026-12-09] [retest due]

### Pitfalls

- **Tips never show**: `tipDisplayEnabled` is `false` by default, and a player may also have tips off. [not yet tested]
- **Impossible values** (minimum above maximum, interval 0) validate; the engine's reaction is unknown. [validator 2026-12-19]
- **Removing a field** is an error; send all five. [validator 2026-12-19]

### Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). Prod has the default-off and player-setting notes; Alpha has the interval and repeat description. [validator 2026-12-08]

Evidence:
- Blank-world `tipSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/tipSettings.json`).
- `POST /validate` probes Dec 8, 2026: empty list, 500 tips, long tip, interval 0 and -1, minimum above maximum (wiki ai-instructions).
- Field survey, 2 real worlds per branch.
- Patch notes: Prod Oct 19, Alpha Oct 14, Prod Sep 28.
