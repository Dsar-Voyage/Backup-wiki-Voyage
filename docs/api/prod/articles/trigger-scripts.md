---
title: "Trigger scripts: how they run and how they fail"
section: engine
branches: [prod, beta]
verified: 2026-12-05
evidence:
  - "Live play logs: scripts with a bare top-level return never ran (431 of 436 scripts in one large world), Oct 2026"
  - "Live play logs: a trigger that pushed 11 effects applied 10; the 11th was lost (same turn) or applied a tick later, Sep and Dec 2026"
  - "Playtests with ~150 per-turn scripts vs ~20, Oct 2026"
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

All scripts in one phase share a time budget of 500 ms per tick, as documented for the engine. When that budget is used up, the remaining scripts are skipped. A script that throws is also skipped. In both cases, the trigger's typed effects still apply.

> **Warning**: Even when a script never runs or is skipped, the trigger's typed effects still apply. If a script decides whether something should happen, push the effect from the script (`effects.push(...)`) and leave the typed effects empty. A skipped script then does nothing instead of applying half the work.

A world with many every-turn scripts is fragile. Cutting every-turn scripts from about 150 to about 20 removed skipped work in testing. Keep gating logic out of scripts when you can:

- Put every gate that can be expressed as a typed condition into typed conditions (up to 5 per trigger) rather than script checks.
- Split a trigger per case instead of OR-ing in a script.

## Effect cap per trigger

One trigger applies at most 10 effects in a turn, and that cap includes effects pushed by its script. Extra effects are dropped or slip to a later tick.

- Put the most important effect first, for example the story note.
- Hand the rest to follower triggers that read leftovers from `storage`. Storage written by a script is visible to later triggers in the same turn.

| Issue | Result | Fix |
| --- | --- | --- |
| Bare top-level `return` | "Illegal return statement"; script never runs, Studio shows no error, typed effects still apply | Wrap in `(function () { ... })();`; compile-check at top level with Node's `vm.Script` |
| Phase budget (500 ms per tick) used up | Remaining scripts are skipped; typed effects still apply | Cut every-turn scripts; move gates to typed conditions (up to 5 per trigger) |
| Script throws | Script is skipped; typed effects still apply | Push effects with `effects.push(...)`; leave typed effects empty |
| Over 10 effects in a turn | Extra effects are dropped or slip to a later tick | Put the most important effect first; pass leftovers via `storage` |

## Summary

- Wrap every script in `(function () { ... })();` and compile-check at the top level (for example with Node's `vm.Script`), not `new Function(...)`.
- Push conditional effects with `effects.push(...)` and leave typed effects empty so a skipped script does nothing instead of applying half the work.
- Keep every-turn scripts low to avoid skipped work under the 500 ms per tick phase budget; use typed conditions (up to 5 per trigger) and split triggers per case instead of OR-ing in a script.
- Stay within 10 effects per trigger per turn by placing the most important effect first and passing leftovers to follower triggers through `storage`.
