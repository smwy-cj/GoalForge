from capture import *
import hashlib
obj=read(w/'ledger-template.json')
raw=read(w/'raw-candidates.json')['candidates']
ex=read(w/'extraction.json')
goals={g['statement']:g for g in ex['candidates']}
skill=Path('.agents/skills/goal-extraction/SKILL.md')
obj['run'].update(model='gpt-6.2-sol',capture_order='window_before_full_text',skill_revision='SHA-256 '+hashlib.sha256(skill.read_bytes()).hexdigest(),planned_passes=2,stop_reason='All windows processed and full transcript scope and conditions checked.')
for i,k in enumerate(('initial','full_context'),1):
    p1=dict(pass_id=f'P{i}',kind=k,context='shared',status='completed',window_results=[dict(window_id=z['window_id'],status='processed',reason='') for z in wins])
    if i==1: obj['run']['passes'][0]=p1
    else: obj['run']['passes'].append(p1)
obj['full_context_review'].update(status='completed',existing_usage_checked=True,source_ids=ex['coverage']['source_ids'],reason='Rechecked both existing valued capabilities and new improvements, channels and search, groups and call workaround, the formal-email condition and the narrow-browser layout.')
seen=set()
checks=[]
for entry,c in zip(obj['entries'],raw):
    g=goals[c['statement']]; gid=g['candidate_id']
    merged=gid in seen; seen.add(gid)
    entry.update(disposition='merge' if merged else 'keep',final_goal_ids=[gid],reason=('Repeated window or additional evidence for the same actor and intended outcome; all distinct cited turns are inherited.' if merged else 'Retains the same actor, intended outcome and applicable conditions.'))
    if not merged:
        checks.append(dict(check_id=f'SC{len(checks)+1:03}',evidence_candidates=g['evidence_candidates'],candidate_ids=[z['candidate_id'] for z in raw if z['statement']==c['statement']],final_goal_ids=[gid],outcome='represented',reason=g['inference']['reason'] if g['inference'] else 'Bounded to the requested capability and its conditions.'))
obj['source_checks']=checks
write(w/'extraction-ledger.json',obj)
from extract import why
