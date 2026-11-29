import json, sys

base = 'D:/Desktop/summer_pro/GoalForge/GoalForge/extra/runs/workbuddy-newskills-20261103-0015/main/DOC011/run03/attempt-01'
src = json.load(open(base + '/source/DOC011.json', encoding='utf-8'))
texts = {t['source_id']: t['text'] for t in src['turns']}
spec = json.load(open(base + '/spec-body.json', encoding='utf-8'))

bad = []
def chk(sid, q):
    t = texts.get(sid)
    if t is None:
        bad.append(('NO_SID', sid, q)); return
    c = t.count(q)
    if c != 1:
        bad.append(('COUNT%d' % c, sid, q))

for c in spec['raw_candidates']:
    for e in c['evidence']:
        chk(e['source_id'], e['quote'])
for g in spec['goals']:
    for e in g['evidence']:
        chk(e['source_id'], e['quote'])
for r in spec['decisions']['relations']:
    for e in r['evidence_quotes']:
        chk(e['source_id'], e['quote'])
for g in spec['decisions']['groups']:
    for e in g['evidence_quotes']:
        chk(e['source_id'], e['quote'])
for s in spec['ledger']['source_checks']:
    for e in s['evidence_candidates']:
        chk(e['source_id'], e['quote'])

print('bad:', len(bad))
for b in bad:
    print(b[0], b[1], repr(b[2][:80]))

# windows 4/2 over 111 turns -> 55 windows
windows = [(w[0], w[1]) for w in json.load(open(base + '/_wins.json', encoding='utf-8'))]
print('windows:', len(windows), windows[-1])

wins = [w[0] for w in windows]
p1 = [{'window_id': w, 'status': 'processed', 'reason': ''} for w in wins]

p2_processed = set()
for sid in ['DOC011:T043','DOC011:T044','DOC011:T045','DOC011:T046','DOC011:T064','DOC011:T065','DOC011:T066','DOC011:T067','DOC011:T080','DOC011:T081','DOC011:T082','DOC011:T083','DOC011:T094','DOC011:T095','DOC011:T096','DOC011:T097','DOC011:T098','DOC011:T099','DOC011:T100','DOC011:T101','DOC011:T104','DOC011:T105','DOC011:T106','DOC011:T107']:
    for wid, sids in windows:
        if sid in sids:
            p2_processed.add(wid)
p2 = []
for w in wins:
    if w in p2_processed:
        p2.append({'window_id': w, 'status': 'processed', 'reason': ''})
    else:
        p2.append({'window_id': w, 'status': 'skipped', 'reason': '定向补查只复核偏好例外、前置条件、评审与 AI 相关片段，未重读该窗口'})

spec['ledger']['passes'][0]['window_results'] = p1
spec['ledger']['passes'][1]['window_results'] = p2

json.dump(spec, open(base + '/spec.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('written spec.json; P2 processed windows:', sorted(p2_processed))
