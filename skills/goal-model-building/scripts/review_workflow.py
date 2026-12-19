"""Version-bound local review archive and author-controlled revision workflow."""
import argparse
import json
import re
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path

import kaos_model as k
import goal_presentation
from revision_diff import CHOICES, KINDS, block

INPUTS = ('extraction.json', 'judgments.json', 'source.txt', 'kaos-decisions.json')
ID = re.compile(r'[0-9a-f]{20}')
VERSION = re.compile(r'v1(?:\.(?:r1|kaos2))*')
WRITE_LOCK = threading.RLock()


def child(base, name):
    """All write targets must be real immediate children, including on Windows."""
    path = base / name
    k.require(path.parent == base and path.resolve() == path and not path.is_symlink(), '目录重定向，操作已取消')
    return path


def verified(root):
    model = k.load(child(root, 'goal-model.json'))
    k.require(VERSION.fullmatch(model['version']), '无法识别模型版本')
    k.inspect(model, root)
    manifest = k.load(child(root, 'manifest.json'))
    k.require(manifest['model'] == k.binding(model), '模型与交付清单不一致')
    hashes = {item['path']: item['sha256'] for item in manifest['files']}
    required = {'goal-model.html', 'goal-model.json', 'goal-model.md'}
    k.require(required <= hashes.keys(), '交付清单缺失必要文件')
    for name, digest in hashes.items():
        path = (root/name).resolve()
        k.require(root in path.parents and path == root/name and k.digest(path.read_bytes()) == digest,
                  '交付文件已变化，请核实 ' + name)
    return model


def presentation(root, model):
    """Only inherit the version's own checked, manifest-listed display text."""
    if not any(item['path'] == goal_presentation.FILENAME for item in k.load(root/'manifest.json')['files']):
        return None
    spec = k.load(child(root, goal_presentation.FILENAME))
    k.require(isinstance(spec, dict), '目标表述文件格式错误')
    goal_presentation.render(model, spec)
    return spec


def series_root(root):
    if root.parent.name == 'versions' and VERSION.fullmatch(root.name) and (root.parents[1]/'goal-model.json').is_file():
        return root.parents[1]
    return root


def lineage(root):
    """Discover only checked, contiguous successors of the original delivery."""
    base = series_root(root)
    versions = {}
    folder, parent = base, None
    while True:
        model = verified(folder)
        if parent is not None:
            k.require(model['parent'] == parent and model['version'] == folder.name, '历史版本与父模型不匹配')
        versions[folder] = model
        parent = k.binding(model)
        folder = child(child(base, 'versions'), model['version'] + '.r1')
        if not folder.exists():
            break
    k.require(root in versions, '当前版本与交付历史不一致')
    return versions


def location(version):
    return '/view/' + version + '/'


def review_id(packet):
    # A retry or re-export can change the timestamp without changing the opinions.
    return k.object_hash({key: packet[key] for key in ('schema_version', 'model', 'entries', 'note')})[:20]


def summary(model, packet, request, display=None):
    lines = [f"# 审核意见 · {model['scope']['document_id']} · {model['version']}", '',
             '已提交，模型仍待人工审核。 [原始意见](review-feedback.json) · [修订待办](revision-request.json)', '']
    for item in packet['entries']:
        title = '　' + display[item['target_id']]['title'] if display and item['target_type'] == 'goal' else ''
        lines.append(f"## {KINDS[item['target_type']]} {item['target_id']}{title} · {CHOICES[item['decision']]}")
        lines.append(block(item['comment'] or '无补充说明'))
    if packet['note'].strip():
        lines.append('## 整体补充' + block(packet['note']))
    lines.append('## 下一步\n')
    for kind in ('goal', 'relation', 'group'):
        targets = request.get('affected_' + kind + '_ids')
        if targets:
            lines.append('- 需复核的' + KINDS[kind] + ' · ' + '、'.join(targets))
    lines.extend(['', '从当前模型的「版本记录」打开这条提交，选择「准备修订」。依据原文逐项填写处理理由，再生成待审新版。'])
    return '\n'.join(lines) + '\n'


