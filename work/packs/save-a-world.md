title: Building and saving a world through the Creator API
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
- "Latitude's agent guide for each branch, fetched 2026-12-08 (sections on world editing, conditional saves and ordering)"
- "Starter worlds sent to POST /validate on prod, beta and alpha at the draft and publish stages, 2026-12-08"
- "Each id field in the starter worlds pointed at a missing id and the validator's answer recorded, 2026-12-08"
- "A trait added by PUT to two copies of the same world got a different generated id in each, and a script that named it did nothing, 2026-12-05"
- "A test world read through the alpha host came back in the v39 layout and was still v38 when read through production afterwards, 2026-12-08"
FACTS:
- Each branch has its own Creator API host: production https://api.aidungeon.com/creator/v1, beta https://api-beta.aidungeon.com/creator/v1, alpha https://api-alpha.aidungeon.com/creator/v1. The official guide says to create, edit, validate and publish through the same host.
- Start every edit with GET /worlds/{shortId} and keep the ETag header from that response.
- To add one record, the guide's create call is POST /worlds/{shortId}/entities, once per record, with If-Match (the current ETag), a fresh Idempotency-Key header, and the record's fields. For an Area on every branch it also needs the owning Location's locationId. The response returns the new record's eight-character id in data.id and a fresh ETag for the next call. An interrupted request is retried with its original body and headers.
- For a full-document edit, start from a fresh download and keep shortId, the complete initialGameState and every existing id. Check the document with POST /validate, then save it with PUT /worlds/{shortId} and If-Match.
- In a full-document upload, a record key that is already a valid id (eight ASCII letters, digits, underscores or hyphens) is kept. Any other key is saved under a generated id, references to it are updated, and the response maps your key to the new id in data.entityIds.
- Generated ids differ from world to world. In testing, a trait added by PUT to two copies of the same world got a different id in each. Typed trigger conditions and effects that named it were converted to the new id, but a trigger script that named it in a string was not, so the script silently did nothing. Add, remove or check newly added records through typed triggers, or give them your own valid eight-character ids.
- POST /validate takes {"stage": "draft"} or {"stage": "publish"} with the world. Publish is the stronger check. Validation only checks; it never saves.
- A stale If-Match fails with 412 revision_conflict. Read the world again, redo your change on the fresh copy, and retry. Never resend an old full document blindly.
- A current-format document that still contains an old top-level list (such as npcs) is rejected with 400, which names each list and the component its records belong under.
- An upload in an older format is converted only if it keeps its original heroesVersion and compatibilityRevision.
- A save can fail with 409 studio_version_upgrade_required. Upgrading saves the world at the newer version, so the guide requires the creator's explicit approval first.
- On production and beta, a Location lists its areas as "areas": {"<areaId>": true}, and an Area that no Location lists is an error. On alpha, an Area names its Location in Transform.parentId instead.
- On alpha (v39), a place is one entity with several components: its role (Realm, Region, Location or Area; in the starter only Location has a field, entryAreaId; the top Realm has no parentId), Place (empty), Name {"name"}, Description {"text"} and Transform (position, rotation and scale, each {x, y, z}, plus parentId for the parent place).
- In the validator test, a Trait or a Quest without an empty "Template": {} component failed with "Entity ... is not a world record or listed by any owner." With "Template": {} added, the same starter world passed at both stages. Downloaded worlds carry Template on every world definition (items, NPC types, skills, abilities, story starts, game modes, traits, trait categories, premade characters, quests, triggers, voices and more).
- In the starter world, most links pointed at a missing id drew only a warning, so the validator still called the world valid (this does not show what a save would do). For three links no diagnostic mentioning the missing id was recorded in the probe when pointed at a missing id: PremadeCharacter.traits, Quest.questSource and Quest.questLocation. Check those yourself.
- ItemDefinition.category is checked against the world's item categories by exact id. A lower-case "weapon" drew a warning listing the allowed ids Armor, Consumable, Currency, Tool and Weapon.
- Reading a world (GET) through the alpha host returns it converted to the v39 layout without saving anything: the same world still read as v38 through production afterwards. Saving through alpha is different: it upgrades the world and there is no downgrade.
