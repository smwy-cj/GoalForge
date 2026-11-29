"""Build a navigable source index and read-only artifact inventory."""
from pathlib import Path
import ast
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def fingerprint(path):
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def link(label, path, line=None):
    target = path.resolve().as_posix() + (':' + str(line) if line else '')
    return f'[{label}](<{target}>)'

PAPERS = [
 ('P1W','1. Extract Goals from Transcripts - Moving Window','窗口提取与来源短语'),
 ('P1F','1. Extract Goals from Transcripts - Whole Transcript','全篇重复提取与来源短语'),
 ('P2','2. Analyze Extracted Goals','解析后匹配、统计与目标整理'),
 ('P3','3. Cluster Goals from Repeated Sampling','聚类、随机抽样、每簇摘要'),
 ('P4','4. Build Goal Refinement Graph','图提示、Python 生成、执行与重试'),
 ('P5','5. Extract Goal Graph from Python Code','图提取与隐含目标标记'),
 ('P6','RQ1 - Trace Goals to Transcripts - Human Extracted','人工目标的来源追溯'),
 ('P7','6. Analyze Symmetries using Human Labels','how/why 等重复提示研究'),
 ('P8','RQ3 - Random Sample Refinement Relations','关系正负样本、对称对抽样'),
 ('P9','RQ3 - Evaluate Refinement Relations','标注一致性与关系评分'),
 ('P10','7. Analysis Symmetry Study Results','重复提示的汇总与错误分析'),
]
SCRIPTS = [
 ('S1','goal-extraction/scripts/prepare_source.py',['prepare','validate_segments','build_windows','main']),
 ('S2','goal-extraction/scripts/check_coverage.py',['capture_template','validate_inputs','template','audit','_audit','main']),
 ('S3a','goal-extraction/scripts/simple_candidates.py',['legacy_shape','validate','render']),
 ('S3b','goal-extraction/scripts/render_review.py',['validate','main']),
 ('S4','goal-extraction/scripts/trace_candidates.py',['judgment_template','validate_judgments','locate','trace','main']),
 ('S5','goal-model-building/scripts/kaos_model.py',['decision_template','build','revision_dependencies','check_structure','validate_relations','active','read_artifacts','inspect','validate_feedback','process_feedback','fresh','dag_layout','svg','relations_svg','package','main']),
 ('S6','goal-model-building/scripts/serve_model.py',['save_export','make_server','main']),
]
NORMS = [
 ('N1','goal-extraction/references/goal-boundaries.md'),
 ('N2','goal-extraction/references/extraction-strategy.md'),
 ('N3a','goal-extraction/references/semantic-judgments.md'),
 ('N3b','goal-extraction/references/evidence-rules.md'),
 ('N4','goal-model-building/references/relation-discovery.md'),
 ('N5','goal-model-building/references/modeling-rules.md'),
 ('N6','model-review/references/semantic-review.md'),
 ('N7','goal-model-building/references/reassessment.md'),
]