def archive_files(model, packet, display=None):
    k.require(isinstance(packet, dict), '无效的审核意见')
    request = k.process_feedback(model, packet)
    return {'review-feedback.json': k.encode(packet), 'revision-request.json': k.encode(request),
            'review-summary.md': summary(model, packet, request, display).encode('utf-8')}


def read_review(root, model, rid):
    k.require(isinstance(rid, str) and ID.fullmatch(rid), '无效的审核编号')
    folder = child(child(root, 'reviews'), rid)
    packet = k.load(child(folder, 'review-feedback.json'))
    receipt = k.load(child(folder, 'receipt.json'))
    request = k.process_feedback(model, packet)
    k.require(review_id(packet) == rid and receipt['id'] == rid and receipt['model'] == k.binding(model),
              '审核记录与当前版本不一致')
    for name in ('review-feedback.json', 'revision-request.json', 'review-summary.md'):
        k.require(k.digest(child(folder, name).read_bytes()) == receipt['files'][name],
                  '审核归档已变化，请核实 ' + name)
    k.require(k.load(folder/'revision-request.json')['feedback_sha256'] == request['feedback_sha256'],
              '修订待办与提交内容不一致')
    return packet, dict(id=rid, time=receipt['time'], path=str(folder), count=len(packet['entries']),
                        feedback_sha256=request['feedback_sha256'], affected={kind: request.get('affected_'+kind+'_ids', [])
                        for kind in ('goal', 'relation', 'group')}, note=packet['note'], entries=packet['entries'],
                        prepared=child(child(root, 'revisions'), rid).is_dir())


def install(folder, files):
    """Stage the whole unit on the same volume. Never replace another submission."""
    folder.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)/'complete'
        stage.mkdir()
        for name, raw in files.items():
            target = stage/name
            target.write_bytes(raw)
            k.require(target.read_bytes() == raw, '写入后校验失败')
        if folder.exists():
            return
        try:
            stage.rename(folder)
        except OSError:
            if not folder.is_dir():
                raise


def submit(root, model, packet):
    spec = presentation(root, model)
    files = archive_files(model, packet, goal_presentation.render(model, spec) if spec else None)
    rid = review_id(packet)
    folder = child(child(root, 'reviews'), rid)
    exists = folder.exists()
    if not exists:
        receipt = dict(id=rid, model=k.binding(model), time=datetime.now(timezone.utc).isoformat(),
                       files={name: k.digest(raw) for name, raw in files.items()})
        install(folder, {**files, 'receipt.json': k.encode(receipt)})
    saved, info = read_review(root, model, rid)
    k.require(all(saved[key] == packet[key] for key in ('entries', 'note', 'model')), '审核编号冲突')
    return dict(**info, duplicate=exists)


def history(root, versions):
    result = []
    for folder, model in versions.items():
        reviews = child(folder, 'reviews')
        items = []
        if reviews.is_dir():
            for path in reviews.iterdir():
                if ID.fullmatch(path.name):
                    _, info = read_review(folder, model, path.name)
                    items.append(info)
        log = model['changes'][0] if model['changes'] else {}
        result.append(dict(version=model['version'], url=location(model['version']),
                           based_on=log.get('feedback_sha256'), current=folder == root,
                           reviews=sorted(items, key=lambda x: x['time'], reverse=True)))
    return result


