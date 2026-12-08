READY WITH FIXES — correct article overstatements and validator presentation before publication.

Reviewed offline on 2026-12-08. All 11 articles were compared with their corresponding pack, treating only `FACTS` as authority for article claims. No files other than this report were edited. Locations below refer to the checked-in files; article fixes must also be reflected in the generated HTML, article Markdown exports, and search data.

## Must fix

1. **Validator tables are not verbatim.** `docs/prod/records/{Area,Location,TriggerDefinition,ItemDefinition}.html:12–16` and `docs/alpha/records/{Area,Location,TriggerDefinition,ItemDefinition}.html:12–16` claim that paths, messages, and codes are verbatim, but remove the entity/component prefix from paths and schema messages and replace the probe entity ID with a placeholder in invariant messages. Codes are unchanged, and each page's expanded full probe matches its source. **Fix:** render the original paths and messages in these tables; alternatively explicitly label the abbreviated presentation and expose the exact values alongside it. Generator cause: `tools/build_site.py:84–88`.

2. **Tested narrator patterns become promises.** `content/engine/narrator-reliability.md:12,30,60` says “You can get reliable behavior,” “You can avoid drift,” and “Prevent date drift”; the pack reports what passed 3 of 3 and what held in date tests, not guaranteed reliability (`work/packs/narrator-reliability.md:11,13`). These statements also appear in `docs/articles/narrator-reliability.html:12,19,34`. **Fix:** describe these as patterns that worked in the reported tests, retain the 3-of-3 scope, and replace “Prevent” with test-qualified wording.

3. **Measured script-kill results become a general prediction.** `content/engine/script-kills.md:48,50` drops “In testing” from the object-count relationship and promises that readers can bring a full-story build from 0.92 to about 0.12 kills per turn. The pack describes one tested world/route and the changes that produced that result (`work/packs/script-kills.md:8–10`); it does not predict another world's rate. Also present in `docs/articles/script-kills.html:32`. **Fix:** say that the relationship and reduction were observed in the tested build; keep the numbers as measured results, not expected outcomes.

4. **An exhaustive operation list is asserted without a supporting fact.** `content/engine/scene-strip.md:36` / `docs/articles/scene-strip.html:26` calls `moveHere` and `moveAway` “your only options here.” The pack establishes `moveHere`, its counterpart `moveAway`, and the absence of another scene effect, not an exhaustive list of `npc-placement` operations (`work/packs/scene-strip.md:10`). **Fix:** remove “your only options” and retain the pack's narrower counterpart/no-other-scene-effect statement.

5. **A branch-version claim comes from outside FACTS.** `content/guides/safe-saves.md:44–50`, specifically the beta v38 row at line 49, is supported by the pack's evidence metadata but not its `FACTS`: `work/packs/safe-saves.md:14` names only alpha v39 and production v38. The row is factually consistent with the snapshots, but violates this review's source restriction. Also present in `docs/articles/safe-saves.html:28`. **Fix:** remove the beta row from this article, or have the pack explicitly add the verified beta fact before regenerating it.

6. **Fixed text is broadened to an immutable record.** `content/engine/npc-records.md:31` / `docs/articles/npc-records.html:24` says “you cannot rewrite an NPC record in play.” The pack limits immutability to authored text and specified values while explicitly allowing relationship, health, membership, portrait, and placement changes (`work/packs/npc-records.md:10–11`). **Fix:** say “you cannot rewrite an NPC's authored text in play.”

7. **The damage summary overgeneralizes.** `content/engine/combat-damage.md:9,11` says “every hit” uses the four-input profile, although the pack explicitly exempts purely narrative damage (`work/packs/combat-damage.md:9,16`). The unqualified summary is also exposed in generated article metadata and listings. **Fix:** qualify this as calculated/logged combat damage and mention the narrative-damage exception in the summary or opening.

## Should fix

1. **Alpha companion requirements are described as missing fields.** `docs/alpha/records/Area.html:11–15` and `docs/alpha/records/Location.html:11–15` list requirements for `Place`, `Name`, `Description`, and `Transform` as “Required fields,” with the owning component repeated as the field path. The probes report companion-component invariants, not four missing properties inside Area/Location; line 15 also incorrectly says companion-component errors are listed separately. `docs/agents.html:23` repeats the missing-field-only description. **Fix:** distinguish required properties from required companion components, preserving the probe paths and messages and updating the agent-facing explanation.

