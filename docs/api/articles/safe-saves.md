---
title: "Saving and publishing safely through the API"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "A publish from an old-layout backup that validated with warnings only but stored four collections empty, Nov 2026"
  - "Server-side migrations of drafts between compatibility revisions observed on GET, Nov-Dec 2026"
  - "Blank worlds created on all three branches on 2026-12-08: production v38 rev 7, beta v38 (pending upgrade to rev 7), alpha v39 (pending upgrade to rev 2)"
summary: "Saving and publishing a Voyage world through the API takes a few extra checks to keep your data intact."
---
Saving and publishing a Voyage world through the API takes a few extra checks to keep your data intact. Validation passing does not prove that a save kept your content, and drafts can change on the server without an edit from you. Following the steps below helps you catch missing data, avoid branch upgrades you cannot undo, and prevent publish failures.

## Count collections before and after a save

Validation passing is not proof that a save kept your data. A world built from an older-layout backup validated with warnings only, yet the save stored its quests, quest triggers, arcs, and narrative events empty. The published world had none of them.

> **Warning**
> A save can validate with warnings only and still store major collections as empty. Never rely on validation alone before you publish.

Before any save or publish, count the main collections in your file. After the save, take a fresh download and count those same collections again. Stop if any collection is empty or smaller than before.

Check these main collections:

- Quests
- Quest triggers
- Narrative events
- NPCs
- Locations
- Triggers

Compare the records you authored. The server may regenerate some records itself, for example generated quest-progress triggers. Comparing the records you authored keeps those server-regenerated records from skewing your check.

## Account for server-side draft migrations

Drafts can migrate on the server without any edit from you. For example, a compatibility revision bump can rewrite fields such as image links.

If you use a "the live draft changed" check, normalize those server-side rewrites before the check stops you.

## Work on one branch per world

Work on one branch per world. A draft saved through alpha or beta can be upgraded beyond what production supports, and publishing on production does not downgrade it.

Branches do not always run the same version. On 2026-12-08, a blank world created on each branch had the following version:

| Branch | Blank world version (2026-12-08) |
| --- | --- |
| production | v38 |
| beta | v38 |
| alpha | v39 |

Keep each world on its own branch so a save through alpha or beta does not upgrade your draft past what production supports.

## Check publish behavior and trigger limits

Publish only when you mean to. A publish response always shows `visibility: private`, which is normal.

Also check trigger length before you publish. Triggers have a 10,000-character limit that the validator checks at publish. Long packed data in one trigger can pass draft validation and fail at publish.

## Summary

- Count quests, quest triggers, narrative events, NPCs, locations, and triggers in your file and in a fresh download after saving, and stop if any is empty or smaller than before.
- Compare the records you authored, because the server may regenerate some records itself, such as generated quest-progress triggers.
- Normalize server-side rewrites from compatibility revision bumps (such as image links) before a "the live draft changed" check stops you.
- Work on one branch per world, because a draft saved through alpha or beta can be upgraded beyond what production supports, and publishing on production does not downgrade it.
- Publish only when you mean to, expect `visibility: private` in the publish response, and keep triggers within the 10,000-character limit checked at publish.