def prepare(root, model, rid):
    packet, info = read_review(root, model, rid)
    work = child(child(root, 'revisions'), rid)
    binding = k.encode(dict(model=k.binding(model), feedback_sha256=info['feedback_sha256']))
    if not work.exists():
        artifacts = k.read_artifacts(model, root)
        files = {name: artifacts['attachments/' + name] for name in INPUTS}
        spec = presentation(root, model)
        if spec is not None:
            files[goal_presentation.FILENAME] = k.encode(spec)
        decisions = json.loads(files['kaos-decisions.json'])
        decisions.pop('migration_parent', None)
        decisions['feedback_dispositions'] = [
            dict(target_type=e['target_type'], target_id=e['target_id'], status='', reason='')
            for e in packet['entries'] if e['decision'] != 'accept']
        if model['schema_version'] == k.SCHEMA2:
            targets = sorted(k.revision_dependencies(model, model, packet))
            decisions['reassessments'] = [
                dict(assessment_id=f'A{i:03d}', target_type=kind, target_id=target, reason='')
                for i, (kind, target) in enumerate(targets, 1)]
        files['kaos-decisions.json'] = k.encode(decisions)
        files['binding.json'] = binding
        files['README.md'] = (f"""# {model['version']} 修订工作副本

[查看原始意见和受影响范围](../../reviews/{rid}/review-summary.md)

1. 对照 source.txt 核实意见。仅在这个工作副本中编辑，不改旧版或审核归档。
2. 在 kaos-decisions.json 中修改有证据支持的判断。feedback_dispositions 逐项填写 status 和 reason。已处理填 addressed，暂未解决填 unresolved，说明原因。
3. 为 reassessments 中的每个关联对象写明重新判断的依据。若进一步改动目标或关系，按实际依赖补齐复核。变更提取或证据时，按建模规范重新生成并绑定判断。
4. 如有 goal-presentation.json，请一并核对目标短名和需求描述。目标或证据变化后，按目标表述规范为新版重新编制受影响的条目。仅修改展示文字时不要改写模型原句。
5. 回到「版本记录」中的这条意见，选择「生成待审新版」。核对前后差异，再交给用户复审。
""").encode('utf-8')
        install(work, files)
    k.require(child(work, 'binding.json').read_bytes() == binding, '工作副本绑定不一致')
    raw = child(work, 'kaos-decisions.json').read_bytes()
    return dict(path=str(work), id=rid, form=author_form(raw, packet))


def author_form(raw, packet):
    """Only expose judgment explanations for directly reviewed relations/groups."""
    decisions = json.loads(raw)
    targets = {(x['target_type'], x['target_id']) for x in packet['entries'] if x['decision'] != 'accept'}
    explanations = []
    for kind in ('relation', 'group'):
        for item in decisions.get(kind + 's', []):
            target = item[kind + '_id']
            if (kind, target) in targets:
                explanations.append(dict(target_type=kind, target_id=target, rationale=item['rationale']))
    return dict(sha256=k.digest(raw), explanations=explanations,
                dispositions=decisions.get('feedback_dispositions', []),
                assessments=decisions.get('reassessments', []))


def apply_form(raw, packet, form):
    template = author_form(raw, packet)
    k.require(isinstance(form, dict) and form.get('sha256') == template['sha256'],
              '工作副本已更新，请重新打开修订窗口')
    decisions = json.loads(raw)
    for section in ('explanations', 'dispositions', 'assessments'):
        submitted = form.get(section)
        k.require(isinstance(submitted, list) and len(submitted) == len(template[section]), '请核对修订条目')
        for field, value in zip(template[section], submitted):
            kind, target = field['target_type'], field['target_id']
            k.require(value['target_type'] == kind and value['target_id'] == target, '修订对象不匹配')
            if section == 'explanations':
                item = next(x for x in decisions[kind+'s'] if x[kind+'_id'] == target)
                k.require(isinstance(value['rationale'], str), '判断依据必须为文本')
                item['rationale'] = value['rationale']
            else:
                k.require(isinstance(value['reason'], str), '复核理由必须为文本')
                field['reason'] = value['reason']
                if section == 'dispositions':
                    k.require(value['status'] in ('', 'addressed', 'unresolved'), '未知处理状态')
                    field['status'] = value['status']
    decisions['feedback_dispositions'] = template['dispositions']
    if 'reassessments' in decisions:
        decisions['reassessments'] = template['assessments']
    return k.encode(decisions)


def save_draft(root, model, rid, form):
    packet, info = read_review(root, model, rid)
    work = child(child(root, 'revisions'), rid)
    k.require(k.load(child(work, 'binding.json')) == dict(model=k.binding(model), feedback_sha256=info['feedback_sha256']),
              '修订工作副本与本次审核不一致')
    path = child(work, 'kaos-decisions.json')
    original = path.read_bytes()
    updated = apply_form(original, packet, form)
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        draft = Path(tmp)/path.name
        draft.write_bytes(updated)
        k.require(path.read_bytes() == original, '工作副本已更新，请重新打开修订窗口')
        draft.replace(path)
    k.require(path.read_bytes() == updated, '工作副本已变化，请重新核实')
    return dict(sha256=k.digest(updated))


