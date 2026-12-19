"""Offline vector diagrams for the two distinct views of a checked KAOS model."""
from collections import defaultdict
from html import escape
import re
import unicodedata
from urllib.parse import quote
import kaos_network
from goal_presentation import TYPES

MARGIN = 32
GAP = 16
CARD = 310
OR_HEIGHT = 24
OR_GAP = 12
INK = '#163332'
MUTED = '#4d6865'
TEAL = '#086856'
BLUE = '#355c94'
AMBER = '#995609'
RED = '#a04340'
SUPPORT = {'direct': ('原文直接支持', TEAL), 'inferred': ('根据原文推断', BLUE)}
STATUS = {
    'supported': ('有依据', TEAL, '#e5f5ef'),
    'proposed': ('待确认', AMBER, '#fff2d9'),
    'rejected': ('已否定', RED, '#fcebea'),
}


def _units(char):
    """Approximate advances in half-em units, reserving space for wide Latin glyphs."""
    if unicodedata.combining(char):
        return 0
    if char in 'WMwm@%&' or not char.isascii():
        return 2
    return 1.32 if char.isupper() else 1.15


def _wrap(paragraph, width):
    rows = []
    line, size = '', 0
    for token in re.findall(r'[A-Za-z0-9_]+|.', paragraph):
        parts = token if sum(map(_units, token)) > width else (token,)
        for part in parts:
            advance = sum(map(_units, part))
            closing = part in '。，、？！：；）】”’.,!?:;'
            if line and size + advance > width and not (closing and size <= width):
                rows.append(line.rstrip())
                line, size = '', 0
            if part.isspace() and not line:
                continue
            line += part
            size += advance
    if line:
        rows.append(line.rstrip())
    return rows


def diagram_rows(text, width=26):
    """Balance short final lines without splitting ordinary Latin words."""
    rows = []
    for paragraph in text.splitlines():
        lines = _wrap(paragraph, width)
        if len(lines) == 2 and len(paragraph) <= 26:
            # Prefer a phrase boundary when both halves fit the same card.
            options = []
            for i in range(3, len(paragraph)-2):
                left, right = paragraph[:i], paragraph[i:]
                if left[-1] != '的' and right[0] not in '（并且与' and right[:2] not in TYPES:
                    continue
                a, b = sum(map(_units, left)), sum(map(_units, right))
                if max(a, b) <= width and min(a, b) >= (a+b)*.28:
                    options.append((abs(a-b), [left, right]))
            if options:
                rows.extend(min(options)[1])
                continue
        if len(lines) > 1 and sum(map(_units, lines[-1])) < width * .45:
            target = sum(map(_units, paragraph)) / len(lines)
            for extra in (1, 3, 5):
                balanced = _wrap(paragraph, min(width, target+extra))
                if len(balanced) <= len(lines):
                    lines = balanced
                    break
        rows.extend(lines)
    return rows or ['']


def _text(x, y, label, size=16, color=INK, weight=400, anchor='start', limit=None):
    value = str(label)
    if limit and len(value) > limit:
        value = value[:limit-1] + '…'
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')


