# Record `Arc` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Arc

### Fields

- <a id="f-record-Arc-creationTick"></a>`creationTick` (type not recorded; required [validator])
- <a id="f-record-Arc-escalationLevel"></a>`escalationLevel` (type not recorded; required [validator])
- <a id="f-record-Arc-expectedConclusion"></a>`expectedConclusion` (type not recorded; required [validator])
- <a id="f-record-Arc-minQuestsForConclusion"></a>`minQuestsForConclusion` (type not recorded; required [validator])
- <a id="f-record-Arc-status"></a>`status` (type not recorded; required [validator]; one of `active`, `resolved`, `dormant` [validator])
- <a id="f-record-Arc-surfacePremise"></a>`surfacePremise` (type not recorded; required [validator])
- <a id="f-record-Arc-theme"></a>`theme` (type not recorded; required [validator])

Key rule: Keep `"Template": {}` on every Arc. Downloaded worlds carry it on every world definition, and in testing a Trait or Quest without it failed validation as “not a world record or listed by any owner”. [validator]