def main():
    manifest = read(OUT/'evidence/source-manifest.json')
    lines = ['# 代码与证据索引', '', '日期：2026-11-16。与 [全过程对照](01-全过程对照.md) 配套。', '',
             '代码行号来自本次文件快照；notebook cell 从 1 起且包含 Markdown 单元。未运行作者 notebook 或其中的生成程序。', '',
             '## 1. 外部来源与版本', '',
             '- [作者论文 PDF](https://www.cs.cmu.edu/afs/cs/Web/People/breaux/publications/sharfuddin-re25.pdf)；'+link('本地原件',OUT/'sources/Generative-Goal-Modeling.pdf')+'。PDF 页码按文件从 1 起。',
             '- [固定提交的作者仓库](https://github.com/cmu-relab/goalgeneration/tree/'+manifest['upstream_commit']+')；'+link('仓库说明',OUT/'sources/upstream/README.md')+'。',
             '- '+link('作者代码许可证',OUT/'sources/upstream/LICENSE.md')+'；'+link('依赖版本',OUT/'sources/upstream/study1/requirements.txt')+'。',
             '- '+link('本次来源与哈希清单',OUT/'evidence/source-manifest.json')+'；'+link('已有产物核查',OUT/'evidence/artifact-audit.json')+'。', '',
             '论文核对位置：III 方法（PDF 第 2–6 页）、IV.A 追溯与目标对应（第 6–7 页）、IV.B 关系评价（第 7–8 页）；概览与详细聚类表述分别在第 1 页和第 4 页。', '',
             '## 2. 论文代码：步骤、提示词与函数', '',
             '| 编号 | notebook 与可读代码 | 内容 |', '|---|---|---|']
    nb_index = []
    for tag,name,purpose in PAPERS:
        p=OUT/'sources/upstream/study1'/(name+'.ipynb')
        v=OUT/'evidence/notebooks'/(name+'.md')
        lines.append(f'| {tag} | {link(name,p)} · {link("逐 cell 阅读",v)} | {purpose} |')
        n=read(p)
        cells=[]
        for i,c in enumerate(n['cells'],1):
            source=''.join(c.get('source',[]))
            if c['cell_type'] != 'code' or not source.strip(): continue
            try:
                tree=ast.parse(source)
                symbols=[x.name for x in tree.body if isinstance(x,(ast.FunctionDef,ast.ClassDef))]
                prompts=[t.id for x in tree.body if isinstance(x,ast.Assign) for t in x.targets if isinstance(t,ast.Name) and t.id.startswith('prompt')]
            except SyntaxError:
                symbols=[];prompts=[]
            cells.append(dict(cell=i,functions=symbols,prompt_variables=prompts))
        nb_index.append(dict(id=tag,path=p.relative_to(ROOT).as_posix(),cells=cells))
    lines += ['', '### 关键 cell 速查', '', '| 位置 | 实际内容 |', '|---|---|',
      '| P1W/P1F c2、c4 | 模型调用；prompt1/prompt2；extract_goals；各自采样循环 |',
      '| P2 c4、c5、c7 | eval_extracted；review 筛选与 CSV；extracted-goals 写出 |',
      '| P3 c5、c6、c7–8、c11–14 | 主聚类；未调用的近邻函数；随机抽样；簇内模型摘要 |',
      '| P4 c2、c3、c5–7、c8–11 | 角色提示；真实输入文件；活动提示/代码生成/exec；缓存与十次生成 |',
      '| P5 c3–5 | get_graph/get_implied_goals/get_cycles；exec 后保存 nodes/edges/implied |',
      '| P6 c3–4、c6、c10、c12–13 | 人工目标输入；trace_goals；匹配与统计 |',
      '| P7 c5、c8、c10–12 | how/why；一般性/操作性/时序；单项分类与保存 |',
      '| P8 c2–4 | 缺节点/循环过滤；关闭的 closure 分支；正负和对称对抽样 |',
      '| P9 c3–4、c6–9 | Kappa；人工标签映射；外部图文件与评分 |',
      '| P10 c3、c6、c8–12、c14 | 方向汇总、评价、key 映射及 error_analysis.csv |', '',
      '完整提示词直接保留在上述可读视图中，主文的中文描述是作用概括。定义了但未被主循环调用的提示和函数不视为活动分支。', '',
      '## 3. Skills 主脚本与函数行号', '',
      'S3 包含候选适配器和原验证器；S7 包含两个当前前端文件。表中行号为 1 基，函数结束行仅用于阅读范围。', '',
      '| 编号 | 文件 | 函数与行范围 |', '|---|---|---|']
    for tag,rel,names in SCRIPTS:
        p=ROOT/'skills'/rel
        symbols={x.name:x for x in ast.parse(p.read_text(encoding='utf-8-sig')).body if isinstance(x,ast.FunctionDef)}
        for name in names:
            n=symbols[name]
            lines.append(f'| {tag} | {link(rel,p)} | {link(name,p,n.lineno)}，L{n.lineno}–{n.end_lineno} |')
    lines += [
       '| S7a | '+link('simple-core.js',ROOT/'skills/goal-model-building/assets/simple-core.js')+' | empty L3；validate L5；packet/summary/markdown L17–19 |',
       '| S7b | '+link('simple-viewer.js',ROOT/'skills/goal-model-building/assets/simple-viewer.js')+' | isActive L15；openDetail L53；prepareExport L84；保存分支 L97–107；renderRelations L122 |', '',
       '## 4. 助手执行规则与数据契约', '', '| 编号 | 文件 | 章节起点 |', '|---|---|---|']
    for tag,rel in NORMS:
        p=ROOT/'skills'/rel
        heads=[f'{line[3:]} L{i}' for i,line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1) if line.startswith('## ')]
        lines.append(f'| {tag} | {link(rel,p)} | '+ '；'.join(heads)+' |')
    lines += ['', '其他当前入口和契约：', '']
    refs=['goal-extraction/SKILL.md','goal-model-building/SKILL.md','model-review/SKILL.md',
          'goal-extraction/references/input-processing.md','goal-extraction/references/output-contract.md',
          'goal-extraction/references/coverage-contract.md','goal-extraction/references/tracing-contract.md',
          'goal-model-building/references/output-contract.md','goal-model-building/references/tools.md',
          'model-review/references/tools.md','model-review/references/output-contract.md','model-review/references/human-feedback.md']
    for rel in refs: lines.append('- '+link(rel,ROOT/'skills'/rel))
    lines += ['', '旧入口识别：当前三个 SKILL.md 和 tools.md 的 KAOS 主链为 kaos_model.py；目录内 assemble_model.py、export_model.py、finalize_model.py、review_model.py、process_feedback.py、reconcile_model.py、revise_model.py 等较早模型工具不自动并入新任务主链。simple_candidates 对 render_review 的验证复用仍属当前链路。', '',
              '## 5. 已有产物与实例入口', '', '| 材料 | 入口 |', '|---|---|']
    artifacts=[]
    baseline=ROOT/'datasets/baselines/paper-study1'
    stats={}
    for name in ('extracted-goals','sampled-goals','summarized','models','graphs'):
        p=baseline/'study1/data1'/(name+'.json')
        artifacts.append(fingerprint(p));d=read(p)
        stats[name]=dict(documents=len(d),items=sum(len(v) for v in d.values()),
                        item_unit='window_or_sample_lists' if name=='extracted-goals' else 'saved_runs' if name in {'models','graphs'} else 'goal_statements')
        if name=='extracted-goals':
            stats[name]['goal_occurrences']=sum(len(goals) for samples in d.values() for goals in samples)
        if name=='models':
            stats[name].update(empty_pass=sum(not r['pass'] for rows in d.values() for r in rows),
                recorded_failure_attempts=sum(len(r['fail']) for rows in d.values() for r in rows))
        lines.append(f'| 论文 {name} | {link(p.name,p)} |')
    goals=read(baseline/'study1/data1/summarized.json')
    models=read(baseline/'study1/data1/models.json')
    checked=[]
    for doc,rows in models.items():
        for run,row in enumerate(rows,1):
            prompt=row['pass'][0] if row['pass'] else ''
            missing=[g for g in goals[doc] if ('Goal("'+g+'")') not in prompt]
            checked.append(dict(document_id=doc,run=run,all_summarized_goal_declarations_present=not missing,missing_count=len(missing)))
    p=baseline/'document-map.json';artifacts.append(fingerprint(p))
    lines.append(f'| 本地 DOC 与作者 ID 对应 | {link(p.name,p)} |')
    run=ROOT/'research/runs/workbuddy-newskills-20261103-0015/main/DOC003/run01/attempt-01'
    run_files=['source/DOC003.json','work/source.txt','work/source-input.json','work/source-windows.json',
               'raw-candidates.json','extraction-ledger.json','extraction.json','coverage-check.json',
               'judgments.json','tracing/tracing.json','kaos-decisions.json','assembled/model-input.json',
               'inspection.json','delivery/goal-model.json','delivery/manifest.json','attempt-summary.json',
               'build_spec.py','spec.json','self-review.md']
    existing=[];missing=[]
    for rel in run_files:
        p=run/rel
        if p.is_file():
            existing.append(fingerprint(p));lines.append(f'| DOC003 实例 | {link(rel,p)} |')
        else:missing.append(rel)
    version=ROOT/'research/runs/workbuddy-newskills-20261103-0015/versions/manifest.json'
    frozen=read(version)
    diffs=[]
    for f in frozen['files']:
        p=ROOT/'skills'/f['path']
        if not p.is_file() or fingerprint(p)['sha256']!=f['sha256']:diffs.append(f['path'])
    lines += ['', '## 6. 本次核查范围', '',
      f'- 当前维护源与发现副本：{len(manifest["skills"])} 个文件逐一相同。',
      f'- 与选定历史运行的冻结清单逐文件比较：{len(frozen["files"])} 个文件，差异 {len(diffs)} 个；结果以 artifact-audit.json 为准。',
      f'- 论文已保存建模提示：检查 {len(checked)} 条，其中 '+str(sum(x['all_summarized_goal_declarations_present'] for x in checked))+' 条包含相应 summarized 目标声明；不推断其余调用历史。',
      '- 只读盘点既有文件并记录哈希；没有重跑语义生成、独立人工标注或论文评分。',
      '- 第一步文档不把旧报告的质量结论作为当前评审结论；主文中的比较假设保留待验证状态。', '']
    audit=dict(audit_date='2026-11-16',git_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        paper_artifact_statistics=stats,paper_artifact_files=artifacts,
        prompt_alignment=dict(checked=len(checked),matched=sum(x['all_summarized_goal_declarations_present'] for x in checked),details=checked),
        skill_snapshot_comparison=dict(manifest=fingerprint(version),file_count=len(frozen['files']),different_files=diffs),
        selected_run_files=existing,selected_run_missing_files=missing,notebook_index=nb_index,
        limitations=['Static source inspection and saved artifact inventory only.',
                     'No new generation, independent semantic review, original score reproduction, or notebook execution.'])
    (OUT/'evidence/artifact-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (OUT/'代码与证据索引.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(dict(statistics=stats,prompt_alignment=audit['prompt_alignment']['matched'],
                         snapshot_differences=diffs,missing_run_files=missing),ensure_ascii=False))

if __name__=='__main__':main()
