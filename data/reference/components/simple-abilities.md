---
id: component/SimpleAbilities
kind: component
title: "SimpleAbilities"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-27
published_because: [official]
---
# SimpleAbilities

> Stub written by catalog.py. An agent fills every section below from evidence, then sets status.

## What it is

A plain list of what an NPC can do, one short text per ability. It replaces `NPC.abilities` in the beta and alpha layout. These are free texts for the AI, not links to [`Ability` record](ability.md) records.

## Where it lives

- `entities.<id>.components.SimpleAbilities` on an NPC. The beta and alpha agent guides list it as optional for `NPC` only.
- On prod the list is still `NPC.abilities`.
- Survey (beta and alpha read format): 1,030 of 1,034 NPCs have it.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `abilities` | array of strings | yes | May be empty. A plain string, `null`, numbers or objects are errors. |

No size limit was hit at 1,000 entries (draft and publish). Any other field fails: "SimpleAbilities.zzz is managed by the game for this entity."

Example (the component validated at draft and publish on beta revision 30 and alpha revision 33 on the starter NPC, 0 errors, 0 warnings, 2026-12-27; the starter NPC also has a `Voice`):

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": {
      "type": "ntyp0001",
      "factionId": "fact0001"
    },
    "Name": {
      "name": "Mara Venn"
    },
    "Description": {
      "text": "The innkeeper of the Lantern Inn."
    },
    "Placement": {
      "currentLocation": "loc00001",
      "currentArea": "area0002"
    },
    "SimpleAbilities": {
      "abilities": [
        "Knows every knot."
      ]
    }
  }
}
```

## How it works in play

Not tested yet in this layout. On prod, `NPC.abilities` stays fixed in play and no trigger changes it (see [`NPC` record](npc.md)).

## Pitfalls

- `NPC.abilities` on beta and alpha is only an unknown-field warning, so the list can be lost without an error.
- Do not use it on prod yet. The prod validator accepts the component with no message, but prod still stores abilities in `NPC.abilities`, and no test shows that it reads this component.
- The validator also accepts it on a premade character, an NPC type and a location. No source says it does anything there.
- Writing `{name, description}` objects fails: "Expecting string".

## Branch notes

- alpha since revision 30 (December 22, 2026), beta at revision 30 (seen December 24). Rollout: npc-shared-components.
- prod v39.24: not in its agent guide or blank world.

## Related

[`NPC` record](npc.md), [`Character` record](character.md), [`Ability` record](ability.md), [`Secrets` record](secrets.md), [NPC records: what can change in play](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html)

## Evidence

- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- Field survey, beta and alpha, Dec 27, 2026.
