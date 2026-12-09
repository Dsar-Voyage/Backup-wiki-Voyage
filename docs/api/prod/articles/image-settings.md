---
title: "Image model and image prompt settings"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Official OpenAPI for each branch, fetched 2026-12-08: imageModelSource (string) and imagePromptConfiguration (areas, items, locations, npcs and regions strings) as shared fields of every image-generation request (ImageRequestBase)"
  - "Official blank world for each branch, fetched 2026-12-08: neither setting is present"
  - "A world of ours read through the Creator API on prod, Dec 2026: both settings at the top of initialGameState, with a model id string and three prompt fields of about 5,000 characters each"
  - "Our own POST /validate runs on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: model id strings (known, unknown, empty), null and number values; prompt objects (full, empty, unknown key, number, string, null); prompt field sizes from 2,000 to 20,000 characters; the example on this page"
  - "A test world, Nov 2026: removing and re-adding a mod dropped a region image prompt"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
summary: "Where a world keeps its image model and its image prompt text, what the validator accepts, the 5,000 and 15,000 character limits, and what is still untested."
---
Two world settings steer the pictures Voyage generates for a world: `imageModelSource` names the image model, and `imagePromptConfiguration` holds style text for each kind of picture. Neither is in a blank world, so you won't see them until you set image prompts or an image model in Studio or add them yourself. This page covers where they live, what the validator accepts and what the notes say they do.

Image uploads, approval and the generation endpoints are in [Images, uploads and approval](images-uploads.md). Map art is in [Making map art](map-art.md).

## Where they live

Both settings sit at the top of `initialGameState`, next to `locationSettings` and the other world settings:

```json
{
  "imageModelSource": "falai-gpt-image-2",
  "imagePromptConfiguration": {
    "npcs": "Painted portrait, soft light, muted colors.",
    "locations": "Wide painted establishing shot.",
    "areas": "Painted interior or street view.",
    "regions": "Top-down painted map, no text or labels.",
    "items": "A single object on a plain dark background."
  }
}
```

These two settings, merged into the starter world, validated at the draft and publish stages on prod, beta and alpha with 0 errors and 0 warnings. Validation shows the shape is accepted; it does not show what the generator does with the text.

The official blank world has neither key on any branch. A world of ours that set them in Studio, read back through the Creator API on prod, had both at this spot. The OpenAPI description uses the same two names, with the same five prompt fields, as optional fields of every image-generation request (`POST /worlds/{shortId}/images/npc`, `item`, `location`, `area` and `region-map`); see [Images, uploads and approval](images-uploads.md#generate-an-image).

## imageModelSource

A string naming the image model that generates the world's pictures while it is being edited.

What the validator accepted, the same on all three branches and at both stages:

| Value | Result |
| --- | --- |
| `"falai-gpt-image-2"` (the id in our world) | Valid |
| `"not-a-model"` | Valid, no warning |
| `""` | Valid |
| `null` or a number | Error `game-state.schema.invalid-value` ("Expecting string at ... imageModelSource") |

So the validator checks only that it is a string. It does not check the model id, and no official source lists the valid ids. Set the model in Studio rather than typing an id: a Studio fix in [Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084) was for "worlds that couldn't be saved in Studio because of a broken image model setting".

What the notes say about image models:

- The editor image model is separate from the player's. Creators can choose editor image models for portraits, location images and region maps, which "apply to images generated while editing a world; in-game image model choices are configured separately" ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525261016592683159)).
- One Image Model selector, with one catalog, replaced the older pickers in runtime settings, Studio and the legacy editor, with GPT Image 2 Medium as the default at the time ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)).
- GPT Image 2 Low and Medium were retired and removed from the picker. They "were already making images with GPT Image 2.5 Flare Low" ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). On alpha, retired models no longer appear in Studio and portrait settings ([Alpha, October 31](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1566135086330675313)).

The player's own image model, used for pictures made during play, is in [What players control](player-settings.md#ai-models-and-images). A world's model setting does not decide what a player's game generates.

## imagePromptConfiguration

An object with up to five optional strings, one per kind of picture:

