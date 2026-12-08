title: Trigger scripts: how they run and how they fail
section: engine
branches: [prod, beta]
verified: 2026-12-05
evidence:
- "Live play logs: scripts with a bare top-level return never ran (431 of 436 scripts in one large world), Oct 2026"
- "Live play logs: a trigger that pushed 11 effects applied 10; the 11th was lost (same turn) or applied a tick later, Sep and Dec 2026"
- "Playtests with ~150 per-turn scripts vs ~20, Oct 2026"
FACTS:
- Voyage runs each trigger script at the TOP LEVEL of a sandboxed JavaScript isolate. A bare `return` outside a function is a syntax error ("Illegal return statement"). The script then never runs, Studio shows no error, and the trigger's typed effects still apply.
- Fix: wrap every script in an immediately-invoked function: `(function () { ... })();`. Compile-check scripts at top level before saving (for example with Node's `vm.Script`); testing them with `new Function(...)` hides this error.
- All scripts in one phase share a time budget (500 ms per tick, as documented for the engine). When it is used up, the remaining scripts are skipped. A script that throws is also skipped. In both cases the trigger's TYPED effects still apply.
- So if a script decides whether something should happen, push the effect from the script (`effects.push(...)`) and leave the typed effects empty. A skipped script then does nothing, instead of applying half the work.
- Put every gate that can be expressed as a typed condition into typed conditions (up to 5 per trigger) rather than script checks; split a trigger per case instead of OR-ing in a script.
- One trigger applies at most 10 effects in a turn, and that cap includes effects pushed by its script. Extra effects are dropped or slip to a later tick. Put the most important effect (for example the story note) FIRST, and hand the rest to follower triggers that read leftovers from `storage` (storage written by a script is visible to later triggers in the same turn).
- A world with many every-turn scripts is fragile: cutting every-turn scripts from about 150 to about 20 removed skipped work in testing.
