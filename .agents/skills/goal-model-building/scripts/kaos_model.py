"""Build, inspect, package and process feedback for the conceptual KAOS subset.

No model calls. Supplied judgments are evidence-bound authoring, not formal proof.
Legacy graph models keep their existing entrypoints and are never auto-converted.
"""
import argparse
import copy
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

SKILLS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(SKILLS / 'goal-extraction/scripts'))
import kaos_diagrams
import goal_presentation
import revision_diff
from kaos_diagrams import diagram_rows
from trace_candidates import trace, locate
from simple_candidates import validate as validate_extraction

SCHEMA = 'goalforge-kaos-1'
FEEDBACK = 'goalforge-simple-feedback-1'
SCHEMA2 = 'goalforge-kaos-2'
FEEDBACK2 = 'goalforge-simple-feedback-2'
RELATION_TYPES = {'specialization': '范围具体化', 'operationalization': '实现方式',
                  'contribution': '有助于', 'precedes': '过程先后'}
RELATION_STATUS = {'supported': '有依据的联系', 'proposed': '待确认联系', 'rejected': '已否定联系'}


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n').encode('utf-8')


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def object_hash(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8'))


def binding(model):
    return dict(model_id=model['model_id'], version=model['version'], sha256=object_hash(model))


def load(path):
    return json.loads(Path(path).read_bytes().decode('utf-8-sig'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_presentation(path):
    spec = load(path)
    require(isinstance(spec, dict), '目标表述文件格式错误')
    return spec


def string_list(value):
    return isinstance(value, list) and all(isinstance(s, str) and s.strip() for s in value)


def ids(items, key):
    require(isinstance(items, list), 'Expected array: ' + key)
    result = {}
    for item in items:
        identifier = item.get(key)
        require(isinstance(identifier, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}', identifier), 'Invalid ' + key)
        require(identifier not in result, 'Duplicate ' + key)
        result[identifier] = item
    return result


def decision_template(extraction_raw, judgments_raw, version=1):
    data = json.loads(extraction_raw.decode('utf-8-sig'))
    validate_extraction(data)
    require(version in {1, 2}, 'Unsupported decision version')
    result = dict(schema_version='goalforge-kaos-decisions-' + str(version),
                input_binding=dict(extraction_sha256=digest(extraction_raw), judgments_sha256=digest(judgments_raw)),
                groups=[], questions=[])
    if version == 2:
        result.update(relations=[], reassessments=[])
    return result


def build(extraction_raw, judgments_raw, source_raw, decision_raw, previous=None, feedback=None, migration=None):
    data = json.loads(extraction_raw.decode('utf-8-sig'))
    validate_extraction(data)
    source = source_raw.decode('utf-8')
    require(digest(source_raw) == data['document_hash'], 'Source hash mismatch')
    judgments = json.loads(judgments_raw.decode('utf-8-sig'))
    traced = trace(data, judgments, source, digest(extraction_raw))
    decisions = json.loads(decision_raw.decode('utf-8-sig'))
    require(decisions.get('schema_version') in {'goalforge-kaos-decisions-1', 'goalforge-kaos-decisions-2'}, 'Unsupported KAOS judgment schema')
    v2 = decisions['schema_version'] == 'goalforge-kaos-decisions-2'
    require(v2 or not any(k in decisions for k in ('relations', 'reassessments', 'migration_parent')), 'v1 cannot consume v2 judgments')
    require(decisions.get('input_binding') == dict(extraction_sha256=digest(extraction_raw), judgments_sha256=digest(judgments_raw)), 'Stale KAOS judgments')
    evidence, goals, issues = {}, [], []
    for c, t in zip(data['candidates'], traced['traces']):
        evidence_ids = []
        for e in t['submitted_evidence'] + t['located_evidence']:
            evidence[e['evidence_id']] = e
            evidence_ids.append(e['evidence_id'])
        require(c['candidate_id'] == t['target_id'], 'Trace target mismatch')
        goals.append(dict(goal_id=c['candidate_id'], statement=c['statement'], actor=c['actor'], conditions=c['context'],
                          origin=c['origin'], inference=c['inference'], support=t['support'], evidence_ids=list(dict.fromkeys(evidence_ids))))
        for item in t['issues']:
            issues.append(dict(target_type='goal', target_id=c['candidate_id'], message=item['reason'],
                               blocking=item['code'] in {'semantic_not_run', 'no_verified_basis', 'version_mismatch'}))
        if t['support']['label'] not in {'direct', 'inferred'}:
            issues.append(dict(target_type='goal', target_id=c['candidate_id'], message='原文尚不足以支持这项目标，或存在相反证据。', blocking=True))
    for q in data['review_questions']:
        for gid in q['candidate_ids'] or [data['document_id'] + '-goal-model']:
            issues.append(dict(target_type='goal' if q['candidate_ids'] else 'model', target_id=gid, message=q['question'], blocking=False))
    model = dict(schema_version=SCHEMA2 if v2 else SCHEMA, model_id=data['document_id'] + '-goal-model', version='v1', parent=None,
                 scope=dict(document_id=data['document_id'], coverage=data['coverage']),
                 goals=goals, refinement_groups=copy.deepcopy(decisions['groups']), evidence_index=list(evidence.values()),
                 issues=issues, limitations=list(dict.fromkeys(data['limitations'] + data['coverage']['omissions'] + data['conversion']['issues'])),
                 input_artifacts=[], review=dict(status='pending'), changes=[])
    if v2:
        model['relations'] = copy.deepcopy(decisions['relations'])
        model['source_binding'] = dict(sha256=digest(source_raw))
    # The explanation of a relationship may occur outside the goal quotations.
    # Locate those actual passages too, instead of showing an unrelated goal quote.
    segments = {s['source_id']: s for s in data['segments']}
    counter = 0
    for group in model['refinement_groups'] + model.get('relations', []):
        for quote in group.pop('evidence_quotes', []):
            require(isinstance(quote, dict), 'Invalid refinement quotation')
            counter += 1
            found = locate(quote, segments.get(quote.get('source_id')), source, data['document_hash'], counter)
            require(found['location_status'] == 'exact' and found['verification_scope'] == 'full_text', 'Refinement quotation must match actual source')
            found['evidence_id'] = 'K' + str(counter).zfill(4)
            model['evidence_index'].append(found)
            group['evidence_ids'] = [found['evidence_id']] + group.get('evidence_ids', [])
    for q in decisions.get('questions', []):
        require(isinstance(q, dict) and q.get('target_type') in ({'goal', 'group', 'relation', 'model'} if v2 else {'goal', 'group', 'model'}) and isinstance(q.get('message'), str) and q['message'].strip(), 'Invalid modeling question')
        model['issues'].append(dict(target_type=q['target_type'], target_id=q['target_id'], message=q['message'], blocking=False))
    if data['status'] != 'completed':
        model['limitations'].append('资料处理不完整，请核对范围与缺失部分。')
    for g in model['refinement_groups']:
        if g.get('status') != 'supported' or g.get('completeness') != 'complete':
            model['issues'].append(dict(target_type='group', target_id=g.get('group_id'), message='这组层级仍需确认，尚未作为成立的精化展示。', blocking=False))
    for relation in model.get('relations', []):
        if relation.get('status') == 'proposed':
            model['issues'].append(dict(target_type='relation', target_id=relation.get('relation_id'), message='这项联系尚待确认，不表示充分精化。', blocking=False))
    require(not (migration is not None and previous is not None), 'Migration and feedback revision are separate operations')
    if migration is not None:
        check_structure(migration)
        require(v2 and migration['schema_version'] == SCHEMA, 'Explicit migration is v1 to v2 only')
        require(decisions.get('migration_parent') == binding(migration), 'Migration parent binding mismatch')
        require(model['model_id'] == migration['model_id'] and model['goals'] == migration['goals'], 'Migration must keep the verified goal set; revise goals separately')
        model['parent'] = binding(migration)
        model['version'] = migration['version'] + '.kaos2'
        model['changes'] = [dict(kind='explicit_v1_migration', before_goals=migration['goals'],
                                before_groups=migration['refinement_groups'], before_relations=[],
                                note='旧关系不推定新类型；当前精化及联系按新版判断重新核验。')]
        omitted = sorted(target_ids(migration, 'group') - target_ids(model, 'group'))
        model['changes'][0]['removed_group_ids'] = omitted
        if omitted:
            model['issues'].append(dict(target_type='model', target_id=model['model_id'],
                message='升级后尚未重新编制的旧精化组：' + '、'.join(omitted) + '；旧判断保留在迁移快照中，请核对。', blocking=False))
    else:
        require('migration_parent' not in decisions, 'Migration judgments require --migrate-from')
    if previous is not None:
        require(feedback is not None, 'Revision requires actual feedback bound to the previous model')
        validate_feedback(feedback, previous, submitted=True)
        require(previous['schema_version'] == model['schema_version'], 'No automatic schema conversion; use explicit migration')
        require(model['model_id'] == previous['model_id'], 'Revision must retain the model identity')
        model['parent'] = binding(previous)
        model['version'] = previous['version'] + '.r1'
        model['changes'] = [dict(kind='rebuild_after_feedback', feedback_sha256=object_hash(feedback),
                                 before_goals=previous['goals'], before_groups=previous['refinement_groups'],
                                 removed_goal_ids=sorted(set(g['goal_id'] for g in previous['goals']) - set(g['goal_id'] for g in goals)))]
        if v2:
            affected = revision_dependencies(previous, model, feedback)
            reassessed = ids(decisions.get('reassessments', []), 'assessment_id')
            accounted_assessments = set()
            for item in reassessed.values():
                key = (item.get('target_type'), item.get('target_id'))
                require(key in affected and key not in accounted_assessments and isinstance(item.get('reason'), str) and item['reason'].strip(), 'Invalid or duplicate reassessment')
                accounted_assessments.add(key)
            require(affected <= accounted_assessments, 'Changed goals/relations or feedback require explicit group/relation reassessments: ' + str(sorted(affected - accounted_assessments)))
            model['changes'][0].update(before_relations=previous['relations'], reassessments=list(reassessed.values()),
                removed_relation_ids=sorted({r['relation_id'] for r in previous['relations']} - {r['relation_id'] for r in model['relations']}),
                removed_group_ids=sorted({g['group_id'] for g in previous['refinement_groups']} - {g['group_id'] for g in model['refinement_groups']}))
        # An omitted issue is not a resolution. Preserve every requested change
        # until the author explicitly accounts for it in this bound decision pack.
        dispositions = decisions.get('feedback_dispositions', [])
        require(isinstance(dispositions, list), 'Invalid feedback dispositions')
        targets = {(e['target_type'], e['target_id']): e for e in feedback['entries'] if e['decision'] != 'accept'}
        accounted = {}
        for item in dispositions:
            target = (item.get('target_type'), item.get('target_id'))
            require(target in targets and target not in accounted and item.get('status') in {'addressed', 'unresolved'}
                    and isinstance(item.get('reason'), str) and item['reason'].strip(), 'Invalid/unknown feedback disposition')
            accounted[target] = item
        model['changes'][0]['feedback_dispositions'] = dispositions
        for target, opinion in targets.items():
            if accounted.get(target, {}).get('status') != 'addressed':
                kind, identifier = target
                available = target_ids(model, kind)
                if identifier not in available:
                    kind, identifier = 'model', model['model_id']
                model['issues'].append(dict(target_type=kind, target_id=identifier,
                                            message='前轮意见尚待处理：' + opinion['comment'], blocking=False))
        if feedback['note'].strip():
            model['issues'].append(dict(target_type='model', target_id=model['model_id'], message='前轮整体补充（请核对）：' + feedback['note'], blocking=False))
    check_structure(model)
    return model


def target_ids(model, kind):
    return ({g['goal_id'] for g in model['goals']} if kind == 'goal' else
            {g['group_id'] for g in model['refinement_groups']} if kind == 'group' else
            {r['relation_id'] for r in model.get('relations', [])} if kind == 'relation' else
            {model['model_id']} if kind == 'model' else set())


def revision_dependencies(previous, model, feedback):
    def states(m):
        evidence = {e['evidence_id']: e for e in m['evidence_index']}
        return {g['goal_id']: dict(goal=g, evidence=[evidence[e] for e in g['evidence_ids']]) for g in m['goals']}
    old, new = states(previous), states(model)
    changed = {gid for gid in old if old[gid] != new.get(gid)}
    if previous['source_binding'] != model['source_binding']:
        changed.update(old)
    changed.update(e['target_id'] for e in feedback['entries'] if e['target_type'] == 'goal' and e['decision'] != 'accept')
    old_relations = {r['relation_id']: r for r in previous['relations']}
    new_relations = {r['relation_id']: r for r in model['relations']}
    def relation_state(m, r):
        evidence = {e['evidence_id']: e for e in m['evidence_index']}
        return dict(relation=r, evidence=[evidence[e] for e in r['evidence_ids']])
    relation_ids = {rid for rid, r in old_relations.items() if rid not in new_relations or
                    relation_state(previous, r) != relation_state(model, new_relations[rid]) or
                    changed.intersection([r['source_id'], r['target_id']])}
    relation_ids.update(r['relation_id'] for r in model['relations'] if changed.intersection([r['source_id'], r['target_id']]))
    relation_ids.update(e['target_id'] for e in feedback['entries'] if e['target_type'] == 'relation' and e['decision'] != 'accept')
    group_ids = {g['group_id'] for g in previous['refinement_groups'] + model['refinement_groups']
                 if changed.intersection([g['parent_id']] + g['child_ids']) or relation_ids.intersection(g.get('relation_ids', []))}
    group_ids.update(e['target_id'] for e in feedback['entries'] if e['target_type'] == 'group' and e['decision'] != 'accept')
    return ({('relation', rid) for rid in relation_ids if rid in new_relations} |
            {('group', gid) for gid in group_ids if gid in target_ids(model, 'group')})


def check_structure(model):
    require(model.get('schema_version') in {SCHEMA, SCHEMA2}, 'Use the correct versioned model tool')
    v2 = model['schema_version'] == SCHEMA2
    if v2:
        require(isinstance(model.get('source_binding'), dict) and isinstance(model['source_binding'].get('sha256'), str)
                and re.fullmatch(r'[a-f0-9]{64}', model['source_binding']['sha256']), 'v2 source binding required')
    require(v2 or 'relations' not in model, 'v1 cannot silently carry v2 relations')
    require(model.get('review') == {'status': 'pending'}, 'This builder cannot manufacture human acceptance')
    goals = ids(model['goals'], 'goal_id')
    groups = ids(model['refinement_groups'], 'group_id')
    evidence = ids(model['evidence_index'], 'evidence_id')
    relations = ids(model['relations'], 'relation_id') if v2 else {}
    require(not set(goals).intersection(groups), 'Goal and group IDs must be distinct')
    require(not (set(relations) & (set(goals) | set(groups))), 'Relation IDs must be distinct from goals/groups')
    for g in goals.values():
        require(isinstance(g.get('statement'), str) and g['statement'].strip(), 'Goal statement required')
        require(g.get('origin') in {'explicit', 'inferred'}, 'Only evidence-grounded goals enter this subset')
        require(g.get('actor') is None or isinstance(g['actor'], str), 'Invalid responsibility')
        require(string_list(g.get('conditions')), 'Invalid goal conditions')
        require(g.get('evidence_ids') and set(g['evidence_ids']).issubset(evidence), 'Goal evidence required')
    graph = {gid: [] for gid in goals}
    seen = set()
    for group in groups.values():
        parent, children = group.get('parent_id'), group.get('child_ids')
        require(parent in goals and string_list(children) and children, 'Group parent/members required')
        require(len(children) == len(set(children)) and parent not in children and set(children).issubset(goals), 'Invalid group members')
        require(group.get('kind') == 'and', 'Each group is one sufficient AND alternative; multiple groups encode OR alternatives')
        require(group.get('status') in {'supported', 'proposed'} and group.get('completeness') in {'complete', 'partial'}, 'Invalid refinement status')
        require(isinstance(group.get('rationale'), str) and group['rationale'].strip(), 'Refinement rationale required')
        require(string_list(group.get('assumptions')) and string_list(group.get('evidence_ids')), 'Group assumptions/evidence required')
        require(group['evidence_ids'] and set(group['evidence_ids']).issubset(evidence), 'Unknown or absent group evidence')
        key = (parent, tuple(sorted(children)))
        require(key not in seen, 'Duplicate refinement alternative')
        seen.add(key)
        for gid in children:
            graph[parent].append(gid)
        if active(group):
            require(all(goals[gid]['support']['label'] in {'direct', 'inferred'} for gid in [parent] + children), 'Supported refinement has unsupported goals')
    colors = {}
    def visit(gid):
        require(colors.get(gid) != 1, 'Refinement cycle')
        if colors.get(gid) == 2:
            return
        colors[gid] = 1
        for child in graph[gid]:
            visit(child)
        colors[gid] = 2
    for gid in goals:
        visit(gid)
    if v2:
        validate_relations(relations, goals, evidence)
        for group in groups.values():
            refs = group.get('relation_ids', [])
            require(string_list(refs) and len(refs) == len(set(refs)) and set(refs) <= set(relations), 'Invalid group relation dependencies')
            members = {group['parent_id'], *group['child_ids']}
            require(all({relations[r]['source_id'], relations[r]['target_id']} <= members for r in refs), 'Group relation dependency endpoints outside group')
            checks = group.get('checks', [])
            require(isinstance(checks, list), 'Invalid scenario checks')
            for item in checks:
                require(item.get('kind') in {'normal', 'exception'} and item.get('origin') in {'source', 'analysis_assumption'}
                        and item.get('outcome') in {'supports', 'counterexample', 'unknown'}
                        and all(isinstance(item.get(k), str) and item[k].strip() for k in ('scenario', 'rationale')), 'Invalid scenario check')
                if item['origin'] == 'source':
                    require(item.get('evidence_ids') and set(item['evidence_ids']) <= set(evidence), 'Source scenario requires evidence')
            if active(group):
                require(all(relations[r]['status'] == 'supported' for r in refs), 'Unconfirmed relation cannot support an established refinement')
                require({c['kind'] for c in checks} == {'normal', 'exception'} and all(c['outcome'] == 'supports' for c in checks), 'Established refinement requires normal/exception checks without unresolved counterexamples')
    for issue in model['issues']:
        require(issue.get('target_type') in ({'goal', 'group', 'relation', 'model'} if v2 else {'goal', 'group', 'model'}), 'Invalid issue kind')
        allowed = target_ids(model, issue['target_type'])
        require(issue.get('target_id') in allowed and isinstance(issue.get('message'), str) and issue['message'].strip(), 'Unknown issue target')
    return goals, groups, evidence


def validate_relations(relations, goals, evidence):
    seen = set()
    graphs = {kind: {gid: [] for gid in goals} for kind in ('specialization', 'operationalization', 'precedes')}
    for r in relations.values():
        a, b, kind = r.get('source_id'), r.get('target_id'), r.get('type')
        require(a in goals and b in goals and a != b, 'Invalid relation endpoints')
        require(kind in RELATION_TYPES and r.get('status') in RELATION_STATUS, 'Invalid relation type/status')
        require(string_list(r.get('conditions')) and string_list(r.get('assumptions')), 'Relation conditions/assumptions required')
        require(isinstance(r.get('rationale'), str) and r['rationale'].strip(), 'Relation rationale required')
        refs = r.get('evidence_ids')
        require(string_list(refs) and refs and len(refs) == len(set(refs)) and set(refs) <= set(evidence), 'Relation evidence required')
        require(any(evidence[e]['location_status'] == 'exact' and evidence[e]['evidence_role'] == 'supporting' for e in refs), 'Relation requires located basis evidence')
        key = (kind, a, b, tuple(sorted(r['conditions'])))
        require(key not in seen, 'Duplicate typed relation')
        seen.add(key)
        if r['status'] == 'supported':
            require(all(goals[gid]['support']['label'] in {'direct', 'inferred'} for gid in (a, b)), 'Supported relation has unsupported goals')
        if kind in graphs and r['status'] != 'rejected':
            graphs[kind][a].append(b)
    for kind, graph in graphs.items():
        state = {}
        def visit(gid):
            require(state.get(gid) != 1, 'Typed relation cycle: ' + kind)
            if state.get(gid) == 2:
                return
            state[gid] = 1
            for child in graph[gid]:
                visit(child)
            state[gid] = 2
        for gid in graph:
            visit(gid)


def active(group):
    return group['status'] == 'supported' and group['completeness'] == 'complete'


def read_artifacts(model, base):
    result = {}
    base = Path(base).resolve()
    for a in model['input_artifacts']:
        name = a['path']
        target = (base / name).resolve()
        require(name.startswith('attachments/') and base in target.parents and name not in result, 'Unsafe or duplicate attachment')
        raw = target.read_bytes()
        require(digest(raw) == a['sha256'], 'Attachment hash mismatch: ' + name)
        result[name] = raw
    return result


def inspect(model, base):
    check_structure(model)
    files = read_artifacts(model, base)
    required = ['extraction.json', 'judgments.json', 'source.txt', 'kaos-decisions.json']
    require(all('attachments/' + k in files for k in required), 'Missing proof attachments')
    migrated = bool(model['parent'] and model['changes'] and model['changes'][0]['kind'] == 'explicit_v1_migration')
    previous = json.loads(files['attachments/previous-model.json']) if model['parent'] and not migrated else None
    migration = json.loads(files['attachments/migration-model.json']) if migrated else None
    feedback = json.loads(files['attachments/review-feedback.json']) if previous is not None else None
    if previous is not None:
        require(binding(previous) == model['parent'], 'Previous model binding mismatch')
    if migration is not None:
        require(binding(migration) == model['parent'], 'Migration model binding mismatch')
    rebuilt = build(*(files['attachments/' + k] for k in required), previous=previous, feedback=feedback, migration=migration)
    keys = ['schema_version', 'model_id', 'version', 'parent', 'scope', 'goals', 'refinement_groups', 'evidence_index', 'issues', 'limitations', 'review', 'changes']
    if model['schema_version'] == SCHEMA2:
        keys.extend(['relations', 'source_binding'])
    for key in keys:
        require(model[key] == rebuilt[key], 'Model differs from actual source/judgments: ' + key)
    canonical = files['attachments/source.txt'].decode('utf-8')
    for e in model['evidence_index']:
        require(e['location_status'] == 'exact' and e['verification_scope'] == 'full_text' and e['source_version_status'] == 'verified', 'Unverified evidence location')
        require(type(e['start_char']) is int and type(e['end_char']) is int and 0 <= e['start_char'] < e['end_char'] <= len(canonical) and canonical[e['start_char']:e['end_char']] == e['quote'], 'Evidence quote mismatch')
    return dict(schema_version='goalforge-kaos-check-2' if model['schema_version'] == SCHEMA2 else 'goalforge-kaos-check-1', model=binding(model), structure='passed',
                independent_semantic='not_run', formal_proof='not_run', human='pending',
                readiness='blocked' if any(i['blocking'] for i in model['issues']) else 'reviewable',
                note='已核验结构、实际原文与版本绑定；精化充分性来自编制判断，未进行形式化证明。')


def validate_feedback(packet, model, submitted=False):
    expected = FEEDBACK2 if model['schema_version'] == SCHEMA2 else FEEDBACK
    require(packet.get('schema_version') == expected and packet.get('model') == binding(model), 'Feedback model/version/hash mismatch')
    require(packet.get('status') in {'draft', 'submitted'} and (not submitted or packet['status'] == 'submitted'), 'Submitted feedback required')
    goals, groups, _ = check_structure(model)
    require(isinstance(packet.get('entries'), list) and isinstance(packet.get('form_drafts'), dict) and isinstance(packet.get('note'), str), 'Invalid feedback content')
    seen = set()
    for entry in packet['entries']:
        require(isinstance(entry, dict), 'Invalid review entry')
        kind, target = entry.get('target_type'), entry.get('target_id')
        allowed = target_ids(model, kind)
        require(target in allowed and (kind, target) not in seen, 'Unknown/duplicate feedback target')
        seen.add((kind, target))
        require(entry.get('decision') in {'accept', 'modify', 'defer'} and isinstance(entry.get('comment'), str), 'Invalid decision')
        require(entry['decision'] == 'accept' or entry['comment'].strip(), 'Please explain the requested change/uncertainty')
    for key, draft in packet['form_drafts'].items():
        require(isinstance(draft, dict) and draft.get('target_type') in {'goal', 'group', 'relation', 'model'}, 'Invalid draft')
        allowed = target_ids(model, draft['target_type'])
        require(draft.get('target_id') in allowed and key == draft['target_type'] + ':' + draft['target_id'], 'Unknown draft target')
        require(draft.get('decision') in {'', 'accept', 'modify', 'defer'} and isinstance(draft.get('comment'), str), 'Invalid unfinished form')
    if submitted:
        require(not packet['form_drafts'], 'Unfinished forms: save entries or export a draft')
        require(packet['entries'] or packet['note'].strip(), 'No review opinions to submit')


def process_feedback(model, packet):
    validate_feedback(packet, model, submitted=True)
    affected_goals = {e['target_id'] for e in packet['entries'] if e['target_type'] == 'goal' and e['decision'] != 'accept'}
    affected_groups = {e['target_id'] for e in packet['entries'] if e['target_type'] == 'group' and e['decision'] != 'accept'}
    affected_groups.update(g['group_id'] for g in model['refinement_groups'] if affected_goals.intersection([g['parent_id']] + g['child_ids']))
    affected_relations = {e['target_id'] for e in packet['entries'] if e['target_type'] == 'relation' and e['decision'] != 'accept'}
    affected_relations.update(r['relation_id'] for r in model.get('relations', []) if affected_goals.intersection([r['source_id'], r['target_id']]))
    affected_groups.update(g['group_id'] for g in model['refinement_groups'] if affected_relations.intersection(g.get('relation_ids', [])))
    result = dict(schema_version='goalforge-kaos-revision-request-2' if model['schema_version'] == SCHEMA2 else 'goalforge-kaos-revision-request-1', model=binding(model), feedback_sha256=object_hash(packet),
                affected_goal_ids=sorted(affected_goals), affected_group_ids=sorted(affected_groups),
                opinions=packet['entries'], note=packet['note'], status='awaiting_reassessment' if affected_goals or affected_groups or affected_relations or packet['note'].strip() else 'opinions_recorded',
                next_step='依据原文处理意见；新目标重新绑定判断，精化组重新评估；assemble --previous --feedback 生成待审副本。',
                human_acceptance='not_inferred')
    if model['schema_version'] == SCHEMA2:
        result['affected_relation_ids'] = sorted(affected_relations)
    return result


def fresh(directory):
    directory = Path(directory)
    require(not directory.exists() or not any(directory.iterdir()), 'Use a fresh output directory; preserve comments and old versions')
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def markdown(model, with_svg=False, *, display=None):
    """Render a portable brief from the frozen model and its recorded evidence."""
    if display is None:
        display = goal_presentation.render(model)

    def title(gid):
        return plain(display[gid]['title'])

    def plain(value):
        return re.sub(r'([\\\x60*_{}\[\]<>()#+.!|&])', r'\\\1', ' '.join(str(value).split()))

    def link(identifier):
        fragment = quote(identifier, safe='')
        return f'[{plain(identifier)}](./goal-model.html#{fragment})'

    def items(label, values):
        for value in values:
            lines.append(f'- **{label}**　{plain(value)}')

    def sources(refs):
        locations = []
        for ref in refs:
            e = evidence[ref]
            loc = e.get('original_locator') or {}
            position = ' · '.join(f'{label} {plain(loc[key])}' for key, label in
                                  [('turn', '轮次'), ('page', '页码'), ('paragraph', '段落'),
                                   ('slide', '幻灯片'), ('line_start', '起始行'), ('line_end', '结束行')]
                                  if key in loc)
            locations.append(f'{plain(e["source_id"])}' + (f'（{position}）' if position else ''))
        if locations:
            lines.append('- **原文定位**　' + '、'.join(dict.fromkeys(locations)))

    goals = {g['goal_id']: g for g in model['goals']}
    evidence = {e['evidence_id']: e for e in model['evidence_index']}
    relations = model.get('relations', [])
    groups = model['refinement_groups']
    established = {}
    for group in groups:
        if active(group):
            established.setdefault(group['parent_id'], []).append(group)
    candidates = [group for group in groups if not active(group)]
    doc = plain(model['scope']['document_id'])
    direct = sum(g['support']['label'] == 'direct' for g in goals.values())
    inferred = sum(g['support']['label'] == 'inferred' for g in goals.values())
    shortcuts = ['[打开审核页](./goal-model.html)']
    if with_svg:
        shortcuts.append('[目标图 SVG](./goal-model.svg)')
        if 'relations' in model:
            shortcuts.append('[联系图 SVG](./goal-relations.svg)')
    lines = [f'# {doc} 目标模型', '',
             f'版本 {plain(model["version"])} · 待人工审核 · ' + ' · '.join(shortcuts), '',
             '## 模型概览', '',
             f'共 {len(goals)} 项目标，其中 {direct} 项有直接依据，{inferred} 项根据原文推断。']
    if 'relations' in model:
        lines.append(f'另记录 {len(relations)} 条[目标联系](./goal-model.html?view=links)。')
    lines += [f'共有 {sum(map(len, established.values()))} 组成立层级、{len(candidates)} 组候选层级。', '']
    if groups:
        lines += ['## 目标框架', '', '[打开交互框架图](./goal-model.html) · [查看精化依据](#目标层级)', '',
                  '| 上层目标 | 精化组 | 子目标 |', '| --- | --- | --- |']
        for group in groups:
            parent = group['parent_id']
            state = '成立' if active(group) else '待确认'
            operator = group['kind'].upper()
            children = '<br>'.join(f'{link(gid)} {title(gid)}' for gid in group['child_ids'])
            lines.append(f'| {link(parent)} {title(parent)} | '
                         f'{link(group["group_id"])} **{operator}** · {state} | {children} |')
        lines.append('')
        for parent, choices in established.items():
            if len(choices)>1:
                alternatives = ' OR '.join(link(g["group_id"]) for g in choices)
                lines += [f'{link(parent)} 的成立方案为 {alternatives}。', '']
        if candidates:
            lines += ['待确认的精化组仍需核对，不能据此认定子目标已足以实现上层目标。', '']
    checklist = {}
    for issue in sorted(model['issues'], key=lambda issue: not issue.get('blocking')):
        checklist.setdefault((issue['message'], bool(issue.get('blocking'))), {})[issue['target_id']] = None
    def question_table(entries):
        lines.extend(['| 需要核对的内容 | 对应记录 |', '| --- | --- |'])
        for (message, blocking), targets in entries:
            summary = ('**影响审核**　' if blocking else '') + plain(message)
            lines.append(f'| {summary} | {"、".join(map(link, targets))} |')
        lines.append('')

    questions = list(checklist.items())
    if questions:
        lines += ['## 优先确认', '']
        question_table(questions[:5])
        if len(questions) > 5:
            lines += [f'另有 {len(questions)-5} 条问题或状态提示，见[其余待确认事项](#其余待确认事项)。', '']
        lines += ['相同问题可涉及多个对象。点开编号分别查看原文和填写意见。', '']
    sections = ['目标清单'] + (['目标联系'] if relations else [])
    if groups:
        sections.append('目标层级')
    sections.append('资料范围')
    lines += [' · '.join(f'[{section}](#{section})' for section in sections), '', '## 目标清单', '']
    if not goals:
        lines += ['本次可读材料中未提取到目标。', '']
    for identifier, goal in goals.items():
        row = display[identifier]
        lines += [f'### {link(identifier)}　{title(identifier)}', '']
        label = {'direct': '原文直接支持', 'inferred': '根据原文推断',
                 'insufficient': '依据待补充'}.get(goal['support']['label'], '依据待核对')
        items('依据状态', [label + (' · ' + row['category'] + '型' if row['category'] else '')])
        items(row['label'], [row['description']])
        if row['description'] != goal['statement']:
            items('模型原句', [goal['statement']])
        if row['criterion']:
            items('达成标准', [row['criterion']])
        items('需求主体', [row['role']] if row['role'] else [])
        if goal['actor'] and goal['actor'] != row['role']:
            items('模型主体', [goal['actor']])
        items('适用条件', goal['conditions'])
        if goal.get('inference'):
            items('推断理由', [goal['inference']['reason']])
            items('推断假设', goal['inference'].get('assumptions', []))
        sources(goal['evidence_ids'])
        lines.append('')
    if relations:
        lines += ['## 目标联系', '', '联系不表示充分精化。箭头按每条联系的类型理解。', '']
        for status in ('proposed', 'rejected', 'supported'):
            subset = [r for r in relations if r['status'] == status]
            if not subset:
                continue
            lines += [f'### {RELATION_STATUS[status]}（{len(subset)}）', '']
            for r in subset:
                source, target = r['source_id'], r['target_id']
                endpoints = ' → '.join(f'{link(gid)} {title(gid)}'
                                       for gid in (source, target))
                lines += [f'**{link(r["relation_id"])}　{RELATION_TYPES[r["type"]]}**', '',
                          endpoints, '', plain(r['rationale']), '']
                items('适用条件', r['conditions'])
                items('分析假设', r['assumptions'])
                sources(r['evidence_ids'])
                lines.append('')
    if groups:
        lines += ['## 目标层级', '']
    if established:
        lines += ['### 成立层级', '']
        children = {c for subset in established.values() for g in subset for c in g['child_ids']}
        seen = set()

        def node(gid, indent=0):
            pad = '    ' * indent
            repeated = gid in seen
            lines.append(f'{pad}- {link(gid)} {title(gid)}'
                         + ('（同一目标的再次引用）' if repeated else ''))
            if repeated:
                return
            seen.add(gid)
            subset = established.get(gid, [])
            if len(subset) > 1:
                lines.append(f'{pad}    - **OR**')
                pad += '    '
                indent += 1
            for index, group in enumerate(subset, 1):
                option = f' · 方案 {index}' if len(subset) > 1 else ''
                lines.append(f'{pad}    - {link(group["group_id"])} · **{group["kind"].upper()}**{option}')
                for child in group['child_ids']:
                    node(child, indent + 2)

        for gid in goals:
            if gid not in children and gid in established:
                node(gid)
        lines.append('')
    for heading, subset in [('成立组依据', [g for g in groups if active(g)]), ('候选层级', candidates)]:
        if not subset:
            continue
        lines += [f'### {heading}', '']
        for group in subset:
            status = '有依据 · 完整' if active(group) else '待确认'
            lines += [f'**{link(group["group_id"])} · {group["kind"].upper()} · {status}**', '']
            parent = group['parent_id']
            lines.append(f'- **上层目标**　{link(parent)} {title(parent)}')
            lines.append('- **组内目标**　' + '、'.join(f'{link(gid)} {title(gid)}' for gid in group['child_ids']))
            items('判断理由', [group['rationale']])
            items('分析假设', group['assumptions'])
            sources(group['evidence_ids'])
            for check in group.get('checks', []):
                case = {'normal': '正常场景', 'exception': '异常场景'}[check['kind']]
                origin = {'source': '来自原文', 'analysis_assumption': '分析假设'}[check['origin']]
                outcome = {'supports': '在所述情形下支持', 'counterexample': '存在反例',
                           'unknown': '尚未确定'}[check['outcome']]
                items(f'{case}（{origin}，{outcome}）', [check['scenario'] + '　' + check['rationale']])
                sources(check.get('evidence_ids', []))
            lines.append('')
    if len(questions) > 5:
        lines += ['## 其余待确认事项', '']
        question_table(questions[5:])
    lines += ['## 资料范围', '']
    lines += ['- ' + plain(s) for s in model['limitations']] or ['本模型以交付包中的资料为审核范围。']
    lines += ['', '结构检查与人工审核分别记录。若阅读器无法打开本地相对链接，可在审核页搜索编号。', '']
    return '\n'.join(lines)


def _titles(model, display):
    rows = display if display is not None else goal_presentation.render(model)
    return {gid: item['title'] for gid, item in rows.items()}


def dag_layout(model, *, display=None):
    """Lay out the checked model without promoting candidate refinements."""
    check_structure(model)
    groups = [group for group in model['refinement_groups'] if active(group)]
    return kaos_diagrams.dag_layout(model, groups, titles=_titles(model, display))


def svg(model, compact=False, *, display=None):
    check_structure(model)
    established = [g for g in model['refinement_groups'] if active(g)]
    layout = kaos_diagrams.dag_layout(model, established, compact, include_candidates=True,
                                      titles=_titles(model, display))
    return kaos_diagrams.svg(model, layout)


def relations_svg(model, compact=False, *, display=None):
    check_structure(model)
    return kaos_diagrams.relations_svg(model, RELATION_TYPES, compact, titles=_titles(model, display))


def assemble(raws, output, previous=None, packet=None, migration=None):
    """Bind a build to the exact bytes that inspect() will replay."""
    result = build(*raws, previous=previous, feedback=packet, migration=migration)
    files = dict(zip(['extraction.json', 'judgments.json', 'source.txt', 'kaos-decisions.json'], raws))
    if previous is not None:
        files.update({'previous-model.json': encode(previous), 'review-feedback.json': encode(packet)})
    if migration is not None:
        files['migration-model.json'] = encode(migration)
    result['input_artifacts'] = [dict(path='attachments/' + name, sha256=digest(raw)) for name, raw in files.items()]
    out = fresh(output)
    for name, raw in files.items():
        target = out / 'attachments' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    (out / 'model-input.json').write_bytes(encode(result))
    return result


def package(model, base, output, report=None, with_svg=False, *, presentation=None, previous_presentation=None):
    actual = inspect(model, base)
    if report is not None:
        require(report == actual, 'Stale or forged inspection report')
    files = read_artifacts(model, base)
    assets = Path(__file__).resolve().parents[1] / 'assets'
    companion = Path(base) / goal_presentation.FILENAME
    if presentation is None and companion.is_file():
        presentation = load_presentation(companion)
    display = goal_presentation.render(model, presentation)
    if presentation is not None:
        files[goal_presentation.FILENAME] = encode(presentation)
    data = dict(model=model, binding=binding(model), report=actual, display=display,
                markdown=markdown(model, with_svg, display=display), svg=svg(model, display=display))
    if 'attachments/previous-model.json' in files and 'attachments/review-feedback.json' in files:
        previous = json.loads(files['attachments/previous-model.json'])
        comparison = revision_diff.compare(previous, model, json.loads(files['attachments/review-feedback.json']))
        old_file = Path(base) / 'attachments/previous-presentation.json'
        if previous_presentation is None and old_file.is_file():
            previous_presentation = load_presentation(old_file)
        if previous_presentation is not None:
            old = goal_presentation.render(previous, previous_presentation)
            revision_diff.compare_display(comparison, old, display)
            files['attachments/previous-presentation.json'] = encode(previous_presentation)
        data['comparison'] = comparison
        files['changes.json'] = encode(comparison)
        files['changes.md'] = revision_diff.markdown(comparison).encode('utf-8')
        data['markdown'] = data['markdown'].rstrip() + '\n\n[查看本轮修改对比和意见处理结果](changes.md)\n'
    data['compact_svg'] = svg(model, compact=True, display=display)
    if model['schema_version'] == SCHEMA2:
        data['relations_svg'] = relations_svg(model, display=display)
        data['compact_relations_svg'] = relations_svg(model, compact=True, display=display)
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    page = (assets / 'simple-viewer.html').read_text(encoding='utf-8')
    replacements = {'__CSS__': (assets / 'simple-viewer.css').read_text(encoding='utf-8'),
                    '__PAYLOAD__': payload,
                    '__CORE__': (assets / 'simple-core.js').read_text(encoding='utf-8'),
                    '__UI__': '\n'.join((assets / name).read_text(encoding='utf-8')
                                        for name in ('simple-viewer.js', 'review-cycle.js'))}
    require(all(page.count(token) == 1 for token in replacements), 'Unexpected viewer template placeholders')
    # Replace only tokens present in the original template. Inserted source text
    # and assets may legitimately contain the same literal strings.
    page = re.sub(r'__(?:CSS|PAYLOAD|CORE|UI)__', lambda match: replacements[match.group(0)], page)
    files['start-review.cmd'] = (assets / 'start-review.cmd').read_text(encoding='ascii').replace('\n', '\r\n').encode('ascii')
    files.update({'goal-model.json': encode(model), 'goal-model.md': data['markdown'].encode('utf-8'),
                  'goal-model.html': page.encode('utf-8'), 'attachments/inspection.json': encode(actual)})
    if with_svg:
        files['goal-model.svg'] = data['svg'].encode('utf-8')
        if model['schema_version'] == SCHEMA2:
            files['goal-relations.svg'] = data['relations_svg'].encode('utf-8')
    manifest = dict(schema_version='goalforge-kaos-delivery-2' if model['schema_version'] == SCHEMA2 else 'goalforge-kaos-delivery-1', model=binding(model), readiness=actual['readiness'], human='pending',
                    files=[dict(path=name, sha256=digest(raw)) for name, raw in files.items()])
    files['manifest.json'] = encode(manifest)
    out = fresh(output)
    for name, raw in files.items():
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode', required=True)
    p = sub.add_parser('template')
    p.add_argument('extraction', type=Path); p.add_argument('judgments', type=Path); p.add_argument('output', type=Path)
    p.add_argument('--schema-version', type=int, choices=(1, 2), default=2)
    p = sub.add_parser('upgrade-template')
    p.add_argument('model', type=Path); p.add_argument('output', type=Path)
    p = sub.add_parser('assemble')
    for name in ('extraction', 'judgments', 'source', 'decisions', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--previous', type=Path); p.add_argument('--feedback', type=Path)
    p.add_argument('--migrate-from', type=Path)
    p = sub.add_parser('inspect')
    p.add_argument('model', type=Path); p.add_argument('output', type=Path)
    p = sub.add_parser('presentation-template')
    p.add_argument('model', type=Path); p.add_argument('output', type=Path)
    p.add_argument('--reuse', type=Path)
    p = sub.add_parser('finalize')
    p.add_argument('model', type=Path); p.add_argument('report', type=Path); p.add_argument('output', type=Path)
    p.add_argument('--svg', action='store_true')
    p.add_argument('--presentation', type=Path)
    p = sub.add_parser('feedback')
    p.add_argument('model', type=Path); p.add_argument('feedback', type=Path); p.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.mode == 'template':
        result = decision_template(args.extraction.read_bytes(), args.judgments.read_bytes(), args.schema_version)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('xb') as handle:
            handle.write(encode(result))
    elif args.mode == 'upgrade-template':
        model = load(args.model)
        inspect(model, args.model.parent)
        require(model['schema_version'] == SCHEMA, 'upgrade-template accepts v1 only')
        files = read_artifacts(model, args.model.parent)
        result = decision_template(files['attachments/extraction.json'], files['attachments/judgments.json'], 2)
        result['migration_parent'] = binding(model)
        # Empty groups and relations require authoring, not automatic promotion.
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('xb') as handle:
            handle.write(encode(result))
    elif args.mode == 'assemble':
        require(bool(args.previous) == bool(args.feedback), 'Use --previous and --feedback together')
        require(not (args.migrate_from and args.previous), 'Do not mix migration and feedback revision')
        raws = [getattr(args, k).read_bytes() for k in ('extraction', 'judgments', 'source', 'decisions')]
        previous = load(args.previous) if args.previous else None
        packet = load(args.feedback) if args.feedback else None
        if previous is not None:
            inspect(previous, args.previous.parent)
        migration = load(args.migrate_from) if args.migrate_from else None
        if migration is not None:
            inspect(migration, args.migrate_from.parent)
        prior = args.previous.parent / goal_presentation.FILENAME if previous is not None else None
        old_spec = load_presentation(prior) if prior and prior.is_file() else None
        if old_spec is not None:
            goal_presentation.render(previous, old_spec)
        assemble(raws, args.output, previous, packet, migration)
        if old_spec is not None:
            (args.output / 'attachments/previous-presentation.json').write_bytes(encode(old_spec))
    elif args.mode == 'inspect':
        report = inspect(load(args.model), args.model.parent)
        with args.output.open('xb') as handle:
            handle.write(encode(report))
    elif args.mode == 'presentation-template':
        model = load(args.model)
        inspect(model, args.model.parent)
        template = goal_presentation.template(model, load_presentation(args.reuse) if args.reuse else None)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('xb') as handle:
            handle.write(encode(template))
    elif args.mode == 'finalize':
        model = load(args.model)
        spec = args.presentation or args.model.parent / goal_presentation.FILENAME
        if not args.presentation and not spec.is_file() and model['schema_version'] == SCHEMA2:
            parser.error('请先用 presentation-template 编制目标短名和需求描述，再用 --presentation 指定文件')
        result = package(model, args.model.parent, args.output, load(args.report), args.svg,
                         presentation=load_presentation(spec) if args.presentation else None)
        print(json.dumps(dict(readiness=result['readiness'], human=result['human'])))
    else:
        model, packet = load(args.model), load(args.feedback)
        inspect(model, args.model.parent)
        result = process_feedback(model, packet)
        out = fresh(args.output)
        (out / 'revision-request.json').write_bytes(encode(result))
        (out / 'review-feedback.json').write_bytes(encode(packet))
        (out / '修改说明.md').write_text('已记录审核意见。原模型未变；需重新判断后生成待审新版本。\n' + '\n'.join('- ' + (e['comment'] or '该项可以') for e in packet['entries']), encoding='utf-8')


if __name__ == '__main__':
    main()