| Field | Steers pictures of |
| --- | --- |
| `npcs` | NPC portraits |
| `locations` | Location images |
| `areas` | Area images |
| `regions` | Region maps |
| `items` | Item images, by tier |

The validator's own description of the shape is `Partial<{ npcs: string, locations: string, areas: string, regions: string, items: string }>`, so every field is optional.

| What we sent | Result (all branches, both stages) |
| --- | --- |
| All five fields | Valid |
| `{}` | Valid |
| An extra field, `portraits` | Valid with `game-state.schema.unknown-field`, which says the field "may have no effect" |
| A number in a field | Error `game-state.schema.invalid-value` |
| A string or `null` instead of the object | Error `game-state.schema.invalid-value` |

### Size limits

At publish, each field holds up to 5,000 characters and the five together up to 15,000. These were the boundaries on all three branches:

| Text | Draft | Publish |
| --- | --- | --- |
| One field of 5,000 characters | valid | valid |
| One field of 5,001 | valid | error |
| One field of 20,000 | valid | two errors (the field and the total) |

The publish errors read, for example:

```text
game-state.limit.image-prompt-instructions: Image prompt instruction text for NPCs exceeds the 5,000 character limit by 1 character
game-state.limit.image-prompt-configuration: Image prompt configuration exceeds the 15,000 character limit by 5,000 characters
```

The draft stage accepted 20,000 characters in one field, so a draft can save text that will not publish. Unlike the AI instruction limits, we found no separate, larger draft limit here. The other world limits are in [Limits](limits.md).

### What the notes say

- Creators can configure the image prompts for NPCs, locations and regions ([Beta, May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221)).
- The LoRA (oil paint stylization) toggles for characters and locations came in June and were removed in August, "while image-type prompt fields remain available" ([Beta, June 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1517269517967823010); [Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)).
- A remix keeps the source world's image prompts ([Beta, July 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1524068287045177515)).
- A world that imports an art-direction mod keeps that style for portraits, locations, areas, regions and items, and blank image prompts inherit the style from the layer below ([Alpha, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1559336112021835826)). See [Mods and remixes](mods-and-remixes.md).
- Creators can direct item artwork by tier with a custom item image prompt ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)); alpha names the field: "Set `items` in your world's image prompt settings" ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). See [Items](items.md).
- Studio can show the image prompt it plans to use ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)), and prompts blocked by the provider's safety filter get a clear explanation ([Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941)).

One trap from a November 2026 test world: removing a mod and adding it back reset `regionMapBorderFeatheringEnabled` and dropped the world's `regions` image prompt. After any mod change, read both settings back. See [Mods and remixes](mods-and-remixes.md#what-a-mod-can-change).

## Writing the prompt text

No source says how the generator combines your text with its own prompt, so keep each field to style and rules that hold for every picture of that kind:

- the medium and the look (painted, ink, photographic; palette; light);
- framing (portrait crop, wide establishing shot, top-down map);
- what to leave out (text and labels on maps, a busy background behind items).

Leave out names and one-off details. Text in `npcs` applies to every portrait, so a single character's look belongs on that NPC's record, not here.

## The name filter

`nameFilterSettings` is not an image setting. It replaces overused generated names. It is covered in [Generation settings](generation-settings.md#name-filter-and-random-names).

## Not yet tested

- What an unknown or empty `imageModelSource` does when Studio or the API generates a picture.
- Whether each prompt field reaches the generator, and how it combines with a request's own `imagePrompt`.
- Whether `imagePromptConfiguration` affects pictures made during play.
- Per-tier item art from the `items` field.

## Summary

- `imageModelSource` (a string) and `imagePromptConfiguration` (up to five strings: `npcs`, `locations`, `areas`, `regions`, `items`) sit at the top of `initialGameState`. A blank world has neither.
- The validator checks only types: any model id string passes. Set the model in Studio.
- Each prompt field holds 5,000 characters at publish and the five together 15,000. A draft accepted 20,000 in one field.
- The editor's image model is separate from the player's in-game choice.

**Read more:** [Images, uploads and approval](images-uploads.md), [Making map art](map-art.md), [Items](items.md), [Mods and remixes](mods-and-remixes.md), [What players control](player-settings.md).
