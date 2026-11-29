"""Download pinned public research sources; index code without executing notebooks."""
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
import ast
import hashlib
import json
import datetime

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
COMMIT = '16c4ce8bed513bbfdada7ac900ba6b718617a6eb'
BASE = f'https://raw.githubusercontent.com/cmu-relab/goalgeneration/{COMMIT}/'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def fetch(url):
    with urlopen(Request(url, headers={'User-Agent': 'GoalForge-method-comparison'}), timeout=45) as r:
        return r.read()

def save_new(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError(f'Existing evidence differs: {path}')
    else:
        path.write_bytes(raw)

def download(p):
    url = BASE + quote(p, safe='/')
    dest = OUT / 'sources/upstream' / p
    raw = dest.read_bytes() if dest.exists() else fetch(url)
    save_new(dest, raw)
    existing = ROOT / 'datasets/baselines/paper-study1' / p
    return dict(path=dest.relative_to(ROOT).as_posix(), upstream_path=p, url=url,
                bytes=len(raw), sha256=sha(raw),
                existing_baseline_match=(sha(existing.read_bytes()) == sha(raw)) if existing.exists() else None)

def main():
    tree_url = f'https://api.github.com/repos/cmu-relab/goalgeneration/git/trees/{COMMIT}?recursive=1'
    tree_path = OUT / 'sources/upstream-tree.json'
    tree_raw = tree_path.read_bytes() if tree_path.exists() else fetch(tree_url)
    save_new(tree_path, tree_raw)
    tree = json.loads(tree_raw)
    paths = [x['path'] for x in tree['tree'] if x['path'].endswith('.ipynb')
             or x['path'] in {'README.md', 'LICENSE', 'LICENSE.md', 'study1/requirements.txt'}]
    with ThreadPoolExecutor(max_workers=4) as pool:
        sources = list(pool.map(download, paths))
    for item in sources:
        if not item['path'].endswith('.ipynb'):
            continue
        notebook = json.loads((ROOT / item['path']).read_text(encoding='utf-8'))
        cells = []
        view = ['# ' + item['upstream_path'], '',
                '固定提交：`' + COMMIT + '`。cell 编号从 1 起，包含 Markdown 单元；不采用 execution_count。',
                '仅提取单元源文本，未执行 notebook。完整原件保留在 sources/upstream。', '']
        for n, cell in enumerate(notebook['cells'], 1):
            source = ''.join(cell.get('source', []))
            view += [f'## Cell {n} ({cell["cell_type"]})', '',
                     '````' + ('python' if cell['cell_type'] == 'code' else 'text'), source, '````', '']
            cells.append(dict(cell=n, type=cell['cell_type'], lines=len(source.splitlines()),
                              execution_count=cell.get('execution_count')))
        target = OUT / 'evidence/notebooks' / (Path(item['upstream_path']).stem + '.md')
        save_new(target, ('\n'.join(view) + '\n').encode('utf-8'))
        item['readable_view'] = target.relative_to(ROOT).as_posix()
        item['cells'] = cells
    pdf_url = 'https://www.cs.cmu.edu/afs/cs/Web/People/breaux/publications/sharfuddin-re25.pdf'
    pdf_path = OUT / 'sources/Generative-Goal-Modeling.pdf'
    pdf_raw = pdf_path.read_bytes() if pdf_path.exists() else fetch(pdf_url)
    save_new(pdf_path, pdf_raw)
    sources.append(dict(path=pdf_path.relative_to(ROOT).as_posix(), url=pdf_url,
                        bytes=len(pdf_raw), sha256=sha(pdf_raw), role='author-hosted paper; retrieved version'))
    skills = []
    symbols = []
    for path in sorted((ROOT / 'skills').rglob('*')):
        if not path.is_file() or '__pycache__' in path.parts:
            continue
        raw = path.read_bytes()
        counterpart = ROOT / '.agents' / path.relative_to(ROOT)
        skills.append(dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw), sha256=sha(raw),
            discovery_copy_match=counterpart.is_file() and sha(counterpart.read_bytes()) == sha(raw)))
        if path.suffix == '.py':
            parsed = ast.parse(raw.decode('utf-8-sig'))
            for node in parsed.body:
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    symbols.append(dict(path=path.relative_to(ROOT).as_posix(), symbol=node.name,
                                        line=node.lineno, end_line=node.end_lineno))
    manifest = dict(audit_date='2026-11-16', timezone='Asia/Tokyo', upstream_commit=COMMIT,
                    method='static source inspection; notebooks not executed; no new model calls',
                    sources=sources, skills=skills, symbols=symbols)
    target = OUT / 'evidence/source-manifest.json'
    save_new(target, (json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    print(json.dumps(dict(upstream_files=len(sources), skill_files=len(skills),
                         discovery_mismatches=[x['path'] for x in skills if not x['discovery_copy_match']],
                         baseline_mismatches=[x['path'] for x in sources if x.get('existing_baseline_match') is False]),ensure_ascii=False))

if __name__ == '__main__':
    main()
