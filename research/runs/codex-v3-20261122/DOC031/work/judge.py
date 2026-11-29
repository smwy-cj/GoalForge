from capture import *
from pathlib import Path
def reasons_from_source():
    import ast
    tree=ast.parse((w/'extract.py').read_text(encoding='utf-8-sig'))
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='why' for t in n.targets))
obj=read(w/'judgment-template.json')
for i,g in enumerate(read(w/'extraction.json')['candidates']):
    inferred=g['origin']=='inferred'
    reason=reasons_from_source()[i]
    obj['judgments'][g['candidate_id']].update(label='inferred' if inferred else 'direct',rationale=reason,supported_parts=[g['statement']],assumptions=g['inference']['assumptions'] if inferred else [],reasoning_steps=[reason] if inferred else [])
write(w/'judgments.json',obj)
