from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[3];R=ROOT/'extra/runs/workbuddy-newskills-20261103-0015';O=Path(__file__).resolve().parent
rows=[json.loads(s) for s in (R/'run-index.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
for doc in sys.argv[1:]:
 print('\nDOCUMENT',doc)
 p=ROOT/f'datasets/benchmarks/skill-comparison-2026-10-26/source-review/{doc}/inventory.json'
 if p.exists():
  for it in json.loads(p.read_text(encoding='utf-8'))['intents']:
   print(it['intent_id'],it['intent'],'CONDITION',it.get('conditions'),'EXCEPT',it.get('exceptions'),'EVIDENCE',' | '.join(e['quote'] for e in it['evidence']))
 for row in sorted((x for x in rows if x['document_id']==doc),key=lambda x:x['run_id']):
  m=json.loads((R/row['delivery_path']/'goal-model.json').read_text(encoding='utf-8'))
  print(row['run_id'])
  for g in m['goals']: print(g['goal_id'],g['statement'],';',';'.join(g.get('conditions',[])),g['support']['label'])
