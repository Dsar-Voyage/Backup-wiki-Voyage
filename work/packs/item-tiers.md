title: Item tiers are required
section: reference
branches: [prod, beta]
verified: 2026-11-02
evidence:
- "Validator errors and field probes, Nov 2026 (Voyage 2.54.7)"
FACTS:
- Since Voyage 2.54.7 the validator ERRORS on a world without `itemSettings.tiers`: "Item tiers must be an object", then "Configure between 1 and 10 item tiers".
- Existing worlds were migrated with 4 default tiers: mundane (Mundane, #bcbcbc, value 1-100, generation allowed), artisan (Artisan, #2fb6ff, 30-500, allowed), special (Special, #ce85ff, 300-3000, allowed), legendary (Legendary, #ff7865, 3000-10000, not allowed). A world rebuilt from an older download lacks them and fails until tiers are added.
- Tier fields (probed): `displayName` 0-48 characters; `color` six-digit hex; `description` 1-2000 characters; `rarityGuidance` 1-2000 characters; `generationAllowed` boolean; `valueRange` {min, max} in world currency; `bonusPolicy.initialMaximumPicks` optional.
- An item's tier is set by its `tier` field (the tier key). In the same release `itemSettings.itemValueVariation`, `lootValueMultiplier` and `lootValueVariability` became "unknown field" warnings.
