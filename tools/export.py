"""Turn a Code Lab progress dump into repo files.

Usage:
  python3 tools/export.py <dump.json> [--content ../Code-Lab/content.js]

<dump.json> is the list of documents from the Code Lab app's database
(each {"id": ..., "data": {...}}), as returned by db_list.

Writes:
  python/<module>/<task>.py and cpp/<module>/<task>.cpp for every solved task
  leetcode/<set>/<number>_<title>.py or .cpp for every solved LeetCode problem
  the progress table and the LeetCode tables inside README.md
  tools/last_export.json  (what changed, for the daily note)
Prints a JSON summary: {"changed": [...], "again": [...], "quiz": [...], "active": bool}
"changed" are new solutions. "again" are tasks solved once more on a later day, from an empty
editor: the file keeps the first solution, only its header gets the new date.
"""
import json, os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
dump_path = args[0]
content_path = os.path.join(ROOT, "..", "Code-Lab", "content.js")
if "--content" in args:
    content_path = args[args.index("--content") + 1]

raw = open(content_path, encoding="utf-8").read()
LAB = json.loads(raw[raw.index("=") + 1:].strip().rstrip(";"))
MODS = LAB["modules"]
FOLDER = {"cg1": "gym-1-functions", "cg2": "gym-2-loops-and-searching", "a1": "ml-1-data-with-python",
          "b0": "embedded-0-first-programs", "b1": "embedded-1-arrays-and-bits",
          "cg3": "gym-3-text-and-dictionaries", "cg4": "gym-4-good-code", "cg5": "gym-5-recursion-stacks-sorting",
          "cg6": "gym-6-search", "a2": "ml-2-vectors-and-matrices", "a3": "ml-3-first-model",
          "a4": "ml-4-classification", "a5": "ml-5-trees-and-forests", "a6": "ml-6-neural-network",
          "r1": "robot-1-bayes-and-kalman", "b2": "embedded-2-state-machines", "v1": "vision-1-images-and-boxes",
          "b3": "embedded-3-neural-net-on-a-chip", "l1": "language-1-language-models",
          "lc1": "1-loops-and-bits", "lc2": "2-dictionaries-and-windows", "lc3": "3-lists-trees-stacks-graphs",
          "lc4": "4-grids-sums-heaps", "lc5": "5-dynamic-programming", "lc6": "6-robots-and-registers",
          "lc7": "7-pixels-and-boxes", "lc8": "8-words-and-caches"}

def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:48]

docs = json.load(open(dump_path, encoding="utf-8"))
if isinstance(docs, dict) and "docs" in docs:
    docs = docs["docs"]
tasks, quiz, days = {}, {}, []
for d in docs:
    v = d.get("data", d)
    did = v.get("id") or d.get("id")
    if did == "meta":
        days = v.get("days", [])
    elif did == "map":
        continue  # settings of the Map page, not a task
    elif did and did.startswith("quiz-"):
        quiz[did[5:]] = v
    elif did:
        tasks[did] = v

state_path = os.path.join(ROOT, "tools", "last_export.json")
prev = json.load(open(state_path)) if os.path.exists(state_path) else {"done": [], "quiz": {}}

def by_hand(r, log):
    """How often a task was solved without looking at the solution."""
    return (0 if r.get("solFirst") else 1) + sum(1 for x in log if not x.get("sol"))

changed, rows, again, rounds, writes = [], [], [], {}, []
leet = []          # every LeetCode problem: (info, solved?, path of the file, times solved)
for m in MODS:
    folder = FOLDER.get(m["id"], m["id"])
    items = m["tasks"] + [m["project"]]
    solved = 0
    for t in items:
        r = tasks.get(t["id"], {})
        lc = t.get("lc")
        if lc:
            leet.append([lc, r.get("s") == "done", None, 0])
        if r.get("s") != "done":
            continue
        solved += 1
        code = r.get("good") or r.get("code")     # "good" is the last version that passed, "code" may be a later draft
        if t.get("kind") == "predict" or not code:
            continue
        log = tasks.get(t["id"] + "-again", {}).get("log") or []
        ext = "py" if t["lang"] == "py" else "cpp"
        lang_dir = "python" if ext == "py" else "cpp"
        name = f'{t["id"]}_{slug(t["title"])}.{ext}'
        path = os.path.join(ROOT, lang_dir, folder, name)
        if m.get("strand") == "lc":
            path = os.path.join(ROOT, "leetcode", folder, f'{lc["n"]:04d}_{slug(lc["title"])}.{ext}')
        if lc:
            leet[-1][2:] = [os.path.relpath(path, ROOT), by_hand(r, log)]
        c = "#" if ext == "py" else "//"
        meta = [f'{c} {t["title"]}  ({m["code"]}: {m["title"]})',
                f'{c} Task {t["id"]} · {("boss" if m.get("strand") == "lc" else "project") if t.get("kind") == "project" else t.get("kind", "write")} · solved {r.get("doneDay", "?")}'
                + f' · hints used: {r.get("hintsAtDone", r.get("hints", 0))}'
                + (" · looked at the solution first" if r.get("solFirst") else "")]
        if lc:
            meta.insert(1, f'{c} LeetCode {lc["n"]} ({lc["level"]}): https://leetcode.com/problems/{lc["slug"]}/')
        if log:
            how = lambda x: " (looked at the solution)" if x.get("sol") else f' ({x["hints"]} hint{"s" if x["hints"] > 1 else ""})' if x.get("hints") else ""
            meta.append(f"{c} Solved again from an empty editor: " + ", ".join(x["day"] + how(x) for x in log))
            rounds[t["id"]] = len(log)
            for x in log[prev.get("again", {}).get(t["id"], 0):]:
                again.append({"id": t["id"], "title": t["title"], "module": m["code"], "lang": t["lang"], "day": x["day"],
                              "what": "solved again from an empty editor", "first_solved": r.get("doneDay"), "hints": x.get("hints", 0),
                              "looked_at_solution": bool(x.get("sol")), "leetcode": f'{lc["n"]} ({lc["level"]})' if lc else None,
                              "file": os.path.relpath(path, ROOT)})
        body = "\n".join(meta) + "\n\n" + code.rstrip() + "\n"
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old != body:
            writes.append((path, body))
        if old is None or old.split("\n\n", 1)[-1] != body.split("\n\n", 1)[-1]:     # a new date in the header is not a new solution
            changed.append({"id": t["id"], "title": t["title"], "module": m["code"], "lang": t["lang"],
                            "kind": t.get("kind"), "day": r.get("doneDay"), "hints": r.get("hintsAtDone", r.get("hints", 0)),
                            "attempts": r.get("att", 0), "solution_first": bool(r.get("solFirst")),
                            "leetcode": f'{lc["n"]} ({lc["level"]})' if lc else None,
                            "file": os.path.relpath(path, ROOT), "new": old is None})
    q = quiz.get(m["id"], {})
    rows.append((m, solved, len(items), q.get("best")))