def publish(root, model, rid, decision_sha256=None):
    packet, info = read_review(root, model, rid)
    work = child(child(root, 'revisions'), rid)
    k.require(work.is_dir(), '请先准备修订')
    k.require(k.load(child(work, 'binding.json')) == dict(model=k.binding(model), feedback_sha256=info['feedback_sha256']),
              '工作副本与审核版本不一致')
    raws = [child(work, name).read_bytes() for name in INPUTS]
    k.require(decision_sha256 is None or k.digest(raws[-1]) == decision_sha256,
              '工作副本已变化，请先核实最新判断')
    decisions = json.loads(raws[-1])
    expected = {(e['target_type'], e['target_id']) for e in packet['entries'] if e['decision'] != 'accept'}
    answered = set()
    for entry in decisions.get('feedback_dispositions', []):
        k.require(entry.get('status') in ('addressed', 'unresolved') and str(entry.get('reason') or '').strip(),
                  '请在工作副本中填写每条意见的处理结果和理由')
        answered.add((entry['target_type'], entry['target_id']))
    k.require(answered == expected, '请逐项说明需要修改或暂不确定的意见如何处理')
    for entry in decisions.get('reassessments', []):
        k.require(str(entry.get('reason') or '').strip(), '请填写关联复核依据 ' + str(entry.get('target_id')))
    base = series_root(root)
    versions = child(base, 'versions')
    versions.mkdir(exist_ok=True)
    target = child(versions, model['version'] + '.r1')
    k.require(not target.exists(), '此版本已有后续修订，请打开最新版本继续')
    with tempfile.TemporaryDirectory(dir=versions) as tmp:
        assembled, ready = Path(tmp)/'assembled', Path(tmp)/'delivery'
        result = k.assemble(raws, assembled, previous=model, packet=packet)
        prior = presentation(root, model)
        path = child(work, goal_presentation.FILENAME)
        spec = k.load(path) if path.is_file() else None
        k.require(isinstance(spec, dict) or (not path.exists() and prior is None), '缺少有效的目标表述文件')
        k.package(result, assembled, ready, with_svg=True, presentation=spec, previous_presentation=prior)
        k.require(verified(ready) == result and verified(root) == model, '模型已变化，请重新核实')
        read_review(root, model, rid)
        k.require(not target.exists(), '已有后续版本，已保留先前结果')
        ready.rename(target)
    return dict(path=str(target), version=result['version'], url=location(result['version']))


def run(root, action, body, expected=None):
    with WRITE_LOCK:
        return _run(Path(root).resolve(), action, body, expected)


def _run(root, action, body, expected):
    versions = lineage(root)
    model = versions[root]
    k.require(expected is None or expected == k.binding(model), '模型版本已变化，请重新打开审核页面')
    if action == 'history':
        return history(root, versions)
    k.require(root == next(reversed(versions)), '当前是历史版本，请到「版本记录」打开最新版本继续')
    if action == 'submit':
        return submit(root, model, body.get('packet'))
    if action == 'prepare':
        return prepare(root, model, body.get('id'))
    if action == 'save-draft':
        return save_draft(root, model, body.get('id'), body.get('form'))
    if action == 'publish':
        return publish(root, model, body.get('id'), body.get('decision_sha256'))
    raise ValueError('未识别的审核操作')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['history', 'submit', 'prepare', 'publish'])
    parser.add_argument('delivery', type=Path)
    parser.add_argument('--feedback', type=Path)
    parser.add_argument('--review')
    args = parser.parse_args()
    if args.action == 'submit' and not args.feedback:
        parser.error('submit requires --feedback')
    if args.action in ('prepare', 'publish') and not args.review:
        parser.error('prepare and publish require --review')
    body = dict(id=args.review, packet=k.load(args.feedback) if args.feedback else None)
    print(k.encode(run(args.delivery, args.action, body)).decode('utf-8'))


if __name__ == '__main__':
    main()
