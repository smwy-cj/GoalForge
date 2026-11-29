import json, sys, collections

base = r"D:/Desktop/summer_pro/GoalForge/GoalForge/extra/runs/workbuddy-newskills-20261103-0015/main/DOC024/run02/attempt-01"
src = json.load(open(base + "/source/DOC024.json", encoding="utf-8"))
spec = json.load(open(base + "/spec.json", encoding="utf-8"))
texts = {t["source_id"]: t["text"] for t in src["turns"]}

errors = []
def check_ev(ev, where):
    sid = ev["source_id"]; q = ev["quote"]
    if sid not in texts:
        errors.append(f"{where}: unknown source_id {sid}"); return
    t = texts[sid]
    n = t.count(q)
    if n == 0:
        errors.append(f"{where}: NOT FOUND in {sid}: {q!r}")
    elif n > 1:
        errors.append(f"{where}: AMBIGUOUS x{n} in {sid}: {q!r}")

for c in spec["raw_candidates"]:
    for ev in c["evidence"]:
        check_ev(ev, "cand " + c["candidate_id"])
for g in spec["goals"]:
    for ev in g["evidence"]:
        check_ev(ev, "goal " + g["candidate_id"])
for k in ("relations", "groups"):
    for o in spec["decisions"][k]:
        for ev in o.get("evidence_quotes", []):
            check_ev(ev, k + " " + (o.get("relation_id") or o.get("group_id")))

# id checks
gids = [g["candidate_id"] for g in spec["goals"]]
cids = [c["candidate_id"] for c in spec["raw_candidates"]]
print("goals", len(gids), "candidates", len(cids))
dup = [k for k, v in collections.Counter(gids).items() if v > 1]
if dup: errors.append("dup goal ids %s" % dup)
for o in spec["decisions"]["relations"]:
    for key in ("source_id", "target_id"):
        if o[key] not in gids: errors.append(f"relation {o['relation_id']} bad {key} {o[key]}")
for o in spec["decisions"]["groups"]:
    if o["parent_id"] not in gids: errors.append("group bad parent")
    for c in o["child_ids"]:
        if c not in gids: errors.append("group bad child " + c)
    for r in o["relation_ids"]:
        if r not in [x["relation_id"] for x in spec["decisions"]["relations"]]:
            errors.append("group bad relation " + r)
for q in spec["decisions"]["questions"]:
    if q["target_type"] != "model" and q["target_id"] not in gids + [x["group_id"] for x in spec["decisions"]["groups"]]:
        errors.append("question bad target " + q["target_id"])
# entries coverage
entry_ids = [e["candidate_id"] for e in spec["ledger"]["entries"]]
missing = [c for c in cids if c not in entry_ids]
extra = [e for e in entry_ids if e not in cids]
if missing: errors.append("entries missing %s" % missing)
if extra: errors.append("entries extra %s" % extra)
if len(entry_ids) != len(set(entry_ids)): errors.append("dup entries")
# every goal has a source candidate
mapped = set()
for e in spec["ledger"]["entries"]:
    mapped.update(e["final_goal_ids"])
for g in gids:
    if g not in mapped: errors.append("goal without candidate " + g)
for e in spec["ledger"]["entries"]:
    for g in e["final_goal_ids"]:
        if g not in gids: errors.append("entry bad goal " + g)
# judgment labels
for g in spec["goals"]:
    j = g["judgment"]
    if j["label"] in ("direct", "inferred") and j["unsupported_parts"]:
        errors.append("goal %s label %s with unsupported" % (g["candidate_id"], j["label"]))
    if not j["rationale"]:
        errors.append("goal %s empty rationale" % g["candidate_id"])

print("windows in ledger P1:", len(spec["ledger"]["passes"][0]["window_results"]))
print("ERRORS:", len(errors))
for e in errors: print(" -", e)