# predict tasks solved (no code file) still count as work for the note
predict_new = []
done_now = sorted(i for i, r in tasks.items() if r.get("s") == "done" and not i.endswith("-again"))
for i in done_now:
    if i not in prev["done"] and not any(c["id"] == i for c in changed):
        for m in MODS:
            for t in m["tasks"]:
                if t["id"] == i:
                    predict_new.append({"id": i, "title": t["title"], "module": m["code"], "kind": t.get("kind"), "day": tasks[i].get("doneDay")})
quiz_new = [{"module": mid, "best": v.get("best"), "last": v.get("last"), "wrong": len(v.get("wrong", []))}
            for mid, v in quiz.items() if prev["quiz"].get(mid) != v.get("at")]

# README progress table
total_done = sum(r[1] for r in rows); total = sum(r[2] for r in rows)
table = ["| Module | Solved | Quiz best |", "|---|---|---|"]
shown = [r for r in rows if r[1] or r[3] is not None or r[0]["id"] in LAB["route"]["stages"][0]["modules"]]
for m, s, n, qb in shown:
    table.append(f'| {m["code"]}: {m["title"]} | {s}/{n} | {"–" if qb is None else str(qb) + "%"} |')
if len(rows) > len(shown):
    table.append(f"| *{len(rows) - len(shown)} more modules on the route* | | |")
table.append(f"\n**{total_done} of {total} tasks solved** · {len(days)} active days · last update {datetime.date.today().isoformat()}")

# LeetCode: solved per level, then every solved problem with its file
count = lambda level, done: sum(1 for lc, ok, *_ in leet if lc["level"] == level and (ok or not done))
leet_table = ["| Level | Solved |", "|---|---|"] + [f"| {l} | {count(l, True)}/{count(l, False)} |" for l in ("Easy", "Medium", "Hard")]
solved_leet = sorted((x for x in leet if x[1]), key=lambda x: x[0]["n"])
if solved_leet:
    leet_table += ["", "| No. | Problem | Level | Solved on my own | Solution |", "|---|---|---|---|---|"]
    leet_table += [f'| {lc["n"]} | [{lc["title"]}](https://leetcode.com/problems/{lc["slug"]}/) | {lc["level"]} | {times}× | {f"[code]({path})" if path else "–"} |' for lc, _, path, times in solved_leet]
active = bool(changed or again or predict_new or quiz_new)
# On a day without new work nothing is written, so the repo stays clean for the next "git pull --rebase".
if active or "--readme" in args:
    for path, body in writes:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(body)
readme_path = os.path.join(ROOT, "README.md")
if active or "--readme" in args:
    readme = open(readme_path, encoding="utf-8").read()
    readme = re.sub(r"(<!-- progress:start -->\n).*?(\n<!-- progress:end -->)", lambda mm: mm.group(1) + "\n".join(table) + mm.group(2), readme, flags=re.S)
    readme = re.sub(r"(<!-- leetcode:start -->\n).*?(<!-- leetcode:end -->)", lambda mm: mm.group(1) + "\n".join(leet_table) + "\n" + mm.group(2), readme, flags=re.S)
    open(readme_path, "w", encoding="utf-8").write(readme)
    json.dump({"done": done_now, "again": rounds, "quiz": {mid: v.get("at") for mid, v in quiz.items()}}, open(state_path, "w"), indent=1)
print(json.dumps({"active": active, "changed": changed, "again": again, "predict": predict_new, "quiz": quiz_new,
                  "totals": {"solved": total_done, "of": total, "active_days": len(days)}}, indent=1))
