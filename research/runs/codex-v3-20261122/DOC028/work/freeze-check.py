import json,hashlib
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC028'); d=json.loads((p/'delivery/manifest.json').read_text(encoding='utf-8')); results=[]
for x in d['files']:
 actual=hashlib.sha256((p/'delivery'/x['path']).read_bytes()).hexdigest(); results.append({'path':x['path'],'passed':actual==x['sha256']})
assert all(x['passed'] for x in results)
with (p/'work/frozen-artifact-check.json').open('x',encoding='utf-8') as f:json.dump({'status':'passed','files':results,'note':'冻结后核对 manifest 全部10项字节哈希，无修改交付。'},f,ensure_ascii=False,indent=2)
print('manifest verified',len(results))
