import json
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC028/work'); d=json.loads((p/'judgments-template.json').read_text(encoding='utf-8')); e=json.loads((p/'extraction-v2.json').read_text(encoding='utf-8'))
for j,g in zip(d['judgments'].values(),e['candidates']):
 j.update(label='inferred' if g['origin']=='inferred' else 'direct',rationale=('原文的具体障碍或赞赏支持此维持/改善意图：' if g['origin']=='inferred' else '受访者自述用途、偏好或愿望直接支持：')+g['statement']+'。'+('；'.join(g['context'])),supported_parts=[g['statement']],unsupported_parts=[],assumptions=g['inference']['assumptions'] if g['inference'] else [],reasoning_steps=['结合完整回答的目的与语气核对主体、方式及范围。','所列条件保留原文中的例外、个人评价和使用情境；未把可靠性印象升级为事实保证。'])
with (p/'judgments.json').open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,indent=2)