def _rect(x, y, width, height, fill, radius=0, stroke='none', css=''):
    return (f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" class="{css}"/>')


def _multiline(x, y, rows, size=16, step=24, color=INK):
    return ''.join(_text(x, y+i*step, row, size, color) for i, row in enumerate(rows))


def _record(kind, identifier, label, content, css, attributes=''):
    # Standalone files link to the colocated review page. The embedded viewer
    # handles activation itself, using exactly the same record identifiers.
    name = escape(f'{identifier} · {label}', quote=True)
    href = './goal-model.html#' + quote(identifier, safe='')
    return (f'<g class="record {css}" data-{kind}="{escape(identifier, quote=True)}" {attributes} '
            f'role="button" tabindex="0" aria-label="{name}"><title>{name}</title>'
            f'<a href="{href}" tabindex="-1">{content}</a></g>')


def _document(model, title, subtitle, width, height, body, compact=False, frame_bottom=None):
    doc = str(model['scope']['document_id'])
    version = str(model['version'])
    description = escape(f'{doc} · {version} · {title}。{subtitle}')
    offset = 120 if compact else 0
    header = [] if compact else [
        _rect(0, 0, width, 119, '#ffffff'),
        _rect(0, 118, width, 1, '#dae7e3'),
        _rect(MARGIN, 23, 23, 23, TEAL, 6),
        '<path d="M37 32l6.5-4 6.5 4-6.5 4zM37 37l6.5 4 6.5-4" fill="none" '
        'stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>',
        _text(MARGIN+31, 40, 'GoalForge', 17, TEAL, 700),
        _text(width-MARGIN, 39, f'{doc}   /   {version}   ·   待人工审核', 15, MUTED, 500, 'end',
              limit=(width-235)//16),
        _text(MARGIN, 92, title, 30, INK, 700),
        _text(width-MARGIN, 89, subtitle, 15, MUTED, 500, 'end'),
    ]
    return '\n'.join([
        f'<svg xmlns="http://www.w3.org/2000/svg" class="gf-diagram" width="{width}" height="{height-offset}" '
        f'viewBox="0 {offset} {width} {height-offset}" role="group" aria-label="{description}" '
        f'data-frame-bottom="{frame_bottom or height}" lang="zh-CN">',
        f'<title>{description}</title>',
        '<style>'
        'svg.gf-diagram:root{display:block;width:100%;height:auto;margin:auto;'
        + (f'max-width:{100*width/frame_bottom:.3f}vh;' if frame_bottom and frame_bottom<1000 else '') + '}'
        '.gf-diagram text{font-family:"Segoe UI","Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif}'
        '.gf-diagram a{text-decoration:none}'
        '.gf-diagram .record{cursor:pointer;outline:none}'
        '.gf-diagram .record:hover .frame,.gf-diagram .record:focus .frame,'
        '.gf-diagram .record.selected .frame{stroke:#147763;stroke-width:2.5}'
        '.gf-diagram .record.selected .frame{fill:#e7f6f0}'
        '.gf-diagram .root-node.selected .frame{fill:#07443f;stroke:#45b8a7}'
        '.gf-diagram .candidate-node.selected .frame{fill:#ffeac3;stroke:#a25b13}'
        '.gf-diagram .wire:hover .arrow,.gf-diagram .wire:focus .arrow,.gf-diagram .wire.selected .arrow{stroke-width:4}'
        '.gf-diagram .selected[data-status="rejected"] .frame{fill:#fff6f5;stroke:#a04340}'
        '.gf-diagram .selected[data-status="proposed"] .frame{fill:#fff9ee;stroke:#995609}'
        '</style>',
        _rect(0, 0, width, height, '#f5f8fa',css='paper'),
        *header,
        *body,
        '</svg>'
    ])


def _section(y, width, label, count, color):
    return ''.join([
        _rect(MARGIN, y+4, 5, 20, color, 2),
        _text(MARGIN+16, y+21, label, 19, INK, 650),
        _text(width-MARGIN, y+20, count, 15, color, 600, 'end'),
    ])


def _source_refs(record, evidence):
    """Use only locations belonging to this specific goal or relation."""
    sources, turns = [], []
    for eid in record['evidence_ids']:
        item = evidence[eid]
        loc = item.get('original_locator') or {}
        if str(loc.get('turn', '')).isdigit():
            turns.append(int(loc['turn']))
        for field, name in [('turn', '轮'), ('page', '页'), ('paragraph', '段'),
                            ('slide', '张'), ('line_start', '行')]:
            if field in loc:
                sources.append(f'第 {loc[field]} {name}')
                break
        else:
            sources.append(item['source_id'])
    sources = list(dict.fromkeys(sources))
    if not sources:
        return ''
    if len(turns) == len(record['evidence_ids']):
        turn_list = '、'.join(str(n) for n in sorted(set(turns)))
        if len(turn_list) <= 12:
            return f'第 {turn_list} 轮'
    if len('、'.join(sources)) > 11:
        return f'{len(record["evidence_ids"])} 段原文'
    return '、'.join(sources)


def _size_goal(node, width):
    lines = diagram_rows(node['label'], (width-38)/8)
    node.update(width=width, lines=lines, height=48+23*len(lines))


def _place_grid(nodes, keys, width, y, rank):
    # Balance the last rows rather than leaving a single narrow card at the end.
    available = width - 2*MARGIN
    cols = min(4, max(1, (available+GAP)//(CARD+GAP)))
    row_count = (len(keys)+cols-1)//cols
    cursor = 0
    for row in range(row_count):
        remaining = row_count-row
        count = (len(keys)-cursor+remaining-1)//remaining
        cell = min(475, (available-(count-1)*GAP)//count)
        chunk = [nodes[key] for key in keys[cursor:cursor+count]]
        for node in chunk:
            _size_goal(node, cell)
        height = max(node['height'] for node in chunk)
        for column, node in enumerate(chunk):
            node.update(x=MARGIN+column*(cell+GAP), y=y, height=height, rank=rank)
        y += height + GAP
        cursor += count
        rank += 1
    return y, rank


def _forest(nodes, edges):
    """Assign shared goals a single position at their deepest incoming rank."""
    incoming, outgoing = defaultdict(list), defaultdict(list)
    for edge in edges:
        incoming[edge['end']].append(edge)
        outgoing[edge['start']].append(edge)
    degree = {key: len(incoming[key]) for key in nodes if key in incoming or key in outgoing}
    roots = [key for key in degree if not degree[key]]
    queue = list(roots)
    for key in queue:
        parents = incoming[key]
        nodes[key]['rank'] = max((nodes[e['start']]['rank']+1 for e in parents), default=0)
        nodes[key]['shared'] = len(parents) > 1
        if parents:
            # Other parents still connect to the same card. Prefer a complete
            # group as layout parent if several sources occur on that rank.
            best = max(parents, key=lambda e: (nodes[e['start']]['rank'], not e['pending']))
            best['primary'] = True
        for edge in outgoing[key]:
            child = edge['end']
            degree[child] -= 1
            if not degree[child]:
                queue.append(child)
    if len(queue) != len(degree):
        raise ValueError('Refinement cycle in diagram')
    size = {}
    for key in reversed(queue):
        size[key] = 1+sum(size[e['end']] for e in outgoing[key] if e.get('primary'))
    roots.sort(key=lambda key: -size[key])
    return roots, outgoing, queue


def _place_hierarchy(nodes, edges, roots, outgoing, order, y):
    """Nest each subtree under its own parent instead of centering entire rows."""
    spans, layers, stacks = {}, defaultdict(list), {}
    gap = 22
    for key in reversed(order):
        node = nodes[key]
        layers[node['rank']].append(key)
        children = [spans[e['end']] for e in outgoing[key] if e.get('primary')]
        if node['kind'] == 'goal':
            _size_goal(node, (324 if len(children) > 1 or node['root'] else 272) if children else 242)
        # Pack terminal siblings onto rails. Keep shared goals in the first
        # row so incoming edges from other branches can still reach the top.
        if (node['kind'] != 'goal' and len(children)>4 and
                all(not outgoing[e['end']] for e in outgoing[key])):
            shared = sum(nodes[e['end']]['shared'] for e in outgoing[key] if e.get('primary'))
            stacks[key] = max(shared,min(4,(len(children)+2)//3))
            spans[key] = stacks[key]*280
        else:
            spans[key] = max(node['width'], sum(children)+gap*(len(children)-1))

    roots.sort(key=lambda key: -spans[key])
    gutters = [e for e in edges if nodes[e['end']]['rank'] > nodes[e['start']]['rank']+1]
    gap_roots = 52
    tree_width = sum(spans[key] for key in roots) + gap_roots*(len(roots)-1)
    width = tree_width + 2*MARGIN + len(gutters)*12
    left = (width - tree_width - len(gutters)*12)//2
    offsets = {}
    for key in roots:
        offsets[key] = left
        left += spans[key]+gap_roots
    for key in order:
        node = nodes[key]
        node['x'] = offsets[key] + (spans[key]-node['width'])//2
        children = [e['end'] for e in outgoing[key] if e.get('primary')]
        if key in stacks:
            children.sort(key=lambda child: not nodes[child]['shared'])
            for i, child in enumerate(children):
                row,col = divmod(i,stacks[key])
                offsets[child] = offsets[key]+col*280+24
                nodes[child]['stack_row'] = row
            continue
        block = sum(spans[c] for c in children)+gap*(len(children)-1)
        left = offsets[key]+(spans[key]-block)//2
        for child in children:
            offsets[child] = left
            left += spans[child]+gap

    for rank, keys in sorted(layers.items()):
        rows = defaultdict(list)
        for key in keys:
            rows[nodes[key].get('stack_row',0)].append(key)
        for row, members in sorted(rows.items()):
            if row:
                y += 15
            height = max(nodes[key]['height'] for key in members)
            for key in members:
                nodes[key].update(y=y, height=height)
            y += height
        if rank < len(layers)-1:
            branching = any(nodes[key].get('branch') for key in keys)
            multiple = any(len(outgoing[key]) > 1 for key in keys)
            y += (36 if multiple or rank % 2 else 19) + (OR_HEIGHT+OR_GAP if branching else 0)
            # Separate the horizontal runs of different groups meeting the
            # same child. A coincident line would look like an extra junction.
            if any(nodes[e['end']]['shared'] for key in keys for e in outgoing[key]):
                for lane, key in enumerate(keys):
                    for edge in outgoing[key]:
                        edge['track'] = 16+lane*12
                y += (len(keys)-1)*12
    for lane, edge in enumerate(gutters):
        edge['via'] = width-MARGIN-lane*12
    return width, y


def _place_components(nodes, edges, roots, outgoing, order, y):
    """Wrap independent trees into rows, keeping all paths of a shared goal together."""
    neighbors = defaultdict(list)
    for edge in edges:
        a,b = edge['start'],edge['end']
        neighbors[a].append(b)
        neighbors[b].append(a)
    seen, parts = set(), []
    for root in roots:
        if root in seen:
            continue
        connected = {root}
        queue = [root]
        for key in queue:
            for other in neighbors[key]:
                if other not in connected:
                    connected.add(other)
                    queue.append(other)
        seen.update(connected)
        members = [key for key in order if key in connected]
        links = [e for key in members for e in outgoing[key]]
        w,h = _place_hierarchy(nodes,links,[r for r in roots if r in connected],outgoing,members,0)
        parts.append((w,h,members,links))
    parts.sort(key=lambda p: -p[0])
    limit = max(1540,parts[0][0])
    rows = [[]]
    for part in parts:
        row = next((row for row in rows if sum(p[0] for p in row)+part[0] <= limit),None)
        if row is None:
            row = []
            rows.append(row)
        row.append(part)
    width = max(760,max(sum(p[0] for p in row) for row in rows))
    separators = []
    for i,row in enumerate(rows):
        if i:
            separators.append((MARGIN,y+24,width-MARGIN,y+24))
            y += 48
        height = max(p[1] for p in row)
        x = (width-sum(p[0] for p in row))//2
        for j,(w,h,members,links) in enumerate(row):
            if j:
                separators.append((x,y,x,y+height))
            for key in members:
                nodes[key]['x'] += x
                nodes[key]['y'] += y
            for edge in links:
                if 'via' in edge:
                    edge['via'] += x
            x += w
        y += height
    return width,y,separators


def _place_outline(nodes, roots, outgoing, y):
    """Reflow the same hierarchy as a narrow outline. Revisit shared goals by link."""
    width = max(398,276+17*max(node.get('rank',0) for node in nodes.values()))
    seen = set()
    def visit(key, depth, top):
        node = nodes[key]
        x = 16 + 17 * depth
        if key in seen:
            return top+38, dict(x=x, y=top, width=width-x-16, height=30, id=node['id'])
        seen.add(key)
        if node['kind'] == 'goal':
            _size_goal(node, width-x-16)
        node.update(x=x, y=top)
        top += node['height']+10
        if node.get('branch'):
            top += OR_HEIGHT+6
        for edge in outgoing[key]:
            top, ref = visit(edge['end'], depth+1, top)
            if ref:
                edge['ref'] = ref
        return top, None
    for key in roots:
        y, _ = visit(key, 0, y)
        y += 12
    return width, y-12, []


def dag_layout(model, groups, compact=False, *, include_candidates=False, titles=None):
    """The checked DAG contains only established groups. Dashed guides are optional."""
    nodes, edges, guides = {}, [], []
    active_ids = {g['group_id'] for g in groups}
    for goal in model['goals']:
        identifier = goal['goal_id']
        label = titles[identifier] if titles is not None else goal['statement']
        nodes['goal:'+identifier] = dict(kind='goal', id=identifier, label=label)
    by_parent = defaultdict(list)
    for group in model['refinement_groups'] if include_candidates else groups:
        by_parent[group['parent_id']].append(group)
    for parent, choices in by_parent.items():
        parent_key = 'goal:'+parent
        choices.sort(key=lambda g: g['group_id'] not in active_ids)
        established = sum(g['group_id'] in active_ids for g in choices)
        if established > 1:
            nodes[parent_key]['branch'] = 'OR'
        if established and established < len(choices):
            nodes[parent_key]['mixed'] = True
        for group in choices:
            identifier = group['group_id']
            pending = identifier not in active_ids
            kind = 'candidate' if pending else 'group'
            key = kind+':'+identifier
            nodes[key] = dict(kind=kind, id=identifier, label=group['kind'].upper(),
                              width=182 if pending else 132, height=32)
            destination = guides if pending else edges
            for start, end in [(parent_key,key)] + [(key,'goal:'+gid) for gid in group['child_ids']]:
                destination.append(dict(start=start, end=end, group_id=identifier, pending=pending))

    connectors = edges + guides
    roots, outgoing, order = _forest(nodes, connectors)
    for key in order:
        nodes[key]['root'] = key in roots
    width = 398 if compact else 1352
    y = 120 + (16 if compact else 24)
    separators = []
    if roots:
        if compact:
            width, y, separators = _place_outline(nodes, roots, outgoing, y)
        else:
            width, y, separators = _place_components(nodes, connectors, roots, outgoing, order, y)
    frame_bottom = y + 24 if roots else None
    loose = [key for key in nodes if 'rank' not in nodes[key]]
    sections = []
    if loose:
        y += 32 if roots else 0
        if roots:
            sections.append((y, '未参与精化的目标', f'{len(loose)} 项', BLUE))
            y += 42
        y, _ = _place_grid(nodes, loose, width, y, max((nodes[k]['rank'] for k in order),default=-1)+1)
    return dict(nodes=nodes, edges=edges, guides=guides, sections=sections, separators=separators,
                width=width, height=max(224, y+24), frame_bottom=frame_bottom, loose=loose,
                compact=compact)


def _fork_x(node, pending):
    x = node['x']+node['width']/2
    return x + ((68 if pending else -68) if node.get('mixed') else 0)


def _edge_path(edge, nodes, compact):
    parent, child = nodes[edge['start']], edge.get('ref') or nodes[edge['end']]
    pending = edge['pending']
    y1 = parent['y']+parent['height']
    if compact:
        x1, x2 = parent['x']+7, child['x']-2
        y2 = child['y'] + min(25,child['height']/2)
        path = f'M{x1} {y1} V{y2} H{x2}'
    else:
        x1, x2 = _fork_x(parent,pending), child['x']+child['width']/2
        if parent.get('branch') and not pending:
            y1 += OR_HEIGHT+OR_GAP
        y2 = child['y']-1
        if 'stack_row' in child and edge.get('primary'):
            x2, y2 = child['x']-1,child['y']+25
            path = f'M{x1} {y1} v{edge.get("track",16)} H{x2-14} V{y2} H{x2}'
        elif 'via' in edge:
            lane = edge['via']
            path = f'M{x1} {y1} v10 H{lane} V{y2-12} H{x2} V{y2}'
        elif abs(x2-x1) < 16:
            path = f'M{x1} {y1} L{x2} {y2}'
        else:
            mid = y1+edge['track'] if 'track' in edge else (y1+y2)/2
            turn = 7 if x2>x1 else -7
            path = (f'M{x1} {y1} V{mid-7} q0 7 {turn} 7 H{x2-turn} '
                    f'q{turn} 0 {turn} 7 V{y2}')
    key = 'candidate' if pending else 'group'
    color = '#b5752a' if pending else '#217866'
    dash = 'stroke-dasharray="5 4" ' if pending else ''
    marker = '' if compact or parent['kind']=='goal' else f'marker-end="url(#{key}Arrow)"'
    return (f'<path class="dag-edge {key}-edge" data-{key}-edge="{escape(edge["group_id"])}" '
            f'd="{path}" stroke="{color}" stroke-width="2" fill="none" {dash}{marker}/>')


def _junction(node):
    x, y, w, h = (node[key] for key in ('x','y','width','height'))
    pending = node['kind'] == 'candidate'
    color, fill, stroke = (AMBER,'#fff3de','#d6a255') if pending else (TEAL,'#def4ec','#73b8a8')
    status = '待确认' if pending else '已成立'
    label = node['label']+' · '+status
    content = (_rect(x,y,w,h,fill,16,stroke,'frame')
               + _text(x+37,y+21,node['id'],13,color,600,'middle',limit=7)
               + _rect(x+65,y+9,1,14,stroke)
               + _text(x+97,y+22,node['label'],16,color,750,'middle'))
    if pending:
        content += _text(x+w-32,y+21,status,13,color,600,'middle')
    return label, content


def svg(model, layout):
    nodes, width, compact = layout['nodes'], layout['width'], layout['compact']
    goals = {g['goal_id']: g for g in model['goals']}
    evidence = {e['evidence_id']: e for e in model['evidence_index']}
    questions = {i['target_id'] for i in model['issues'] if i['target_type'] == 'goal'}
    groups = sum(n['kind']=='group' for n in nodes.values())
    pending = sum(n['kind']=='candidate' for n in nodes.values())
    loose = set(layout['loose'])
    title = '目标模型框架' if groups or pending else '目标总览'
    summary = f'{len(goals)} 项目标   ·   {groups} 组成立精化   ·   {pending} 组候选精化'
    body = [_section(y, width, label, count, color) for y,label,count,color in layout['sections']]
    if not goals:
        body.append(_text(MARGIN, 176, '本次资料未提取到目标。', 17, MUTED))
    for x,y,x2,y2 in layout['separators']:
        body.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="#c7d6da" stroke-dasharray="3 6"/>')
    for kind, color in [('group','#217866'),('candidate','#b5752a')]:
        body.append(f'<defs><marker id="{kind}Arrow" markerWidth="5" markerHeight="5" refX="4.8" refY="2.5" '
                    f'orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="{color}"/></marker></defs>')
    connectors = layout['edges'] + layout['guides']
    body.extend(_edge_path(edge,nodes,compact) for edge in connectors)
    for edge in connectors:
        if 'ref' in edge:
            ref = edge['ref']
            content = _text(ref['x']+6,ref['y']+20,'↗ '+ref['id']+' · 共享目标',14,TEAL,600)
            body.append(_record('ref',ref['id'],'查看共享目标',content,'reference'))
    for key, node in sorted(nodes.items(), key=lambda item: (item[1]['y'], item[1]['x'])):
        kind, identifier = node['kind'], node['id']
        x, y, w, h = (node[name] for name in ('x','y','width','height'))
        if kind != 'goal':
            label, content = _junction(node)
        else:
            goal = goals[identifier]
            state, color = SUPPORT.get(goal['support']['label'], ('依据待核对', AMBER))
            source = _source_refs(goal, evidence)
            issue = identifier in questions
            root = node.get('root',False)
            label = ' · '.join(filter(None, [node['label'], state, source, '待确认' if issue else '',
                                            goal['statement'] if node['label'] != goal['statement'] else '']))
            fill, border = ('#0d5b55','#0d5b55') if root else ('#fff','#b9d0cf')
            if key in loose:
                border = '#d5e1e3'
            text_color = '#ffffff' if root else INK
            content = (_rect(x,y,w,h,fill,11,border,'frame')
                       + _text(x+16,y+25,identifier,14,'#c9f6e8' if root else color,700,limit=13)
                       + _text(x+w-16,y+24,source,12,'#cfebe6' if root else MUTED,500,'end',
                               limit=max(4,(w-42-min(13,len(identifier))*10)//12))
                       + _multiline(x+16,y+51,node['lines'],16,23,text_color))
            if node.get('branch'):
                cx = x+56 if compact else _fork_x(node,False)
                top = y+h+(6 if compact else OR_GAP)
                label += ' · OR'
                body.append(_rect(cx-1,y+h,2,top-y-h,BLUE)
                            + _rect(cx-23,top,46,OR_HEIGHT,BLUE,12)
                            + _text(cx,top+17,'OR',14,'white',700,'middle'))
        css = 'dag-node '+kind+'-node'
        if node.get('root'):
            css += ' root-node'
        if key in loose:
            css += ' loose-node'
        body.append(_record(kind,identifier,label,content,css))
    return _document(model,title,summary,width,layout['height'],body,compact,layout['frame_bottom'])


def _endpoint(goal, x, y, width, height, lines, target=False):
    """The shaded destination can be shared by multiple labelled incoming paths."""
    bg, border = ('#edf6f3','#c3dcd3') if target else ('white','#d1e1dd')
    top = y + (height-24*len(lines)) / 2
    return (_rect(x, y, width, height, bg, 10, border, 'frame')
            + _text(x+16, top, goal['goal_id'], 15, TEAL, 650, limit=24)
            + _multiline(x+16, top+25, lines))


def _link_record(record, start, end, label, content):
    identifier, state = record['relation_id'], record['status']
    attributes = (f'data-source="{escape(record["source_id"])}" data-target="{escape(record["target_id"])}" '
                  f'data-type="{record["type"]}" data-status="{state}"')
    description = (f'{STATUS[state][0]} · {start["goal_id"]} {start["statement"]} · '
                   f'{label} · {end["goal_id"]} {end["statement"]}')
    return _record('relation',identifier,description,content,'link-row',attributes)


def _compact_link(record, start, end, label, y, evidence):
    """Keep both endpoints together when a horizontal row would be too small to read."""
    status, color, fill = STATUS[record['status']]
    first = diagram_rows(start['title'], 33)
    last = diagram_rows(end['title'], 33)
    height = 48 + 24*len(first)
    bottom = 48 + 24*len(last)
    middle = y+height+33
    path = f'M{MARGIN+24} {middle-33} v58'
    tip = 'm-5 -5 l10 10 m0 -10 l-10 10' if record['status'] == 'rejected' else 'm-5 -5 l5 6 5 -6'
    dash = {'proposed':'7 5', 'rejected':'2 5', 'supported':'none'}[record['status']]
    content = (_endpoint(start,MARGIN,y,CARD,height,first)
               + f'<path d="{path}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>'
               + f'<path d="M{MARGIN+24} {middle+25} {tip}" stroke="{color}" stroke-width="2" fill="none"/>'
               + _rect(MARGIN+44,middle-23,CARD-44,46,fill,8)
               + _text(MARGIN+54,middle-4,f'{label} · {status}',15,color,650)
               + _text(MARGIN+54,middle+15,record['relation_id'],13,color,600,limit=10)
               + _text(MARGIN+CARD-10,middle+15,_source_refs(record,evidence),13,MUTED,400,'end')
               + _endpoint(end,MARGIN,middle+33,CARD,bottom,last,True))
    return _link_record(record,start,end,label,content), middle+33+bottom+24


def _relation_row(record, start, end, height, y, port, lines, evidence, relation_types):
    """Label each edge independently, even when the right-hand endpoint is shared."""
    left, right = 436, 700
    mid = (left+right)//2
    center = y+height/2
    kind, state, identifier = record['type'], record['status'], record['relation_id']
    _, color, fill = STATUS[state]
    label = relation_types[kind]
    dash = {'proposed':'7 5','rejected':'2 5','supported':'none'}[state]
    content = _endpoint(start, MARGIN, y, left-MARGIN, height, lines)
    content += f'<path d="M{left} {center} H{mid-72}" stroke-width="2" stroke="{color}" stroke-dasharray="{dash}"/>'
    content += (f'<path d="M{mid+72} {center} C{right-28} {center} {right-35} {port} {right-12} {port}" '
                f'fill="none" stroke-width="2" stroke="{color}" stroke-dasharray="{dash}"/>')
    if state == 'rejected':
        content += (f'<path d="M{right-17} {port-6} l12 12 m0 -12 l-12 12" '
                    f'stroke-width="2.5" stroke="{color}" fill="none"/>')
    else:
        content += f'<path d="M{right-13} {port-5} l10 5 -10 5Z" fill="{color}"/>'
    content += (_text(mid,center-27,identifier,14,color,650,'middle',limit=15)
                + _rect(mid-72,center-17,144,34,fill,17)
                + _text(mid,center+5,label if state != 'rejected' else label+' · 已否定',15,color,650,'middle')
                + _text(mid,center+38,_source_refs(record,evidence),13,MUTED,400,'middle'))
    return _link_record(record,start,end,label,content)


LINK_COLORS = {'specialization':'#ad5d1b','operationalization':'#2d65ba',
               'contribution':'#118170','precedes':'#8150ad'}


def _network(model, relation_types, width, y, body, goals):
    """Summary of supported links. Every link also has a full row below the map."""
    links = [r for r in model['relations'] if r['status']=='supported']
    if not links:
        return y
    card = kaos_network.CARD_WIDTH
    # Reserve a final full-width punctuation mark at line breaks.
    labels = {key:diagram_rows(goal['title'], (card-40)/8.5) for key,goal in goals.items()}
    heights = {key:36+22*len(lines) for key,lines in labels.items()}
    w, h, coords, chains = kaos_network.layout(links, heights)
    body.append(_section(y,width,'有依据的联系',f'{len(links)} 条',TEAL))
    legend = []
    net = []
    for index, (kind, color) in enumerate(LINK_COLORS.items()):
        x = width-735 + index*152
        legend.append(_rect(x,y+13,24,3,color,1)+_text(x+32,y+20,relation_types[kind],14,color,600))
        net.append(f'<defs><marker id="net-{kind}" markerWidth="5" markerHeight="5" refX="5" refY="2.5" '
                   f'orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="{color}"/></marker></defs>')
    body.extend(legend)
    y += 35
    # Give every incoming/outgoing arrow its own port, including parallel types.
    ports = defaultdict(list)
    for rid, chain in chains.items():
        for key, neighbor in [(chain[0],chain[1]), (chain[-1],chain[-2])]:
            ports[key,coords[neighbor][0]>coords[key][0]].append((coords[neighbor][1],rid))
    def port(key, other, rid):
        x,center = coords[key]
        right = coords[other][0] > x
        peers = sorted(ports[key,right])
        i = peers.index((coords[other][1],rid))
        step = min(20,(heights[key]-18)/len(peers))
        return x+(card if right else 0),center+(i-(len(peers)-1)/2)*step
    for link in links:
        rid, kind = link['relation_id'], link['type']
        chain = chains[rid]
        x, cy = port(chain[0],chain[1],rid)
        d = f'M{x} {cy}'
        sign = 1 if coords[chain[0]][0]<coords[chain[-1]][0] else -1
        for key in chain[1:]:
            if key == chain[-1]:
                dest, ny = port(key,chain[-2],rid)
                dest -= sign*2
            else:
                left, ny = coords[key]
                dest = left if sign>0 else left+card
            mid = (x+dest)/2
            d += f' C{mid} {cy} {mid} {ny} {dest} {ny}'
            if key != chain[-1]:
                x, cy = dest+sign*card, ny
                d += f' H{x}'
        stroke = LINK_COLORS[kind]
        content = (f'<path d="{d}" stroke="transparent" stroke-width="18" fill="none"/>'
                   f'<path d="{d}" class="arrow" stroke="{stroke}" stroke-width="2.8" '
                   f'fill="none" marker-end="url(#net-{kind})"/>')
        label = f'{chain[0]} · {relation_types[kind]} · {chain[-1]}'
        attrs = (f'data-source="{escape(chain[0])}" data-target="{escape(chain[-1])}" '
                 f'data-type="{kind}" data-status="supported"')
        net.append(_record('wire',rid,label,content,'wire',attrs))
    for key, goal in goals.items():
        if key not in coords:
            continue
        x, center = coords[key]
        top = center-heights[key]/2
        content = (_rect(x,top,card,heights[key],'#fff',10,'#b9d0cf','frame')
                   + _text(x+12,top+21,key,15,TEAL,700,limit=16)
                   + _multiline(x+12,top+44,labels[key],17,22))
        net.append(_record('endpoint',key,goal['statement'],content,'endpoint'))
    height = round(width*h/w)
    body.append(f'<svg class="network" x="0" y="{y}" width="{width}" height="{height}" data-detail-top="{y+height+30}" '
                f'viewBox="0 0 {w} {h}" aria-label="有依据的联系网络">' + ''.join(net) + '</svg>')
    y += height
    body.append(_text(MARGIN,y+20,'箭头表示目标联系，不表示充分精化。待确认和已否定的联系见下方明细。',15,MUTED))
    return y+54


def relations_svg(model, relation_types, compact=False, *, titles=None):
    """Group incoming links by their actual destination and review status."""
    goals = {g['goal_id']: dict(g, title=titles[g['goal_id']] if titles is not None else g['statement'])
             for g in model['goals']}
    evidence = {e['evidence_id']: e for e in model['evidence_index']}
    relations = model.get('relations', [])
    incoming = {status: defaultdict(list) for status in STATUS}
    for relation in relations:
        incoming[relation['status']][relation['target_id']].append(relation)
    width, y = (CARD+2*MARGIN if compact else 1136), 143
    body, totals = [], []
    if not compact:
        y = _network(model, relation_types, width, y, body, goals)
    overview_bottom = y-50 if not compact and y>143 else None
    for state, endpoints in incoming.items():
        count = sum(len(items) for items in endpoints.values())
        label, color, _ = STATUS[state]
        totals.append(f'{label} {count}')
        if not count:
            continue
        body.append(_section(y,width,label+'的联系',f'{count} 条',color))
        y += 44
        for target, records in endpoints.items():
            end = goals[target]
            if compact:
                for record in records:
                    content, y = _compact_link(record, goals[record['source_id']], end,
                                               relation_types[record['type']], y, evidence)
                    body.append(content)
                continue
            target_lines = diagram_rows(end['title'], 44)
            rows = [diagram_rows(goals[r['source_id']]['title'], 44) for r in records]
            heights = [max(98, 48+24*len(lines)) for lines in rows]
            total = sum(heights) + (len(heights)-1)*10
            required = 48 + 24*len(target_lines)
            if total < required:
                heights[-1] += required-total
                total = required
            target_height = max(required, 98, 38+len(records)*20)
            top = y+(total-target_height)/2
            content = _endpoint(end,700,top,404,target_height,target_lines,True)
            body.append(_record('destination',target,end['statement'],content,'destination',
                                f'data-status="{state}"'))
            for index, (r, lines, height) in enumerate(zip(records, rows, heights), 1):
                port = top + index*target_height/(len(records)+1)
                body.append(_relation_row(r,goals[r['source_id']],end,height,y,port,lines,evidence,relation_types))
                y += height+10
            y += 10
        y += 8
    if not relations:
        body.append(_text(MARGIN, 176, '当前模型尚未记录目标联系。', 17, MUTED))
    return _document(model,'目标联系','   ·   '.join(totals),width,max(224,y+4),body,compact,overview_bottom)
