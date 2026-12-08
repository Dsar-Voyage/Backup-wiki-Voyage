title: Working with the v38 entity format
section: guides
branches: [prod, beta]
verified: 2026-12-05
evidence:
- "Two copies of the same world compared after identical saves, Dec 2026"
- "Live play logs of scripts checking traits on v38 worlds, Dec 2026"
- "Production rollout of v38 observed on 2026-12-02"
FACTS:
- In v38 every record is an entity in `initialGameState.entities`, keyed by an id (ids the server generates are 8 characters; records converted from older worlds mostly kept their names as ids), holding `{id, components: {<Type>: {...}, Order: {order}, Template: {}}}`. World-wide settings (storySettings, itemSettings and so on) stay as top-level sections.
- When older worlds were converted, records mostly kept their names as ids. Records whose name collided with a record of another type (for example a region and a location with the same name, a location and a faction, a trait and an item type, a skill and an ability, an NPC and an NPC type) and all premade characters got generated ids instead. Typed references were converted to the new ids; text inside scripts was NOT.
- So in a script, `check({type: 'party-location'})` returns the location's id, not its display name, for those records.
- A record that a full-document save ADDS keeps its key if the key is already a valid id (8 ASCII letters, digits, _ or -, per the official guide); under any other key it gets a server-generated 8-character id, and that id is DIFFERENT in each world (a test copy and the main world get different ids for the same new record). The save response maps your key to the new id in `data.entityIds`.
- Typed conditions and effects that name a new record are converted to its id on save; script strings are not. A script that pushes `{type: 'player-traits', value: '<new trait name>'}` silently does nothing, and `check({type: 'player-traits'})` shows the id.
- Rule that works: add, remove and check NEW records only through typed triggers. Let the script set a storage flag or write-boolean, and let a typed trigger read it and do the add or remove. Never hard-code a generated id: it differs per world.
- When production moved to v38 (2026-12-02, unannounced), it upgraded older worlds when they were opened. For a short time the production API returned v38 worlds with settings only (no records), so an old download-edit-save script could have saved a world with no records. Always download first, check `heroesVersion`, and compare record counts after any save.
