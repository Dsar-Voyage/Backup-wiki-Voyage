# World setting `relationshipStages` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-11 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## relationshipStages

Official default [official]:

```json
[
 {
  "name": "Nemesis",
  "minScore": -100,
  "maxScore": -81
 },
 {
  "name": "Antagonist",
  "minScore": -80,
  "maxScore": -61
 },
 {
  "name": "Hostile",
  "minScore": -60,
  "maxScore": -41
 },
 {
  "name": "Unfriendly",
  "minScore": -40,
  "maxScore": -21
 },
 {
  "name": "Cold",
  "minScore": -20,
  "maxScore": -1
 },
 {
  "name": "Neutral",
  "minScore": 0,
  "maxScore": 0
 },
 {
  "name": "Warm",
  "minScore": 1,
  "maxScore": 20
 },
 {
  "name": "Friendly",
  "minScore": 21,
  "maxScore": 40
 },
 {
  "name": "Confidant",
  "minScore": 41,
  "maxScore": 60
 },
 {
  "name": "Ally",
  "minScore": 61,
  "maxScore": 80
 },
 {
  "name": "Devoted",
  "minScore": 81,
  "maxScore": 100
 }
]
```
