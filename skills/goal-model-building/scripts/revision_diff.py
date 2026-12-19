"""Field-level, read-only comparison of two checked KAOS snapshots."""
import json

KINDS = {'goal': '目标', 'relation': '联系', 'group': '精化组', 'model': '整体', 'evidence': '证据'}
CHOICES = {'accept': '可以', 'modify': '需要修改', 'defer': '暂不确定'}
FIELDS = {
    'statement': '模型原句', 'actor': '模型主体', 'conditions': '适用条件', 'origin': '来源',
    'inference': '推断', 'support': '支持情况', 'evidence_ids': '证据编号', 'rationale': '判断依据',
    'assumptions': '假设', 'source_id': '起点', 'target_id': '终点', 'status': '状态',
    'type': '联系类型', 'parent_id': '父目标', 'child_ids': '子目标', 'relation_ids': '关联联系',
    'checks': '场景检查', 'completeness': '完整性', 'kind': '精化类型', 'issues': '待确认事项',
    'scope': '资料范围', 'limitations': '限制', 'source_binding': '原文版本', 'quote': '原文引文'
}


def compare(previous, current, packet):
    rows = []

    def change(kind, target, before, after):
        action = '新增' if before is None else '移除' if after is None else '修改'
        left, right = before or {}, after or {}
        fields = [dict(name=name, label=FIELDS.get(name, name), before=left.get(name), after=right.get(name),
                       had=name in left, has=name in right)
                  for name in sorted(left.keys() | right.keys())
                  if name not in left or name not in right or left[name] != right[name]]
        if fields:
            rows.append(dict(kind=kind, label=KINDS[kind], id=target, action=action, fields=fields))

    for key, kind in [('goals', 'goal'), ('relations', 'relation'), ('refinement_groups', 'group'),
                      ('evidence_index', 'evidence')]:
        old, new = ({x[kind + '_id']: x for x in model.get(key, [])} for model in (previous, current))
        for target in sorted(old.keys() | new.keys()):
            change(kind, target, old.get(target), new.get(target))
    change('model', current['model_id'], *({key: model[key] for key in ('scope', 'limitations', 'issues', 'source_binding')
                                           if key in model} for model in (previous, current)))
    log = current['changes'][0]
    answers = {(x['target_type'], x['target_id']): x for x in log['feedback_dispositions']}
    opinions = []
    for entry in packet['entries']:
        answer = answers.get((entry['target_type'], entry['target_id']), {})
        status = '已记录' if entry['decision'] == 'accept' else (
            '已处理' if answer.get('status') == 'addressed' else '待跟进')
        opinions.append(dict(id=entry['target_id'], label=KINDS[entry['target_type']],
                             decision=CHOICES[entry['decision']], comment=entry['comment'],
                             status=status, reason=answer.get('reason', '')))
    return dict(previous=previous['version'], version=current['version'], rows=rows, opinions=opinions,
                feedback_sha256=log['feedback_sha256'], note=packet['note'],
                reassessments=log.get('reassessments', []))


def compare_display(diff, before, after):
    """Keep changes to the review wording distinct from changes to the source model."""
    labels = {'title':'目标短名', 'category':'表达类型', 'label':'需求类型', 'description':'需求描述',
              'role':'需求主体', 'scene':'适用场景', 'value':'预期价值', 'criterion':'达成标准'}
    for gid in sorted(before.keys() & after.keys()):
        fields = [dict(name=key, label=label, before=before[gid][key], after=after[gid][key],
                       had=True, has=True) for key, label in labels.items() if before[gid][key] != after[gid][key]]
        if fields:
            diff['rows'].append(dict(kind='goal', label='目标展示文字', id=gid, action='修改', fields=fields))


def block(value):
    """Keep reviewer text, including Markdown or embedded markup, literal."""
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
    return '\n\n' + '\n'.join('    ' + line for line in text.splitlines() or ['（空）']) + '\n\n'


def markdown(diff):
    lines = [f"# 修改对比 · {diff['previous']} → {diff['version']}", '',
             '新版待人工审核。 [打开新版](goal-model.html) · [上版快照](attachments/previous-model.json) · '
             '[本次审核意见](attachments/review-feedback.json)', '', '## 审核意见与处理结果', '']
    for item in diff['opinions']:
        lines.extend([f"### {item['label']} {item['id']} · {item['decision']} · {item['status']}",
                      block(item['comment'] or '无补充说明')])
        if item['reason']:
            lines.append('处理依据' + block(item['reason']))
    if diff['note']:
        lines.append('整体补充' + block(diff['note']))
    lines.append('## 逐项对比\n')
    if not diff['rows']:
        lines.append('目标、联系、精化、证据和模型说明均未改变。\n')
    for row in diff['rows']:
        lines.append(f"### {row['action']}{row['label']} {row['id']}\n")
        for field in row['fields']:
            lines.append('**' + field['label'] + '**\n')
            for key, title, exists in [('before', '修改前', 'had'), ('after', '修改后', 'has')]:
                lines.append(title + block(field[key] if field[exists] else '（无此字段）'))
    if diff['reassessments']:
        lines.append('## 关联复核\n')
        for item in diff['reassessments']:
            lines.append(item['target_id'] + block(item['reason']))
    return '\n'.join(lines).rstrip() + '\n'
