"""Measure every limit the official Voyage validator enforces, on prod, beta and alpha.

Each probe starts from the branch's blank world plus the starter records (sources/<branch>/examples/starter.json) and
grows ONE thing: the characters in a text field, the number of records of a type, the items in a list, the characters
in a whole section, or a number. Every size is checked with POST /validate at the draft and at the publish stage:
  1. one call at a high ceiling (200,000 characters, 5,000 records, 1,000 list items, 4,000,000 section characters,
     2^40 for numbers). No limit error there is recorded as "no limit found up to N".
  2. The error message usually says how far over the limit the document is ("... by 1,234 characters"), so the next
     two calls check exactly at the limit (must pass) and one past it (must fail).
  3. When the message gives no number, or that check disagrees, a bisection between the last passing size and the
     first failing size finds the threshold.
Only errors that name a limit count ("game-state.limit.*", or a message about a limit, "at most", "exceeds" and the
like); other errors a big probe causes (a missing owner, a reference) are not limits and are ignored.

Read-only: POST /validate only. Nothing is saved, created or published. Answers to identical requests are cached for
the day in the git-ignored local folder (limits_cache/), so a rerun the same day resumes where it stopped.

Output: data/limits/<branch>.json
  {"branch", "probed", "validate_requests", "limits": [{"key", "what", "draft", "publish", "error_code", "message", "source", ...}],
   "orphan_area": {...}}
  draft / publish hold the limit the validator states (or the measured threshold when it states none), or the text
  "no limit found up to N".
Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/probe_limits.py [branch ...] [--only text,records,...]
       python -X utf8 tools/probe_limits.py --due 7     (prints "due" when a branch file is missing or 7+ days old)
Groups: text, world, records, sections, lists, numbers, orphan.
"""
import copy
import hashlib
import json
import math
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_sources import BRANCHES, ROOT, call, write  # noqa: E402
from build_feature_examples import document  # noqa: E402
from wiki_common import NAMED_MOVES  # noqa: E402

TODAY = time.strftime("%Y-%m-%d", time.gmtime())
SOURCE = "validator probe " + TODAY
DELAY = 0.25          # seconds a worker waits after each network call
WORKERS = int(os.environ.get("LIMITS_WORKERS", "3"))   # probes run side by side per branch
TEXT_CEILING = 200000
RECORD_CEILING = 5000
LIST_CEILING = 1000
SECTION_CEILING = 4000000
NUMBER_CEILING = 2 ** 53          # one past the largest "safe" whole number
SAFE_MAX = 2 ** 53 - 1
STAGES = ("draft", "publish")
GROUPS = ("text", "world", "records", "sections", "lists", "numbers", "orphan")

PRIMARY = ("Realm", "Region", "Location", "Area", "Faction", "NPC", "WorldLore", "ItemDefinition", "TriggerDefinition",
           "WorldVoice", "NPCType", "Ability", "Trait", "TraitCategory", "PremadeCharacter", "GameMode", "Quest",
           "StoryStart", "Resource", "Skill")
# Objects whose keys are names the creator chooses: probe one key and generalize the rest to "*".
MAPS = (("itemSettings", "tiers"), ("authorSeeds",), ("characterArchetypes",), ("locationArchetypes",),
        ("regionArchetypes",), ("encounterElements",), ("nameFilterSettings",), ("gameplayMusicSettings", "tracks"),
        ("aiInstructions", "*"), ("combatSettings", "tierXPRewards"), ("skillSettings", "skillXPRewards"),
        ("skillSettings", "skillTypeDifficultyBonus"), ("endGame",), ("NPC", "portraits"), ("Location", "areas"))
LIMIT_RE = re.compile(r"limit|at most|at least|exceed|too long|too many|too large|maximum|minimum|more than|"
                      r"between -?\d|within -?\d|must be (?:<|>|less|greater|positive|non-?negative)", re.I)
NOT_LIMIT_CODES = ("relationship-stage-gap", "relationship-stage-overlap", "relationship-stage-duplicate-name",
                   "relationship-stage-score-order")
# rules that tie one value to another (min <= max, bands without gaps) are not limits
NOT_LIMIT_MESSAGES = re.compile(r"cannot exceed maximum value|no gaps or overlaps|less than or equal to maxScore|"
                                r"is duplicated|visually distinct", re.I)


# ----------------------------------------------------------------------------------------------- validator access
class Validator:
    def __init__(self, branch, key):
        self.branch, self.url, self.key = branch, BRANCHES[branch] + "/validate", key
        self.calls = 0      # network calls made by this run
        self.requests = 0   # documents checked, including answers reused from today's cache
        self.cache_path = ROOT / "local" / "limits_cache" / ("%s-%s.jsonl" % (branch, TODAY))
        self.cache = {}
        self.lock = threading.Lock()
        if self.cache_path.exists():
            for line in self.cache_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    h, res = json.loads(line)
                    self.cache[h] = res

    def __call__(self, doc, stage):
        igs, top = doc if isinstance(doc, tuple) else (doc, None)
        world = dict(top or {}, initialGameState=igs)
        body = {"stage": stage, "world": world}
        text = json.dumps(body, separators=(",", ":"), sort_keys=True)
        h = hashlib.sha256((self.branch + "|" + text).encode()).hexdigest()
        with self.lock:
            self.requests += 1
            if h in self.cache:
                return self.cache[h]
        for attempt in range(6):
            raw = call(self.url, self.key, body)
            with self.lock:
                self.calls += 1
            time.sleep(DELAY)
            try:
                res = json.loads(raw)
            except ValueError:
                res = {"error": raw[:300].decode("utf-8", "replace")}
            data = res.get("data", res) if isinstance(res, dict) else {}
            if isinstance(data, dict) and "valid" in data:
                break
            err = res.get("error") if isinstance(res, dict) else None
            text = json.dumps(res)[:300]
            if "rate" in text.lower() or "429" in text:
                time.sleep(30 * (attempt + 1))
                continue
            if isinstance(err, dict) and err.get("code"):
                # the request itself was refused (for example a layout the validator cannot read): keep it as the answer
                data = {"valid": False, "errors": [{"code": "request." + str(err.get("code")),
                                                    "message": err.get("message", ""), "path": None}]}
                break
            raise RuntimeError("validate failed (%s %s): %s" % (self.branch, stage, text))
        else:
            raise RuntimeError("validate kept failing (%s %s)" % (self.branch, stage))
        out = {"valid": data.get("valid"),
               "errors": [slim(e) for e in data.get("errors") or []],
               "warnings": [slim(e) for e in (data.get("warnings") or [])[:20]]}
        with self.lock:
            self.cache[h] = out
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            with self.cache_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps([h, out]) + "\n")
        return out


def slim(e):
    return {"code": e.get("code"), "message": str(e.get("message", ""))[:1500], "path": e.get("path")}


