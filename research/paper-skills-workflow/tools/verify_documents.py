"""Check authored Markdown links, code locations, and frozen source fingerprints."""
from pathlib import Path
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parents[1]

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    errors=[];links=[]
    docs=[OUT/'README.md',OUT/'01-全过程对照.md',OUT/'代码与证据索引.md']
    for doc in docs:
        raw=doc.read_text(encoding='utf-8')
        fence=None
        prose=[]
        for n,line in enumerate(raw.splitlines(),1):
            mark=re.match(r'^(`{3,}|~{3,})',line)
            if mark:
                token=mark[1]
                if fence is None:fence=token
                elif token[0]==fence[0] and len(token)>=len(fence):fence=None
                continue
            if fence is None:prose.append((n,line))
        if fence:errors.append(f'{doc.name}: unclosed code fence')
        if '\ufffd' in raw:errors.append(f'{doc.name}: replacement character')
        for n,line in prose:
            for match in re.finditer(r'\[[^\]]+\]\((<[^>]+>|[^)]+)\)',line):
                target=match[1].strip('<>')
                if target.startswith(('https://','http://')):
                    links.append(dict(document=doc.name,line=n,target=target,kind='external_source_url'))
                    continue
                if target.startswith('#'):continue
                base=target.split('#',1)[0]
                m=re.match(r'^(.*):(\d+)$',base)
                lineno=int(m[2]) if m else None
                p=Path(m[1] if m else base)
                if not p.is_absolute():p=(doc.parent/p).resolve()
                if not p.is_file():errors.append(f'{doc.name}:{n}: missing {target}')
                elif lineno and lineno>len(p.read_text(encoding='utf-8-sig').splitlines()):
                    errors.append(f'{doc.name}:{n}: invalid line {target}')
                links.append(dict(document=doc.name,line=n,target=target,kind='local',exists=p.is_file()))
    manifest=json.loads((OUT/'evidence/source-manifest.json').read_text(encoding='utf-8'))
    for record in manifest['sources']+manifest['skills']:
        p=ROOT/record['path']
        if not p.is_file() or sha(p)!=record['sha256']:errors.append('Changed source: '+record['path'])
    for record in manifest['skills']:
        p=ROOT/'.agents'/record['path']
        if not p.is_file() or sha(p)!=record['sha256']:errors.append('Changed discovery copy: '+record['path'])
    baseline=json.loads((ROOT/'datasets/baselines/paper-study1/baseline-manifest.json').read_text(encoding='utf-8'))
    baseline_checked=0
    for record in baseline['files']:
        p=ROOT/record['path']
        if not p.is_file() or sha(p)!=record['sha256']:errors.append('Changed paper baseline: '+record['path'])
        baseline_checked+=1
    headings=re.findall(r'^### (\d\d) ',docs[1].read_text(encoding='utf-8'),flags=re.M)
    if headings != [f'{i:02}' for i in range(1,19)]:errors.append('Workflow steps not complete or sequential')
    result=dict(date='2026-11-16',status='passed' if not errors else 'failed',
        authored_documents=[dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),lines=len(p.read_text(encoding='utf-8').splitlines())) for p in docs],
        workflow_steps=len(headings),links_checked=len(links),source_fingerprints_checked=len(manifest['sources'])+len(manifest['skills']),
        discovery_copies_checked=len(manifest['skills']),baseline_files_checked=baseline_checked,
        checks=['Markdown local links and line bounds','Balanced code fences','Sequential 18 process sections',
                'Source and discovery copy hashes unchanged','Existing paper baseline matches its frozen manifest'],
        not_performed=['New model generation','Independent semantic review','Original paper score reproduction'],errors=errors)
    (OUT/'evidence/document-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(bool(errors))

if __name__=='__main__':main()
