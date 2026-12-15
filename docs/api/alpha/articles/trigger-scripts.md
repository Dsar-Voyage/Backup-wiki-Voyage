---
title: "Trigger scripts: how they run and how they fail"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Live play logs: scripts with a bare top-level return never ran (431 of 436 scripts in one large world), Oct 2026"
  - "Live play logs: a trigger that pushed 11 effects applied 10; the 11th was lost (same turn) or applied a tick later, Sep and Dec 2026"
  - "Playtests with ~150 per-turn scripts vs ~20, Oct 2026"
  - "Live play, Oct 2026: shop scripts placed last in a busy planning phase were skipped; a timing probe on a test world measured whole phases under 100 ms"
  - "Our own POST /validate runs on the starter world, prod, beta and alpha, 2026-12-08: a trigger with 6 conditions passes draft and fails publish (game-state.limit.trigger-condition-count)"
  - "Test rounds, Nov-Dec 2026: a flag set by a script-based dispatcher chained to other triggers within the turn; a value a state-phase script saved in storage was read by planning-phase triggers the next turn; a planning-phase script read story-text as empty"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Oct 21, Nov 13, Nov 18), Beta (Oct 23, Nov 18), Production (Oct 26, Nov 19, 2026)"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: five 150 ms planning-phase scripts on one turn: 3 finished, the 4th timed out, the 5th was skipped with a 'Trigger scripts (planning): 1 failed, 1 skipped (timeout)' warning; typed effects of all five applied"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), satisfyingPlayers in Studio scripts; Alpha and Beta (Dec 9, 2026) list the same"
summary: "Voyage runs trigger scripts at the top level of a sandboxed JavaScript isolate with a shared time budget and a per-trigger effect cap."
---
Voyage runs trigger scripts at the top level of a sandboxed JavaScript isolate with a shared time budget and a per-trigger effect cap. When a script cannot run or is skipped, the trigger's typed effects still apply, and extra effects can be dropped or slip to a later tick. Understanding these rules helps you avoid applying half the work or losing effects.

## Top-level execution and bare returns

Each trigger script runs at the top level of a sandboxed JavaScript isolate. A bare `return` outside a function is a syntax error ("Illegal return statement"). The script then never runs, Studio shows no error, and the trigger's typed effects still apply.

Wrap every script in an immediately-invoked function:

```js
(function () { ... })();
```

Compile-check your scripts at the top level before saving, for example with Node's `vm.Script`. Testing them with `new Function(...)` hides this error.

## Time budgets, errors, and skipped scripts

All scripts in one phase share one time budget per tick, reported as 500 ms. When that budget is used up, the remaining scripts are skipped. A script that throws is also skipped. In both cases, the trigger's typed effects still apply.

We measured it in December 2026 on prod. Five planning-phase scripts ran on one turn, each busy-waiting 150 ms (`Date.now()` works in scripts). Scripts 1 to 3 finished. Script 4 was stopped with the error "Script execution timed out.", and script 5 never started. The Logs then showed a warning row:

> Trigger scripts (planning): 1 failed, 1 skipped (timeout). First affected: … Script changes may be missing; static effects can still run and one-time triggers can be consumed.

So the budget ran out after more than 450 ms and less than 600 ms of script time, which fits 500 ms. The "effect applied" rows for triggers 4 and 5 still appeared: their typed effects ran without their scripts.

The notes confirm this from Voyage's side. On alpha, when scripts fail or are skipped, the game log can warn which triggers are affected, and explain that some effects may still run or that one-time triggers may still be used up ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)). So a skipped script can still spend a one-shot trigger. The same alpha note says fast scripts in large worlds are less likely to time out or cause later scripts to be skipped, because of less unnecessary data copying. Prod and beta list the matching fix as "Fixed trigger scripts sometimes stopping in large worlds" ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067); [Beta, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1563307165496770641)).