def is_limit(e):
    code = e.get("code") or ""
    if any(code.endswith(x) for x in NOT_LIMIT_CODES) or NOT_LIMIT_MESSAGES.search(e.get("message", "")):
        return False
    return code.startswith("game-state.limit.") or bool(LIMIT_RE.search(e.get("message", "")))


def num(s):
    return int(s.replace(",", ""))


N = r"(-?\d[\d,]*)"


def over_by(message):
    m = re.search(r"\bby ([\d,]+)\b", message)
    return num(m.group(1)) if m else None


def stated_limit(message):
    for pat in (r"limit of " + N, r"the " + N + r" character limit", r"at most " + N, r"more than " + N,
                r"cannot exceed " + N, r"between -?[\d,]+ and " + N, r"within -?[\d,]+ to " + N,
                r"maximum(?: of| is)? " + N, r"up to " + N):
        m = re.search(pat, message)
        if m:
            return num(m.group(1))
    return None


def stated_min(message):
    for pat in (r"at least " + N, r"between " + N + r" and", r"within " + N + r" to", r"minimum(?: of| is)? " + N):
        m = re.search(pat, message)
        if m:
            return num(m.group(1))
    return None


def norm_path(path):
    """$.a["Some key"][0] -> $.a.Some key[0] (the validator quotes keys that are not plain words)."""
    return re.sub(r'\["([^"]*)"\]', lambda m: "." + m.group(1), str(path or ""))


def specificity(e, want):
    """Higher for an error whose path is the probed path, then a parent of it, then anything else."""
    path = norm_path(e.get("path"))
    for i, w in enumerate(want):
        if path == w:
            return 100 - i
    for i, w in enumerate(want):
        if w.startswith(path + ".") or w.startswith(path + "["):
            return 50 + len(path) / 1000.0
    return 0


def selector(want=(), codes=None, any_error=False):
    """any_error (numbers): every error on the probed value or its parent counts, not only limit wording."""
    def ok(e):
        if codes is not None and e.get("code") not in codes:
            return False
        if any_error:
            code = e.get("code") or ""
            return ((specificity(e, want) >= 50 and not any(code.endswith(x) for x in NOT_LIMIT_CODES)
                     and not NOT_LIMIT_MESSAGES.search(e.get("message", ""))) or is_limit(e))
        return is_limit(e)

    def pick(res):
        errs = [e for e in res["errors"] if ok(e)]
        if not errs:
            return None
        return max(errs, key=lambda e: specificity(e, want))
    return pick


# ----------------------------------------------------------------------------------------------- search primitives
def find_max(v, stage, make, ceiling, start, pick):
    """Largest n in [start, ceiling] that passes. make(n) -> document. pick(result) -> limit error or None."""
    def hit(n):
        return pick(v(make(n), stage))
    e_top = hit(ceiling)
    if not e_top:
        return {"found": False, "up_to": ceiling}
    over = over_by(e_top["message"])
    cands = []
    if over is not None and start <= ceiling - over < ceiling:
        cands.append(ceiling - over)
    lim = stated_limit(e_top["message"])
    if lim is not None and start <= lim < ceiling and lim not in cands:
        cands.append(lim)
    if ceiling == NUMBER_CEILING and SAFE_MAX not in cands:
        cands.append(SAFE_MAX)
    for cand in cands:
        if not hit(cand):
            e_next = hit(cand + 1)
            if e_next:
                return {"found": True, "n": cand, "error": e_next, "method": "message, checked at the limit and one past it"}
    e_start = hit(start)
    if e_start:
        return {"found": True, "n": None, "error": e_start, "below_start": start, "method": "fails already at the start size"}
    lo, hi, e_hi = start, ceiling, e_top
    while hi - lo > 1:
        mid = (lo + hi) // 2
        e = hit(mid)
        if e:
            hi, e_hi = mid, e
        else:
            lo = mid
    return {"found": True, "n": lo, "error": e_hi, "method": "bisection"}


def find_min(v, stage, make, floor, start, pick):
    """Smallest n in [floor, start] that passes (start passes)."""
    e_low = pick(v(make(floor), stage))
    if not e_low:
        return {"found": False, "down_to": floor}
    cands = [stated_min(e_low["message"]), 0, 1, -SAFE_MAX if floor == -NUMBER_CEILING else None]
    for m in [c for i, c in enumerate(cands) if c is not None and c not in cands[:i]]:
        if floor < m <= start and not pick(v(make(m), stage)):
            e = pick(v(make(m - 1), stage))
            if e:
                return {"found": True, "n": m, "error": e, "method": "message, checked at the limit and one past it"}
    lo, hi, e_lo = floor, start, e_low
    if pick(v(make(start), stage)):
        return {"found": True, "n": None, "error": e_lo, "method": "fails already at the start size"}
    while hi - lo > 1:
        mid = (lo + hi) // 2
        e = pick(v(make(mid), stage))
        if e:
            lo, e_lo = mid, e
        else:
            hi = mid
    return {"found": True, "n": hi, "error": e_lo, "method": "bisection"}


# ----------------------------------------------------------------------------------------------- documents
class Base:
    def __init__(self, branch):
        self.branch = branch
        self.doc = document(branch, {})
        self.alpha = "Name" in self.doc["entities"]["realm001"]["components"]
        starter = json.loads((ROOT / "sources" / branch / "examples" / "starter.json").read_text(encoding="utf-8"))
        self.named = set(starter.get("named_components") or [])  # types kept in Name / Description (Voyage 2.67)

    def field(self, eid, parts):
        """parts ([Type, field, ...]) as this branch stores it: a field NAMED_MOVES moved out of a type the starter
        keeps in Name / Description becomes [Component, field, ...] (WorldLore.text -> Description.text)."""
        parts = list(parts)
        role = parts[0]
        body = ((self.doc["entities"].get(eid) or {}).get("components") or {}).get(role) or {}
        for old, comp, new in NAMED_MOVES.get(role, ()):
            if role in self.named and len(parts) >= 2 and parts[1] == old and old not in body:
                return [comp, new] + parts[2:]
        return parts

    def igs(self):
        return copy.deepcopy(self.doc)

    def primary(self, ent):
        for c in ent["components"]:
            if c in PRIMARY:
                return c
        return next(iter(ent["components"]), "?")


def entity_key(primary, comp, parts):
    head = [primary] if comp == primary else [primary, comp]
    return ".".join(head + gen_parts(parts, (primary,)))


def gen_parts(parts, prefix=()):
    """Generalize list indexes to [] and creator-chosen map keys to *."""
    out, trail = [], list(prefix)
    for p in parts:
        if isinstance(p, int):
            if out:
                out[-1] += "[]"
            trail.append("[]")
            continue
        star = any(len(m) == len(trail) and all(a == "*" or a == b for a, b in zip(m, trail)) for m in MAPS)
        out.append("*" if star else p)
        trail.append("*" if star else p)
    return out


