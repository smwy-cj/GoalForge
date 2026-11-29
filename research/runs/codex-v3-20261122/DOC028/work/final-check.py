import json,hashlib
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC028'); load=lambda s:json.loads((p/s).read_text(encoding='utf-8'))
for n in ['work/coverage-check.json','work/coverage-recheck.json','work/tracing/tracing.json','work/inspection.json']:
 d=load(n);print(n,{k:d[k] for k in ['structure','workflow','status','readiness','warnings','errors','pending','relation_stage'] if k in d})
m=load('delivery/goal-model.json');print('goals',len(m['goals']),'relations',len(m['relations']),'groups',len(m['refinement_groups']));print('support',[(g['goal_id'],g['support']['label']) for g in m['goals']]); print('files',[x.name for x in (p/'delivery').iterdir()])