2. **A warning loses its severity and differs between HTML and page data.** `docs/alpha/records/Location.html:15–16` puts “needs a containing Region” alongside errors without a severity label, although it is in `sources/alpha/probes/Location.json`'s `warnings` array. `docs/api/alpha/records/Location.json:32` omits it from `other_findings`, despite the HTML including it; it survives only in the full probe and difference data. **Fix:** label errors versus warnings in the table and expose both consistently in the machine-readable findings, retaining their severity.

3. **The universal eight-character-ID claim conflicts with the same pack's migration exception.** `content/guides/v38-entities.md:10,12,16` says every v38 entity key is eight characters, but lines 30 and 35 acknowledge that migrated records mostly retained their names. This contradiction originates in `work/packs/v38-entities.md:10–11`, so it is not an article-only invention. **Fix:** reconcile the pack first, then limit the eight-character assertion to generated IDs and state the legacy-name exception in the opening/summary.

4. **The upload-limit boundary is ambiguous.** `content/engine/images-uploads.md:36` / `docs/articles/images-uploads.html:22` says “Reaching that cap returns 429,” which can imply that upload 2,000 itself fails. The pack's FACTS establish a 2,000-per-day cap, while its evidence describes an error after 2,000 uploads (`work/packs/images-uploads.md:8,11`). **Fix:** say “Exceeding the daily cap returns 429” without asserting an unmeasured boundary behavior.

## Nit

No findings.

## Checks with no additional findings

- **Article fidelity:** all 11 titles, sections, branch lists, verified dates, and evidence lists match their packs. No changed numeric values or altered quoted error/log messages were found. The trait narrator-limit claim retains “reported” and the evidence's “not independently measured” qualification. Generated Markdown article exports match the content text after newline normalization. Other than the issues above, no unsupported article claims were identified.
- **Record coverage:** all ten requested full-probe disclosures match their source JSON exactly. No required property or companion requirement reported by those probes is missing or invented. Counts below distinguish properties from companions; no blank-world baseline errors needed exclusion.

| Branch | Record | Required properties | Required companions | Other errors / warnings |
| --- | --- | ---: | ---: | ---: |
| prod | Area | 2 | 0 | 1 / 0 |
| prod | Location | 5 | 0 | 2 / 0 |
| prod | NPC | 0 | 0 | 0 / 0 |
| prod | TriggerDefinition | 3 | 0 | 1 / 0 |
| prod | ItemDefinition | 4 | 0 | 0 / 0 |
| alpha | Area | 0 | 4 | 2 / 0 |
| alpha | Location | 0 | 4 | 1 / 1 |
| alpha | NPC | 0 | 0 | 0 / 0 |
| alpha | TriggerDefinition | 3 | 0 | 1 / 0 |
| alpha | ItemDefinition | 4 | 0 | 0 / 0 |

- **Branch metadata:** `docs/index.html` and all three branch overview pages match `skeleton/<branch>/version.json` and `world.json`'s `initialGameState`: prod document/saved v38 rev 7, no pending upgrade; beta document v38 rev 7, saved v38 rev 0, pending v38 rev 0 → rev 7; alpha document v39 rev 2, saved v39 rev 0, pending v39 rev 0 → rev 2. The home page summarizes pending status; branch pages expose the complete source/target metadata.
- **Privacy:** scanned all 365 files under `docs/` and 11 under `content/`, including HTML-decoded text, JSON, Markdown, and search data. No API-key values, bearer tokens, email addresses, account-ID values, or matching 12-character world URL/`shortId` values were found. Credential-related matches were schema names or redacted placeholders; upload-path matches were route placeholders, not account IDs. The public skeleton `shortId` is a 14-character placeholder beginning `BLAN`, not a private world ID. None of the three values in `local/skeletons.json` occurs in any of the 466 files scanned across `docs/`, `content/`, `sources/`, and `skeleton/`.
- **Attribution and wording:** all 181 HTML pages include “Not affiliated with Latitude.” No additional official-endorsement claims or recognizable foreign-wiki attribution/boilerplate were found. Article wording follows the packs; this offline review does not establish provenance against external sites.