def leaves(node, parts=(), kinds=(str,)):
    """(parts, value) for every leaf of the given kinds; only the first item of a list and the first key of a map."""
    if isinstance(node, dict):
        seen = set()
        for k, v in node.items():
            g = tuple(gen_parts(list(parts) + [k]))
            if g in seen:
                continue
            seen.add(g)
            yield from leaves(v, parts + (k,), kinds)
    elif isinstance(node, list):
        if node:
            yield from leaves(node[0], parts + (0,), kinds)
    elif isinstance(node, kinds) and not isinstance(node, bool):
        yield parts, node


def get_in(node, parts):
    for p in parts:
        node = node[p]
    return node


def set_in(node, parts, value):
    for p in parts[:-1]:  # a missing component (StartingItems when the starter's list was empty) is created
        node = node.setdefault(p, {}) if isinstance(node, dict) and isinstance(p, str) else node[p]
    node[parts[-1]] = value


def json_path(parts):
    out = "$"
    for p in parts:
        out += "[%d]" % p if isinstance(p, int) else "." + str(p)
    return out


def generic_key(path, doc):
    """Validator error path -> generalized key (entity ids become their record type)."""
    path = norm_path(path)
    if not path or path == "$":
        return "(whole world)"
    toks = re.findall(r"\.([^.\[]+)|\[(\d+)\]", path)
    parts = [int(b) if b else a for a, b in toks]
    if len(parts) >= 2 and parts[0] == "entities":
        ent = doc["entities"].get(parts[1])
        prim = None
        if ent:
            prim = next((c for c in ent["components"] if c in PRIMARY), None)
        if len(parts) >= 4 and parts[2] == "components":
            return entity_key(prim or parts[3], parts[3], parts[4:])
        return "entities"
    return ".".join(gen_parts(parts))


# ----------------------------------------------------------------------------------------------- probes
class Probe:
    """One thing to grow. make(stage, n) -> document. value(n) -> the measured quantity (for the record)."""
    def __init__(self, key, what, group, make, ceiling, start=0, want=(), value=None, unit="characters",
                 floor=None, codes=None, numeric=False):
        self.key, self.what, self.group, self.make = key, what, group, make
        self.ceiling, self.start, self.want = ceiling, start, want
        self.value = value or (lambda n: n)
        self.unit, self.floor, self.codes, self.numeric = unit, floor, codes, numeric


def text_probes(b):
    out = []
    base = b.doc
    seen = set()
    order = sorted(base["entities"].items(), key=lambda kv: (kv[0] not in STARTER_IDS.get(b.branch, ()), kv[0]))
    for eid, ent in order:
        prim = b.primary(ent)
        for comp, body in ent["components"].items():
            for parts, val in leaves(body):
                key = entity_key(prim, comp, list(parts))
                if key in seen:
                    continue
                seen.add(key)
                full = ["entities", eid, "components", comp] + list(parts)
                out.append(text_probe(b, key, full, "Characters in " + key))
    for top, body in base.items():
        if top in ("entities", "heroesVersion", "compatibilityRevision"):
            continue
        if isinstance(body, str):
            out.append(text_probe(b, top, [top], "Characters in " + top))
            continue
        for parts, val in leaves(body, (top,)):
            key = ".".join(gen_parts(list(parts)))
            if key in seen:
                continue
            seen.add(key)
            out.append(text_probe(b, key, list(parts), "Characters in " + key))
    return out


def text_probe(b, key, parts, what):
    def make(stage, n):
        d = b.igs()
        set_in(d, parts, "a" * n)
        return d
    return Probe(key, what, "text", make, TEXT_CEILING, start=1, want=(json_path(parts),))


def world_probes(b):
    """Top-level world fields sent with POST /validate next to initialGameState."""
    out = []
    for field in ("title", "description", "advancedDescription", "creationNotes", "worldNotes"):
        def make(stage, n, field=field):
            return (b.igs(), {field: "a" * n})
        out.append(Probe("world." + field, "Characters in the world's " + field, "world", make, TEXT_CEILING, start=1))

    def tags(stage, n):
        return (b.igs(), {"tags": ["tag%d" % i for i in range(n)]})
    out.append(Probe("world.tags", "Number of world tags", "world", tags, LIST_CEILING, unit="tags"))

    def tag_len(stage, n):
        return (b.igs(), {"tags": ["a" * n]})
    out.append(Probe("world.tags[]", "Characters in one world tag", "world", tag_len, TEXT_CEILING, start=1))
    return out


STARTER_IDS = {}


def new_id(prefix, i):
    return (prefix + "%08d" % i)[-8:] if len(prefix) >= 8 else prefix + str(i).rjust(8 - len(prefix), "0")


def rename(comps, i, alpha):
    if "Name" in comps:
        comps["Name"]["name"] = comps["Name"]["name"][:40] + " %d" % i
    for c in comps.values():
        if isinstance(c, dict) and isinstance(c.get("name"), str):
            c["name"] = c["name"][:40] + " %d" % i
        if isinstance(c, dict) and isinstance(c.get("label"), str):
            c["label"] = c["label"][:40] + " %d" % i


# record templates: (key, template entity id, extra changes)
RECORD_TYPES = [
    ("Realm", "realm001"), ("Region", "regn0001"), ("Location", "loc00001"), ("Area", "area0001"),
    ("Faction", "fact0001"), ("NPC", "npc00001"), ("WorldLore", "lore0001"), ("ItemDefinition", "item0001"),
    ("TriggerDefinition (semantic)", "trig0001"), ("TriggerDefinition (mechanical)", "trig0001"),
    ("WorldVoice", "voic0001"), ("NPCType", "ntyp0001"), ("Ability", "abil0001"), ("Trait", "trat0001"),
    ("TraitCategory", "tcat0001"), ("PremadeCharacter", "prem0001"), ("GameMode", "mode0001"), ("Quest", "ques0001"),
    ("StoryStart", "strt0001"), ("Resource", "health"), ("Skill", "acrobatics"),
]
PREFIX = {"Realm": "zr", "Region": "zg", "Location": "zl", "Area": "za", "Faction": "zf", "NPC": "zn", "WorldLore": "zo",
          "ItemDefinition": "zi", "TriggerDefinition (semantic)": "zs", "TriggerDefinition (mechanical)": "zm",
          "WorldVoice": "zv", "NPCType": "zt", "Ability": "zb", "Trait": "zx", "TraitCategory": "zc",
          "PremadeCharacter": "zp", "GameMode": "zd", "Quest": "zq", "StoryStart": "zy", "Resource": "zu", "Skill": "zk"}
MECH_CONDITION = {"type": "game-tick", "operator": "greaterThan", "value": 10}


