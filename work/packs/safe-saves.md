title: Saving and publishing safely through the API
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
- "A publish from an old-layout backup that validated with warnings only but stored four collections empty, Nov 2026"
- "Server-side migrations of drafts between compatibility revisions observed on GET, Nov-Dec 2026"
- "Blank worlds created on all three branches on 2026-12-08: production v38 rev 7, beta v38 (pending upgrade to rev 7), alpha v39 (pending upgrade to rev 2)"
FACTS:
- Validation passing is not proof a save kept your data. A world built from an older-layout backup validated with warnings only, yet the save stored its quests, quest triggers, arcs and narrative events EMPTY, and the published world had none of them.
- Before any save or publish, count the main collections (quests, quest triggers, narrative events, NPCs, locations, triggers) in your file AND in a fresh download after the save, and stop if any is empty or smaller than before.
- The server may regenerate some records itself (for example generated quest-progress triggers), so compare the records you authored.
- Drafts can migrate on the server without any edit from you (a compatibility revision bump can rewrite fields such as image links). A "the live draft changed" check should normalize those rewrites before it stops you.
- Work on one branch per world. A draft saved through alpha or beta can be upgraded beyond what production supports and publishing on production does not downgrade it. On 2026-12-08 a blank world created on alpha was v39, while production and beta were v38 (beta's blank world had a pending upgrade to rev 7).
- Publish only when you mean to: a publish response always shows `visibility: private`, which is normal.
- Triggers have a 10,000-character limit that the validator checks at publish; long packed data in one trigger can pass draft validation and fail at publish.
