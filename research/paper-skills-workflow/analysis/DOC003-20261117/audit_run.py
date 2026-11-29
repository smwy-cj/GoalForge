"""Read-only audit of the frozen WorkBuddy run; writes only alongside this script."""
import collections
import hashlib
import json
from pathlib import Path
import subprocess
import sys

OUT = Path(__file__).resolve().parent
BASE = OUT.parents[1]
ROOT = BASE.parents[1]
RUN = BASE / 'runs/DOC003-workbuddy-20261116T203047+0900-run01'

def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def snapshot():
    return {p.relative_to(RUN).as_posix(): digest(p) for p in RUN.rglob('*') if p.is_file()}

def save(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

before = snapshot()
result = {'run': str(RUN), 'audit_date': '2026-11-17', 'audit_scope': 'read_only_posthoc', 'original_file_count': len(before)}
manifest = read(RUN/'artifact-manifest.json')
listed = {x['path'].replace('\\','/'): x for x in manifest['files']}
result['manifest'] = {
    'declared_count': manifest['file_count'], 'entries': len(manifest['files']),
    'duplicates': len(manifest['files']) - len(listed),
    'mismatches': [k for k,v in listed.items() if k not in before or before[k] != v['sha256'] or (RUN/k).stat().st_size != v['bytes']],
    'unlisted': sorted(set(before)-set(listed)), 'missing': sorted(set(listed)-set(before))}
versions = read(RUN/'versions/manifest.json')['entries']
result['versions'] = {
    'entries': len(versions), 'skill_entries': sum(x['copy_path'].startswith('versions/skills/') for x in versions),
    'frozen_mismatches': [x['copy_path'] for x in versions if digest(RUN/x['copy_path']) != x['sha256_copy'] or x['sha256'] != x['sha256_copy']],
    'current_source_differences': []}
for x in versions:
    p = Path(x['original_path'])
    if not p.is_absolute(): p = ROOT/p
    if not p.exists() or digest(p) != x['sha256']:
        result['versions']['current_source_differences'].append(x['original_path'])
delivery = read(RUN/'stageI_delivery/manifest.json')
result['delivery'] = {'entries': len(delivery['files']), 'mismatches': [x['path'] for x in delivery['files'] if digest(RUN/'stageI_delivery'/x['path']) != x['sha256']]}
m = read(RUN/'stageI_delivery/goal-model.json')
source = (RUN/'stageA_source/source.txt').read_text(encoding='utf-8')
result['evidence'] = {'entries': len(m['evidence_index']), 'offset_quote_mismatches': [e['evidence_id'] for e in m['evidence_index'] if source[e['start_char']:e['end_char']] != e['quote']]}
result['counts'] = {k:len(m[k]) for k in ('goals','relations','refinement_groups','issues')}
result['counts']['support'] = dict(collections.Counter(g['support']['label'] for g in m['goals']))
result['counts']['relations_status'] = dict(collections.Counter(g['status'] for g in m['relations']))
events = [json.loads(s) for s in (RUN/'logs/events.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
lineage = [json.loads(s) for s in (RUN/'trace/lineage.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
event_ids = {e['event_id'] for e in events}
invalid_events = [{'record_id':r['record_id'], 'event_id':e} for r in lineage for e in r.get('event_ids',[]) if e not in event_ids]
invalid_files = [{'record_id':r['record_id'], 'file':f} for r in lineage for f in r.get('files',[]) if (isinstance(f,dict) and not (RUN/f['path']).is_file())]
invalid_lineage_hashes = [{'record_id':r['record_id'], 'path':f['path']} for r in lineage for f in r.get('files',[]) if isinstance(f,dict) and (RUN/f['path']).is_file() and f.get('sha256') != digest(RUN/f['path'])]
expected_ids = {'cand:'+x['candidate_id'] for x in read(RUN/'stageC_extraction/raw-candidates-v02.json')['candidates']}
for prefix, key, idkey in [('goal:','goals','goal_id'),('rel:','relations','relation_id'),('group:','refinement_groups','group_id')]:
    expected_ids.update(prefix+x[idkey] for x in m[key])
result['lineage'] = {'records':len(lineage), 'kinds':dict(collections.Counter(x['kind'] for x in lineage)),
    'unique_record_ids':len({x['record_id'] for x in lineage}), 'invalid_event_reference_count':len(invalid_events),
    'affected_records':len({x['record_id'] for x in invalid_events}), 'invalid_file_paths':invalid_files,
    'invalid_file_hashes':invalid_lineage_hashes, 'missing_object_ids':sorted(expected_ids-{x['record_id'] for x in lineage}),
    'unexpected_object_ids':sorted({x['record_id'] for x in lineage}-expected_ids)}
save('lineage-event-reference-errors.json', invalid_events)
cmds = [json.loads(s) for s in (RUN/'logs/commands.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
result['logs'] = {'events':len(events),'commands':len(cmds), 'model_activity':len((RUN/'logs/model-activity.jsonl').read_text(encoding='utf-8-sig').splitlines()), 'command_keys':list(cmds[0]), 'failed_commands':sum(x.get('exit_code',x.get('returncode',0)) != 0 for x in cmds)}
old = read(RUN/'stageG_assemble/assembled/model-input.json')
new = read(RUN/'stageG_assemble/assembled-v02/model-input.json')
diff = {}
for k, idkey in [('goals','goal_id'),('relations','relation_id'),('refinement_groups','group_id')]:
    a = {x[idkey]:x for x in old[k]}; b={x[idkey]:x for x in new[k]}
    diff[k] = [{'id':i,'before':a.get(i),'after':b.get(i)} for i in sorted(set(a)|set(b)) if a.get(i)!=b.get(i)]
save('model-revision-diff.json', diff)
result['revision'] = {'changed':{k:[x['id'] for x in v] for k,v in diff.items()}, 'old_version':old['version'], 'new_version':new['version'], 'new_parent':new['parent']}
result['rerun_checks'] = []
checks = [
    ('coverage-rerun.json','goal-extraction/scripts/check_coverage.py', ['check','--source-input',str(RUN/'stageA_source/source-input.json'),'--source',str(RUN/'stageA_source/source.txt'),'--windows',str(RUN/'stageA_source/source-windows.json'),'--candidates',str(RUN/'stageC_extraction/raw-candidates-v02.json'),'--extraction',str(RUN/'stageC_extraction/extraction-v02.json'),'--ledger',str(RUN/'stageC_extraction/extraction-ledger-v02.json'),'--output',str(OUT/'coverage-rerun.json')]),
    ('inspection-rerun.json','goal-model-building/scripts/kaos_model.py',['inspect',str(RUN/'stageI_delivery/goal-model.json'),str(OUT/'inspection-rerun.json')])]
for name, script, args in checks:
    output_path = OUT/name
    repeat = 1
    while output_path.exists():
        output_path = OUT/(Path(name).stem+f'-repeat-{repeat}.json')
        repeat += 1
    args = [str(output_path) if a == str(OUT/name) else a for a in args]
    name = output_path.name
    frozen = RUN/'versions/skills'/script
    trusted = ROOT/'skills'/script
    if digest(frozen) != digest(trusted):
        raise RuntimeError('Public entry script differs from current skill: '+script)
    # Check imported modules too, before running the frozen public entry point.
    for f in frozen.parent.glob('*.py'):
        if digest(f) != digest(trusted.parent/f.name): raise RuntimeError('Module differs: '+str(f))
    cp = subprocess.run([sys.executable,'-B',str(frozen),*args],capture_output=True,text=True,encoding='utf-8',errors='replace')
    (OUT/(name+'.stdout.txt')).write_text(cp.stdout,encoding='utf-8')
    (OUT/(name+'.stderr.txt')).write_text(cp.stderr,encoding='utf-8')
    result['rerun_checks'].append({'name':name,'argv':[sys.executable,'-B',str(frozen),*args],'exit_code':cp.returncode,'result':read(output_path) if output_path.exists() else None})
after = snapshot()
result['original_preserved'] = before == after
save('original-fingerprints.json',before)
save('audit-checks.json',result)
print(json.dumps({k:v for k,v in result.items() if k!='rerun_checks'},ensure_ascii=False,indent=2))
for x in result['rerun_checks']: print(x['name'],x['exit_code'],json.dumps(x['result'],ensure_ascii=False)[:2500])