What we did see: on busy turns in October 2026, shop scripts placed last in the planning phase were skipped while scripts earlier in the list ran. Put player-facing scripts first. A timing probe on a test world measured whole phases under 100 ms, so mid-turn script kills in large worlds have another cause; see [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

> **Warning**: Even when a script never runs or is skipped, the trigger's typed effects still apply, and a one-time trigger may still be used up. If a script decides whether something should happen, push the effect from the script (`effects.push(...)`) and leave the typed effects empty. A skipped script then does nothing instead of applying half the work. For one-shots, make the trigger recurring and gate it on a done flag the script sets, as in [Trigger recipes](trigger-recipes.md#7-a-one-shot-that-retries-until-it-is-done).

A world with many every-turn scripts is fragile. Cutting every-turn scripts from about 150 to about 20 removed skipped work in testing. Keep gating logic out of scripts when you can:

- Put every gate that can be expressed as a typed condition into typed conditions rather than script checks. A trigger may have up to 5 conditions; a sixth passes draft validation and fails at publish ([Limits](limits.md#triggers-and-scripts)).
- Split a trigger per case instead of OR-ing in a script.

## Effect cap per trigger

One trigger applies at most 10 effects in a turn, and that cap includes effects pushed by its script. Extra effects are dropped or slip to a later tick.

- Put the most important effect first, for example the story note.
- Hand the rest to follower triggers that read leftovers from `storage`. Script `storage` is shared across triggers: in testing, a flag set by a script-based dispatcher chained within the turn, and a value a state-phase script saved was read by planning-phase triggers on the next turn. One script-to-script handoff in the same phase failed, so test each handoff in play; see [Trigger phases](trigger-phases.md#sharing-values-between-triggers-in-the-same-turn) and [Trigger recipes](trigger-recipes.md#4-chain-triggers-within-one-turn).
- A planning-phase script read `story-text` as empty. A script that must see the narration belongs in the state phase.

| Issue | Result | Fix |
| --- | --- | --- |
| Bare top-level `return` | "Illegal return statement"; script never runs, Studio shows no error, typed effects still apply | Wrap in `(function () { ... })();`; compile-check at top level with Node's `vm.Script` |
| Phase time budget used up (about 500 ms per tick) | Remaining scripts are skipped; typed effects still apply | Cut every-turn scripts; move gates to typed conditions; put player-facing scripts first |
| Script throws | Script is skipped; typed effects still apply | Push effects with `effects.push(...)`; leave typed effects empty |
| Over 10 effects in a turn | Extra effects are dropped or slip to a later tick | Put the most important effect first; pass leftovers via `storage` |

## Reading each character's action (multiplayer)

On alpha, multiplayer trigger scripts can call `check()` for `action` or `action-text` with `perCharacter: true` to read each character's action. Characters who submit nothing return a blank entry ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). Prod's and beta's notes say multiplayer scripts can now tell which player typed each action ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577); [Beta, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1572725830927392818)). The notes do not show the full call or what it returns, and we do not test multiplayer, so this is untested here.

Scripts can also read `satisfyingPlayers`, which names the characters who met the trigger's conditions. The notes say to use their character keys to look up each one's own `check()` results, such as traits or rank ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). They do not show its shape, and we have not tried it. It is a different thing from the effect `target` value `satisfyingPlayers` ([Levels, XP, abilities and resources](progression.md)).

## Trigger names and fire counts

Two alpha fixes matter for one-shot triggers ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)):

- Triggers named `constructor`, `toString` or `__proto__` failed to fire correctly or affected the wrong players. Avoid those names on branches without the fix.
- Trigger counts now survive saving and reloading, which keeps one-shot triggers from firing again.

We have not tested either. Prod and beta notes do not list these fixes yet.

## Summary

- Wrap every script in `(function () { ... })();` and compile-check at the top level (for example with Node's `vm.Script`), not `new Function(...)`.
- Push conditional effects with `effects.push(...)` and leave typed effects empty so a skipped script does nothing instead of applying half the work.
- Keep every-turn scripts low and put player-facing scripts first. The phase budget is about 500 ms per tick (450 ms of script time passed and 600 ms did not in our test); the 5-condition limit is checked at publish.
- Stay within 10 effects per trigger per turn by placing the most important effect first and passing leftovers to follower triggers through `storage`.
- On alpha, `perCharacter: true` with `check()` reads each character's action in multiplayer, and triggers named `constructor`, `toString` or `__proto__` were fixed.

**Read more:** [Trigger recipes](trigger-recipes.md), [Trigger phases and same-turn order](trigger-phases.md), [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).
