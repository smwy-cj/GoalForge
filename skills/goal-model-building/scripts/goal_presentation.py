"""Render display text separately from evidence-bound goals and review identities."""
import hashlib
import json
import re

FILENAME = 'goal-presentation.json'
SCHEMA = 'goalforge-goal-presentation-1'
# Only the initial action is controlled. Domain-specific terms belong in the object.
VERBS = {
    '达成': '获得 取得 达成 实现 建立 完成 收到 获取 找到 筛选 确认 了解 判断 识别 查看 选择 发送 发出 提交 申请 搜索 查找 访问 表达 说明 介绍 展示 传达 沟通 联系 提及 询问 调整 使用 支持 提供 记录 处理 生成 保存 恢复 验证 保护 满足 保障 确保 明确',
    '提升': '提高 提升 增加 增强 扩大 改善 优化 加快 延长',
    '降低': '降低 减少 缩短 节省 减轻 缩小 简化',
    '维持': '维持 保持 保留 持续 继续',
    '避免': '避免 防止 预防 阻止',
    '终止': '停止 终止 结束 消除 取消 解除',
}
TYPES = {verb: kind for kind, words in VERBS.items() for verb in words.split()}
FIELDS = {'basis', 'verb', 'object', 'audience', 'role', 'scene', 'result', 'value', 'criterion'}
AUDIENCES = {'user': '用户需求', 'business': '业务需求', 'neutral': '目标描述'}
INVALID_TITLE = re.compile(r'[。！？；，,;!?…\r\n]|\.{3}|[.：:]$|以便|从而|为了|我希望|^希望|【|】|待填写|待补充|待确认')


def check(ok, message):
    if not ok:
        raise ValueError(message)


def fingerprint(model, goal, evidence):
    # Unchanged goals can be reused after relation-only revisions. Never bind by ID alone.
    basis = [model['model_id'], model.get('source_binding'), goal,
             [evidence[ref] for ref in goal['evidence_ids']]]
    raw = json.dumps(basis, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(',', ':'))
    return hashlib.sha256(raw.encode('utf-8')).hexdigest()


def draft(goal):
    """Only auto-format a single, already concise phrase. Never crop a qualification."""
    result = ' '.join(goal['statement'].split()).rstrip('。')
    phrase = result.removeprefix('希望')
    verb = next((v for v in TYPES if phrase.startswith(v)), '')
    obj = phrase[len(verb):].strip()
    if not verb or not obj or len(phrase) > 26 or INVALID_TITLE.search(phrase):
        verb, obj = '', ''
    return dict(verb=verb, object=obj, audience='neutral', role=' '.join((goal['actor'] or '').split()),
                scene='', result=result, value='', criterion='')


def template(model, reuse=None):
    evidence = {e['evidence_id']: e for e in model['evidence_index']}
    previous = {}
    if reuse is not None:
        check(isinstance(reuse, dict) and reuse.get('schema_version') == SCHEMA
              and reuse.get('model_id') == model['model_id'] and isinstance(reuse.get('goals'), dict),
              '目标表述文件与当前模型不匹配')
        previous = reuse['goals']
    entries = {}
    for goal in model['goals']:
        gid = goal['goal_id']
        basis = fingerprint(model, goal, evidence)
        prior = previous.get(gid)
        if isinstance(prior, dict) and prior.get('basis') == basis:
            entries[gid] = prior.copy()
        else:
            entries[gid] = dict(basis=basis, **draft(goal))
    return dict(schema_version=SCHEMA, model_id=model['model_id'], goals=entries)


def sentence(entry):
    role, scene, result = entry['role'], entry['scene'], entry['result']
    context = '在' + scene + '时' if scene else ''
    if entry['audience'] == 'user':
        text = f'作为{role}，我希望{context}{result}'
    elif entry['audience'] == 'business':
        text = (context + '，' if context else '') + f'{role}希望{result}'
    else:
        text = (context + '，' if context else '') + result
    return text + ('，以便' + entry['value'] if entry['value'] else '') + '。'


def render(model, spec=None):
    """Validate authored text strictly. Old deliveries without a sidecar remain readable."""
    defaults = template(model)
    if spec is not None:
        check(isinstance(spec, dict) and spec.get('schema_version') == SCHEMA
              and spec.get('model_id') == model['model_id'] and isinstance(spec.get('goals'), dict)
              and spec['goals'].keys() == defaults['goals'].keys(), '目标表述文件的模型或目标编号不匹配')
    rows = {}
    names = {}
    for goal in model['goals']:
        gid = goal['goal_id']
        base = defaults['goals'][gid]
        item = spec['goals'][gid] if spec is not None else base
        if spec is None and not item['verb']:
            rows[gid] = dict(title=goal['statement'], description=goal['statement'], category='',
                             label='模型原句', role=goal['actor'] or '', scene='', result='', value='', criterion='')
            continue
        check(isinstance(item, dict) and item.keys() == FIELDS, f'{gid} 的目标表述字段不完整或有多余字段')
        check(item['basis'] == base['basis'],
              f'{gid} 的目标或证据已变化，请重新编制目标表述')
        check(all(isinstance(s, str) and s == s.strip() and len(s.splitlines()) <= 1
                  for s in item.values()), f'{gid} 的展示字段须为单行文本')
        title = item['verb'] + item['object']
        check(item['verb'] in TYPES and item['object'] and len(title) <= 26 and not INVALID_TITLE.search(title),
              f'{gid} 请使用“动词＋对象及必要限定”，不超过 26 字，不含分句、占位符或省略号')
        if spec is not None:
            check(title not in names, f'{gid} 与 {names.get(title)} 短名相同，请补充区分条件')
            check(item['result'] and not any(item[k].endswith(('。','！','？','，')) or '【' in item[k]
                                            for k in ('role', 'scene', 'result', 'value', 'criterion')),
                  f'{gid} 请填写有依据的结果，字段末尾不加标点')
            check(item['audience'] == 'neutral' or not item['result'].startswith(('希望','我希望','作为')),
                  f'{gid} 结果中不重复填写角色或“希望”')
        names[title] = gid
        audience = item['audience']
        check(audience in AUDIENCES and (audience == 'neutral' or item['role']), f'{gid} 需要有依据的需求主体')
        rows[gid] = dict(title=title, category=TYPES[item['verb']], label=AUDIENCES[audience],
                         role=item['role'], scene=item['scene'], result=item['result'], value=item['value'],
                         criterion=item['criterion'], description=sentence(item))
    return rows