def clone(b, d, kind, i, pad_field=None, pad=0):
    """Add the i-th copy of a record type to document d; returns its id."""
    tid = dict(RECORD_TYPES)[kind]
    ent = copy.deepcopy(b.doc["entities"][tid])
    rid = new_id(PREFIX[kind], i)
    ent["id"] = rid
    comps = ent["components"]
    comps.pop("Order", None)
    rename(comps, i, b.alpha)
    if kind.startswith("Location"):
        if "Transform" in comps:  # alpha: the location keeps its own area list through parentId on areas
            comps["Location"].pop("entryAreaId", None)
        else:
            comps["Location"]["areas"] = {}
    if kind == "Area":
        if "PlacePaths" in comps:
            comps["PlacePaths"]["placeIds"] = []
        else:
            comps["Area"]["paths"] = []
            d["entities"]["loc00001"]["components"]["Location"]["areas"][rid] = True
    if kind == "TriggerDefinition (mechanical)":
        comps["TriggerDefinition"]["conditions"] = [dict(MECH_CONDITION)]
        comps["TriggerDefinition"]["effects"] = []
    if kind == "Resource":
        comps["Resource"]["isHealth"] = False
    if kind == "StoryStart":
        comps["StoryStart"]["isDefault"] = False
    if pad_field:
        set_in(comps, pad_field, "a" * pad)
    d["entities"][rid] = ent
    return rid


def count_of(b, kind):
    prim = kind.split(" ")[0]
    n = sum(1 for e in b.doc["entities"].values() if b.primary(e) == prim)
    if prim == "TriggerDefinition":
        mech = sum(1 for e in b.doc["entities"].values() if b.primary(e) == prim and all(
            c.get("type") == "game-tick" for c in e["components"][prim].get("conditions", [])))
        return mech if "mechanical" in kind else n - mech
    return n


def record_probes(b):
    out = []
    for kind, _ in RECORD_TYPES:
        have = count_of(b, kind)

        def make(stage, n, kind=kind):
            d = b.igs()
            for i in range(n):
                clone(b, d, kind, i)
            return d
        out.append(Probe(kind + " records", "Number of %s records in a world" % kind, "records", make,
                         RECORD_CEILING, value=lambda n, have=have: n + have, unit="records"))
    return out


# section padding: record kind -> field path inside components (prod/beta, alpha)
SECTION_FIELDS = {
    "Realm": (("Realm", "basicInfo"), ("Description", "text")),
    "Region": (("Region", "basicInfo"), ("Description", "text")),
    "Location": (("Location", "basicInfo"), ("Description", "text")),
    "Area": (("Area", "description"), ("Description", "text")),
    "Faction": (("Faction", "basicInfo"), ("Description", "text")),
    "NPC": (("NPC", "basicInfo"), ("NPC", "basicInfo")),
    "WorldLore": (("WorldLore", "text"), ("WorldLore", "text")),
    "ItemDefinition": (("ItemDefinition", "description"), ("ItemDefinition", "description")),
    "NPCType": (("NPCType", "description"), ("NPCType", "description")),
    "Ability": (("Ability", "description"), ("Ability", "description")),
    "Trait": (("Trait", "description"), ("Trait", "description")),
    "TraitCategory": (("TraitCategory", "name"), ("TraitCategory", "name")),
    "PremadeCharacter": (("PremadeCharacter", "description"), ("PremadeCharacter", "description")),
    "Quest": (("Quest", "mainObjective"), ("Quest", "mainObjective")),
    "WorldVoice": (("WorldVoice", "voiceTag"), ("WorldVoice", "voiceTag")),
    "GameMode": (("GameMode", "instructions"), ("GameMode", "instructions")),
    "Resource": (("Resource", "usageInstructions"), ("Resource", "usageInstructions")),
    "TriggerDefinition (mechanical)": (("TriggerDefinition", "name"), ("TriggerDefinition", "name")),
}


def section_probes(b, field_limits):
    out = []
    for kind, fields in SECTION_FIELDS.items():
        prim = kind.split(" ")[0]
        field = b.field(dict(RECORD_TYPES)[kind], fields[1] if b.alpha else fields[0])
        fkey = entity_key(prim, field[0], field[1:])
        lim = field_limits.get(fkey)
        chunk = 3000 if kind != "TriggerDefinition (mechanical)" else 9000
        if lim:
            chunk = min(chunk, max(50, lim - 200))
        ceiling = min(SECTION_CEILING, chunk * RECORD_CEILING)
        k = -(-ceiling // chunk)

        def make(stage, n, kind=kind, field=field, k=k):
            d = b.igs()
            per, extra = divmod(n, k)
            for i in range(k):
                clone(b, d, kind, i, pad_field=field, pad=per + (1 if i < extra else 0))
            return d
        out.append(Probe(kind + " records, total characters",
                         "Characters in all %s records together, grown through %s" % (kind, fkey), "sections", make,
                         ceiling, start=k, value=lambda n: n))
    # aiInstructions task totals: many sections of 1,000 characters each
    for task in b.doc.get("aiInstructions", {}):
        def make(stage, n, task=task):
            d = b.igs()
            k = max(1, -(-TEXT_CEILING // 1000))
            per, extra = divmod(n, k)
            d["aiInstructions"][task] = {"s%03d" % i: "a" * (per + (1 if i < extra else 0)) for i in range(k)}
            return d
        out.append(Probe("aiInstructions.%s (all sections)" % task,
                         "Characters in all instruction sections of the %s task together" % task, "sections", make,
                         TEXT_CEILING, start=100, want=("$.aiInstructions." + task,)))

    # the whole world: mechanical triggers (they have no section total of their own)
    def whole(stage, n):
        d = b.igs()
        chunk = 9000
        k = -(-WHOLE_CEILING[stage] // chunk)
        per, extra = divmod(n, k)
        for i in range(k):
            clone(b, d, "TriggerDefinition (mechanical)", i, pad_field=["TriggerDefinition", "name"],
                  pad=per + (1 if i < extra else 0))
        return d
    out.append(Probe("(whole world)", "Characters in the whole world configuration, grown through mechanical "
                     "triggers", "sections", whole, None, start=1, want=("$",), codes=("game-state.limit.total-size",)))
    return out


WHOLE_CEILING = {"draft": 20000000, "publish": 14000000}


# list probes ---------------------------------------------------------------------------------------------------
def list_probes(b):
    out = []

    def settings_list(key, parts, item, what, unit="items", start=None):
        def make(stage, n):
            d = b.igs()
            orig = get_in(d, parts)
            if isinstance(orig, dict):
                ks = list(orig)
                new = {k: orig[k] for k in ks[:n]}
                i = 0
                while len(new) < n:
                    k2, v2 = item(i, d)
                    new[k2] = v2
                    i += 1
            else:
                new = list(orig[:n])
                i = 0
                while len(new) < n:
                    new.append(item(i, d))
                    i += 1
            set_in(d, parts, new)
            return d
        cur = len(get_in(b.doc, parts))
        out.append(Probe(key, what, "lists", make, LIST_CEILING, start=cur if start is None else start, unit=unit,
                         floor=0, want=(json_path(parts),)))

    s = b.doc
    settings_list("attributeSettings.attributeNames", ["attributeSettings", "attributeNames"],
                  lambda i, d: "attr%d" % i, "Number of attribute names", "names")
    settings_list("combatSettings.damageTypes", ["combatSettings", "damageTypes"], lambda i, d: "dmg%d" % i,
                  "Number of damage types", "types")
    settings_list("itemSettings.itemCategories", ["itemSettings", "itemCategories"], lambda i, d: "Cat%d" % i,
                  "Number of item categories", "categories")
    settings_list("itemSettings.itemSlots", ["itemSettings", "itemSlots"],
                  lambda i, d: {"slot": "slot%d" % i, "category": "Armor", "quantity": 1}, "Number of item slots",
                  "slots")
    settings_list("tipSettings.tips", ["tipSettings", "tips"], lambda i, d: "Tip number %d." % i, "Number of tips",
                  "tips")
    settings_list("randomNames.male", ["randomNames", "male"], lambda i, d: "Name%d" % i,
                  "Number of names in one random-name list", "names")
    settings_list("progressionSettings.milestoneTitles", ["progressionSettings", "milestoneTitles"],
                  lambda i, d: {"levelGranted": 1000 + i, "title": "Title %d" % i}, "Number of milestone titles",
                  "titles")
    for m in ("authorSeeds", "characterArchetypes", "locationArchetypes", "regionArchetypes", "encounterElements"):
        settings_list(m, [m], lambda i, d: ("Key %d" % i, "- a short entry"), "Number of entries in " + m, "entries")
    settings_list("nameFilterSettings", ["nameFilterSettings"],
                  lambda i, d: ("Name%d" % i, {"replacements": ["Alt%d" % i]}), "Number of filtered names", "names")
    first = next(iter(s["nameFilterSettings"]))
    settings_list("nameFilterSettings.*.replacements", ["nameFilterSettings", first, "replacements"],
                  lambda i, d: "Repl%d" % i, "Number of replacements for one filtered name", "names")
    tracks = s["gameplayMusicSettings"]["tracks"]
    t0 = next(k for k, t in tracks.items() if "matchTags" in t)
    settings_list("gameplayMusicSettings.tracks", ["gameplayMusicSettings", "tracks"],
                  lambda i, d: ("Track%d" % i, copy.deepcopy(tracks[t0])), "Number of music tracks", "tracks")
    settings_list("gameplayMusicSettings.tracks.*.variants", ["gameplayMusicSettings", "tracks", t0, "variants"],
                  lambda i, d: copy.deepcopy(tracks[t0]["variants"][0]), "Number of variants in one music track",
                  "variants")
    settings_list("gameplayMusicSettings.tracks.*.matchTags", ["gameplayMusicSettings", "tracks", t0, "matchTags"],
                  lambda i, d: "tag%d" % i, "Number of match tags on one music track", "tags")

    # structured lists whose items must tile a score range
    def success(stage, n):
        d = b.igs()
        # tier i covers the single score i-1000; the first and last tiers are open-ended
        tiers = [{"id": "tier-%d" % i, "name": "Tier %d" % i, "minScore": None if i == 0 else i - 1000,
                  "maxScore": None if i == n - 1 else i - 1000, "imageUrl": "", "prompt": "[Note: tier %d]" % i}
                 for i in range(n)]
        d["successLevelSettings"] = {"firstSuccessfulTierId": tiers[n // 2]["id"] if tiers else "none", "tiers": tiers}
        return d
    out.append(Probe("successLevelSettings.tiers", "Number of success tiers", "lists", success, LIST_CEILING,
                     start=7, unit="tiers", floor=0, want=("$.successLevelSettings",)))

    def stages(stage, n):
        d = b.igs()
        n2 = max(n, 0)
        bounds = [round(-100 + 201 * i / n2) for i in range(n2 + 1)] if n2 else []
        d["relationshipStages"] = [{"name": "Stage %d" % i, "minScore": bounds[i], "maxScore": bounds[i + 1] - 1}
                                   for i in range(n2)]
        return d
    out.append(Probe("relationshipStages", "Number of relationship stages", "lists", stages, 201, start=11,
                     unit="stages", floor=0, want=("$.relationshipStages",)))

    tier0 = next(iter(s["itemSettings"]["tiers"].values()))

    def item_tiers(stage, n):
        d = b.igs()
        d["itemSettings"]["tiers"] = {"tier%d" % i: dict(copy.deepcopy(tier0), displayName="Tier %d" % i,
                                                           color="#%06x" % ((i * 2654435761) % 0xFFFFFF))
                                      for i in range(n)}
        return d
    out.append(Probe("itemSettings.tiers", "Number of item tiers", "lists", item_tiers, LIST_CEILING, start=4,
                     unit="tiers", floor=0, want=("$.itemSettings.tiers",)))

    def ability_tiers(stage, n):
        d = b.igs()
        d["combatSettings"]["abilityTiers"] = [{"id": "t%d" % i, "name": "Tier %d" % i, "cooldown": 3, "bonus": 2}
                                               for i in range(n)]
        if n:
            d["combatSettings"]["defaultTierId"] = "t0"
        return d
    out.append(Probe("combatSettings.abilityTiers", "Number of ability tiers", "lists", ability_tiers, LIST_CEILING,
                     start=2, unit="tiers", floor=0, want=("$.combatSettings.abilityTiers", "$.combatSettings")))

    # lists inside records; referenced records are added as needed
    def rec_list(key, what, eid, parts, kind=None, item=None, unit="items", start=1, as_map=False):
        parts = b.field(eid, parts)

        def make(stage, n):
            d = b.igs()
            vals = []
            for i in range(n):
                if kind:
                    rid = clone(b, d, kind, i)
                    vals.append(item(rid) if item else rid)
                else:
                    vals.append(item(i))
            if as_map:
                vals = dict(vals)
            set_in(d["entities"][eid]["components"], parts, vals)
            return d
        out.append(Probe(key, what, "lists", make, LIST_CEILING, start=start, unit=unit, floor=0,
                         want=(json_path(["entities", eid, "components"] + parts),)))

    rec_list("NPC.portraits", "Number of named portraits on one NPC", "npc00001", ["NPC", "portraits"],
             item=lambda i: ("Look %d" % i, "https://images.aidungeon.com/user_content/look%d.png" % i), as_map=True,
             unit="portraits", start=0)
    rec_list("TriggerDefinition.conditions", "Conditions in one trigger", "trig0001",
             ["TriggerDefinition", "conditions"], item=lambda i: dict(MECH_CONDITION, value=i), unit="conditions")
    rec_list("TriggerDefinition.effects", "Effects in one trigger", "trig0001", ["TriggerDefinition", "effects"],
             item=lambda i: {"type": "write-number", "key": "k%d" % i, "operator": "set", "value": 1},
             unit="effects", start=0)
    rec_list("PremadeCharacter.traits", "Traits on one premade character", "prem0001", ["PremadeCharacter", "traits"],
             kind="Trait", unit="traits", start=0)
    rec_list("TraitCategory.traits", "Traits in one trait category", "tcat0001", ["TraitCategory", "traits"],
             kind="Trait", unit="traits", start=0)
    rec_list("Trait.abilities", "Abilities granted by one trait", "trat0001", ["Trait", "abilities"], kind="Ability",
             unit="abilities", start=0)
    rec_list("Trait.startingItems", "Starting items on one trait", "trat0001", ["Trait", "startingItems"],
             kind="ItemDefinition", item=lambda rid: {"item": rid, "quantity": 1}, unit="items", start=0)
    rec_list("StoryStart.startingPartyNPCs", "Party NPCs in one story start", "strt0001",
             ["StoryStart", "startingPartyNPCs"], kind="NPC", unit="NPCs", start=0)
    rec_list("StoryStart.startingQuests", "Starting quests in one story start", "strt0001",
             ["StoryStart", "startingQuests"], kind="Quest", unit="quests", start=0)
    rec_list("StoryStart.startingItems", "Starting items in one story start", "strt0001",
             ["StoryStart", "startingItems"], kind="ItemDefinition", item=lambda rid: {"item": rid, "quantity": 1},
             unit="items", start=0)
    rec_list("StoryStart.locations", "Locations in one story start", "strt0001", ["StoryStart", "locations"],
             kind="Location", unit="locations", start=0)
    if not b.alpha:
        rec_list("Region.factions", "Factions listed by one region", "regn0001", ["Region", "factions"],
                 kind="Faction", unit="factions", start=0)
    if not b.alpha:
        rec_list("Area.paths", "Paths from one area", "area0001", ["Area", "paths"], kind="Area", unit="paths", start=0)
        rec_list("Location.areas", "Areas in one location", "loc00001", ["Location", "areas"], kind="Area",
                 item=lambda rid: (rid, True), as_map=True, unit="areas", start=0)

    def level_pool(stage, n):
        d = b.igs()
        d["progressionSettings"]["levelUpTraitPool"] = [clone(b, d, "Trait", i) for i in range(n)]
        return d
    out.append(Probe("progressionSettings.levelUpTraitPool", "Traits in the level-up trait pool", "lists", level_pool,
                     LIST_CEILING, start=0, unit="traits", floor=0, want=("$.progressionSettings.levelUpTraitPool",)))

    def start_items(stage, n):
        d = b.igs()
        d["itemSettings"]["startingItems"] = [{"item": clone(b, d, "ItemDefinition", i), "quantity": 1}
                                              for i in range(n)]
        return d
    out.append(Probe("itemSettings.startingItems", "Starting items in item settings", "lists", start_items,
                     LIST_CEILING, start=0, unit="items", floor=0, want=("$.itemSettings.startingItems",)))
    return out


def number_probes(b):
    out = []
    seen = set()
    order = sorted(b.doc["entities"].items(), key=lambda kv: (kv[0] not in STARTER_IDS.get(b.branch, ()), kv[0]))
    targets = []
    for eid, ent in order:
        prim = b.primary(ent)
        for comp, body in ent["components"].items():
            if comp == "Order":
                continue
            for parts, val in leaves(body, (), (int, float)):
                key = entity_key(prim, comp, list(parts))
                if key not in seen:
                    seen.add(key)
                    targets.append((key, ["entities", eid, "components", comp] + list(parts), val))
    for top, body in b.doc.items():
        if top in ("entities", "heroesVersion", "compatibilityRevision") or not isinstance(body, (dict, list)):
            continue
        for parts, val in leaves(body, (top,), (int, float)):
            key = ".".join(gen_parts(list(parts)))
            if key not in seen:
                seen.add(key)
                targets.append((key, list(parts), val))
    for key, parts, val in targets:
        def make(stage, n, parts=parts):
            d = b.igs()
            set_in(d, parts, n)
            return d
        out.append(Probe(key, "Value of " + key, "numbers", make, NUMBER_CEILING, start=val,
                         floor=-NUMBER_CEILING, unit="value", want=(json_path(parts),), numeric=True))
    return out


# ----------------------------------------------------------------------------------------------- running a probe
def run_probe(v, b, p):
    res = {}
    for stage in STAGES:
        ceiling = p.ceiling if p.ceiling is not None else WHOLE_CEILING[stage]
        pick = selector(p.want, p.codes, any_error=p.numeric)

        def mk(n, stage=stage):
            return p.make(stage, n)
        if p.numeric:
            up, down = pick(v(mk(p.start + 1), stage)), pick(v(mk(p.start - 1), stage))
            if up and down and up.get("code") == down.get("code") and up.get("message") == down.get("message"):
                res[stage] = {"max": {"found": True, "n": p.start, "error": up, "fixed": True},
                              "min": {"found": True, "n": p.start, "error": down, "fixed": True}}
                print("  %-7s %-60s fixed value %s" % (stage, p.key[:60], p.start), flush=True)
                continue
        top = find_max(v, stage, mk, ceiling, p.start, pick)
        if not top.get("found") and p.group in ("text", "world"):
            # a value the validator refuses for another reason (a fixed choice, a link, an id) is not free text
            other = [e for e in v(mk(ceiling), stage)["errors"] if not is_limit(e)]
            if other:
                top["not_free_text"] = {"code": other[0].get("code"), "message": other[0].get("message", "")[:300]}
        if p.numeric and top.get("found") and top.get("n") is not None:
            top = refine_fraction(v, stage, mk, top, pick, up=True)
        low = None
        if p.floor is not None:
            floor = p.floor
            low = find_min(v, stage, mk, floor, p.start, pick)
            if p.numeric and low.get("found") and low.get("n") is not None:
                low = refine_fraction(v, stage, mk, low, pick, up=False)
        if (stage == "publish" and p.group == "text" and top.get("found") and not res["draft"]["max"].get("found")
                and (stated_limit((top.get("error") or {}).get("message", "")) or 0) * 2 > ceiling):
            # the draft limit (usually 1.5 times the publish one) lies past the ceiling: look again, higher
            lim2 = stated_limit(top["error"]["message"]) * 2
            res["draft"]["max"] = find_max(v, "draft", lambda n: p.make("draft", n), lim2, p.start, pick)
            print("  %-7s %-60s max=%s (higher ceiling)" % ("draft", p.key[:60], brief(res["draft"]["max"], p)))
        res[stage] = {"max": top, "min": low}
        print("  %-7s %-60s max=%s min=%s" % (stage, p.key[:60], brief(top, p), brief(low, p)), flush=True)
    return res


def refine_fraction(v, stage, mk, r, pick, up):
    """For numbers: n passes and n+1 (or n-1) fails. Check whether a fraction past n still passes."""
    n = r["n"]
    step = 1e-6 if up else -1e-6
    if pick(v(mk(n + step), stage)):
        return r
    lo, hi = (n, n + 1) if up else (n - 1, n)
    for _ in range(12):
        mid = (lo + hi) / 2.0
        bad = pick(v(mk(mid), stage))
        if up:
            lo, hi = (lo, mid) if bad else (mid, hi)
        else:
            lo, hi = (mid, hi) if bad else (lo, mid)
    r = dict(r, n=round(lo if up else hi, 4), fractional=True)

    if (not up and r["n"] - (n - 1) < 0.001) or (up and (n + 1) - r["n"] < 0.001):
        # the bound itself is refused but anything past it passes: an exclusive bound such as "more than 0"
        r["exclusive"] = (n - 1) if not up else (n + 1)
    return r


def brief(r, p):
    if r is None:
        return "-"
    if not r.get("found"):
        return "none<=%s" % (r.get("up_to") if "up_to" in r else r.get("down_to"))
    return "%s[%s]" % (r.get("n"), (r.get("error") or {}).get("code"))


# ----------------------------------------------------------------------------------------------- rows
def fmt(n):
    return "{:,}".format(n) if isinstance(n, int) else str(n)


def stage_value(r, p, kind):
    """Return (value, error) for one stage of one side (max or min)."""
    if r is None:
        return None, None
    if not r.get("found"):
        lim = r.get("up_to") if kind == "max" else r.get("down_to")
        return "no %s found %s %s" % ("limit" if kind == "max" else "minimum", "up to" if kind == "max" else "down to",
                                       fmt(p.value(lim) if kind == "max" else lim)), None
    e = r.get("error") or {}
    if r.get("exclusive") is not None:
        return ("more than %s" if kind == "min" else "less than %s") % fmt(r["exclusive"]), e
    if r.get("n") is None:
        return "fails already at %s" % fmt(p.value(r.get("below_start", p.start))), e
    if kind == "max":
        stated = stated_limit(e.get("message", ""))
        measured = p.value(r["n"])
        return (stated if stated is not None and not p.numeric else measured), e
    return r["n"], e


def rows_for(p, res, doc):
    rows = []
    for kind in ("max", "min"):
        vals, errs, measured = {}, {}, {}
        for stage in STAGES:
            r = res[stage][kind]
            val, e = stage_value(r, p, kind)
            vals[stage], errs[stage] = val, e
            if r and r.get("found") and r.get("n") is not None:
                measured[stage] = p.value(r["n"])
        if all(v is None for v in vals.values()):
            continue
        if kind == "min" and not any(errs.values()):
            continue   # "no minimum found" is not worth a row
        if kind == "max" and not any(errs.values()) and p.group in ("numbers",):
            continue   # numbers with no bound at all: listed separately
        e = errs["publish"] or errs["draft"] or {}
        code = e.get("code")
        key = p.key
        if (e and e.get("path") and specificity(e, p.want) < 100 and p.group != "numbers"
                and norm_path(e["path"]) != "$.entities"):
            key = generic_key(e["path"], doc)
        key = KEY_BY_CODE.get(code, key)
        row = {"key": key + (" (minimum)" if kind == "min" else ""),
               "what": p.what + (" (lowest accepted)" if kind == "min" else ""),
               "draft": vals["draft"], "publish": vals["publish"], "error_code": code,
               "message": e.get("message"), "source": SOURCE, "unit": p.unit, "probe": p.key, "group": p.group}
        if errs["draft"] and errs["draft"].get("code") != code:
            row["draft_error_code"] = errs["draft"].get("code")
        if errs["draft"] and errs["draft"].get("message") != row["message"]:
            row["draft_message"] = errs["draft"].get("message")
        if measured:
            row["measured"] = measured
        rows.append(row)
    return rows


def merge(rows):
    """Probes that hit the same limit (same key and code, and no conflicting numbers) become one row."""
    groups, order = {}, []
    for r in rows:
        k = (r["key"], r["error_code"]) if r["error_code"] else (id(r),)
        if k not in groups:
            groups[k] = []
            order.append(k)
        groups[k].append(r)
    out = []
    for k in order:
        rs = groups[k]
        ints = {st: {r[st] for r in rs if isinstance(r[st], (int, float))} for st in STAGES}
        if len(rs) > 1 and any(len(x) > 1 for x in ints.values()):
            out += rs   # the same code with different numbers: keep each probe's own row
            continue
        row = dict(rs[0])
        if len(rs) > 1:
            for st in STAGES:
                if ints[st]:
                    row[st] = next(iter(ints[st]))
            best = next((r for r in rs if isinstance(r["publish"], (int, float))), rs[0])
            row["message"] = best["message"]
            dm = next((r.get("draft_message") or r["message"] for r in rs if isinstance(r["draft"], (int, float))), None)
            if dm and dm != row["message"]:
                row["draft_message"] = dm
            else:
                row.pop("draft_message", None)
            row.pop("measured", None)
            row.pop("probe", None)
            row["probes"] = sorted({r["probe"] for r in rs})
        if row["error_code"] and (len(rs) > 1 or row["key"] != row.get("probe")):
            row["what"] = describe(row)
        out.append(row)
    return out


def describe(row):
    code, msg = row["error_code"], row.get("message") or ""
    if code in WHAT:
        return WHAT[code]
    m = re.match(r"^(.*?) exceeds", msg)
    subject = re.sub(r'\s*"[^"]*"', "", m.group(1)).strip() if m else None
    if subject and "limit of" in msg:
        keep_case = subject.split()[0] in ("NPC", "AI")
        return "Number of " + (subject if keep_case else subject[0].lower() + subject[1:])
    if subject and "character limit" in msg:
        return "Characters in " + subject + " (counted as JSON)"
    return row["what"]


KEY_BY_CODE = {
    "game-state.limit.trait-category-selections": "traitCategories (maxSelections of all categories together)",
}
WHAT = {
    "game-state.limit.trait-category-selections": "Sum of maxSelections over all trait categories",
    "game-state.limit.npc": "Characters in one NPC record, counted as JSON",
    "game-state.limit.story-start": "Characters in one story start record, counted as JSON",
    "game-state.limit.trigger-size": "Characters in one trigger record, counted as JSON",
    "game-state.limit.item-tier-instructions": "Characters in one item tier's description and rarity guidance together, counted as plain characters",
    "game-state.limit.trait-text-total": "Characters in a trait's description and narrative effects together",
    "game-state.limit.game-modes": "Characters in all game modes together",
    "game-state.limit.total-size": "Characters in the whole world configuration",
}


def orphan_probe(v, b):
    out = {}
    d = b.igs()
    ent = copy.deepcopy(b.doc["entities"]["area0001"])
    ent["id"] = "orph0001"
    c = ent["components"]
    rename(c, 1, b.alpha)
    if "Transform" in c:
        c["Transform"].pop("parentId", None)
        c["PlacePaths"]["placeIds"] = []
        how = "an Area whose Transform has no parentId (no place owns it)"
    else:
        c["Area"]["paths"] = []
        how = "an Area that no Location lists in its areas"
    d["entities"]["orph0001"] = ent
    for stage in STAGES:
        r = v(d, stage)
        out[stage] = {"valid": r["valid"], "errors": r["errors"][:5], "warnings": [w for w in r["warnings"]
                                                                               if "orph0001" in str(w)][:5]}
    out["probe"] = how
    d2 = b.igs()
    d2["unassignedAreas"] = {}
    for stage in STAGES:
        r = v(d2, stage)
        out["unassignedAreas_key_" + stage] = {"valid": r["valid"], "errors": r["errors"][:3],
                                               "warnings": r["warnings"][:3]}
    print("  orphan area:", {s: (out[s]["valid"], [e["code"] for e in out[s]["errors"]]) for s in STAGES})
    return out


# ----------------------------------------------------------------------------------------------- main
def run_branch(branch, key, only):
    starter = json.loads((ROOT / "sources" / branch / "examples" / "starter.json").read_text(encoding="utf-8"))
    STARTER_IDS[branch] = tuple(starter["entities"])
    b = Base(branch)
    v = Validator(branch, key)
    for stage in STAGES:
        if not v(b.igs(), stage)["valid"]:
            raise SystemExit("%s: the starter world is not valid at %s; fix the starter first" % (branch, stage))
    out_path = ROOT / "data" / "limits" / (branch + ".json")
    old = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    rows, unbounded, not_text, fixed = [], [], [], []
    probes = []
    for group, maker in (("text", text_probes), ("world", world_probes), ("records", record_probes),
                         ("lists", list_probes), ("numbers", number_probes)):
        if group in only:
            probes += [p for p in maker(b) if p]
    field_limits = {}

    def one(ip):
        i, p = ip
        print("[%s %d/%d]" % (branch, i + 1, len(probes)), p.key, flush=True)
        return run_probe(v, b, p)
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(one, enumerate(probes)))
    for p, res in zip(probes, results):
        found = [res[s]["max"] for s in STAGES if res[s]["max"].get("found")]
        if p.group == "text" and found and found[-1].get("n") and specificity(found[-1]["error"], p.want) == 100:
            field_limits[p.key] = found[-1]["n"]
        if p.numeric and all(res[s]["max"].get("fixed") for s in STAGES):
            e = res["publish"]["max"]["error"]
            fixed.append({"key": p.key, "value": p.start, "error_code": e.get("code"), "message": e.get("message")})
            continue
        if p.group == "numbers" and not found and not any((res[s]["min"] or {}).get("found") for s in STAGES):
            unbounded.append(p.key)
            continue
        if not found and any(res[s]["max"].get("not_free_text") for s in STAGES):
            nf = next(res[s]["max"]["not_free_text"] for s in STAGES if res[s]["max"].get("not_free_text"))
            not_text.append(dict({"key": p.key}, **nf))
            continue
        rows += rows_for(p, res, b.doc)
    if "sections" in only:
        sprobes = section_probes(b, field_limits or old_field_limits(old))

        def one_section(p):
            print("[%s sections]" % branch, p.key, flush=True)
            return run_probe(v, b, p)
        with ThreadPoolExecutor(max_workers=max(1, WORKERS - 1)) as pool:
            for p, res in zip(sprobes, pool.map(one_section, sprobes)):
                rows += rows_for(p, res, b.doc)
    orphan = orphan_probe(v, b) if "orphan" in only else old.get("orphan_area")
    rows = merge(rows)
    if only != set(GROUPS):  # partial run: keep the other groups' rows from the last full file
        rows = [r for r in old.get("limits", []) if r.get("group") not in only] + rows
        if "numbers" not in only:
            unbounded = old.get("numbers_without_bounds", [])
            fixed = old.get("numbers_fixed", [])
        if "text" not in only and "world" not in only:
            not_text = old.get("not_free_text", [])
    rows.sort(key=lambda r: (GROUPS.index(r.get("group", "text")), r["key"]))
    doc = {"branch": branch, "probed": TODAY, "validate_requests": v.requests,
           "note": "Each limit was measured with POST /validate on this branch's blank world plus the starter records, "
                   "growing one thing at a time, at the draft and the publish stage. draft and publish hold the limit "
                   "the validator states (or the measured threshold when it states none); 'no limit found up to N' "
                   "means the validator accepted the largest size we sent. Nothing was saved.",
           "limits": rows,
           "numbers_without_bounds": sorted(unbounded),
           "numbers_fixed": fixed,
           "not_free_text": not_text,
           "orphan_area": orphan}
    write("data/limits/%s.json" % branch, doc)
    print("== %s: %d rows, %d validate requests (%d network calls this run)" % (branch, len(rows), v.requests, v.calls),
          flush=True)
    return v.calls


def main():
    args = sys.argv[1:]
    only = set(GROUPS)
    if "--only" in args:
        i = args.index("--only")
        only = set(args[i + 1].split(","))
        args = args[:i] + args[i + 2:]
    branches = [a for a in args if a in BRANCHES] or list(BRANCHES)
    if "--due" in args:  # weekly gate for refresh.sh: print "due" when any branch file is missing or old
        days = int(args[args.index("--due") + 1])
        for branch in branches:
            path = ROOT / "data" / "limits" / (branch + ".json")
            probed = json.loads(path.read_text(encoding="utf-8")).get("probed", "") if path.exists() else ""
            age = (time.time() - time.mktime(time.strptime(probed, "%Y-%m-%d"))) / 86400 if probed else None
            if age is None or age >= days - 0.5:
                print("due")
                break
        return 0
    key = Path(os.environ["VOYAGE_KEY_FILE"]).read_text().strip()
    # One thread per branch: each branch has its own host, and the calls stay far below the rate limit.
    results, errors = {}, {}

    def work(branch):
        try:
            results[branch] = run_branch(branch, key, only)
        except BaseException as exc:  # report, never print the key
            errors[branch] = "%s: %s" % (type(exc).__name__, str(exc)[:300])
    threads = [threading.Thread(target=work, args=(b,)) for b in branches]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("total validate calls:", sum(results.values()), results)
    for b, e in errors.items():
        print("FAILED", b, e)
    return 1 if errors else 0


def old_field_limits(old):
    out = {}
    for r in old.get("limits", []):
        if r.get("group") == "text" and isinstance(r.get("publish"), int) and r.get("measured", {}).get("publish"):
            out[r["key"]] = r["measured"]["publish"]
    return out


if __name__ == "__main__":
    sys.exit(main())
