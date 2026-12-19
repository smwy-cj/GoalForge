"""Offline left-to-right layout of typed links, independent of refinement ranks."""
from collections import defaultdict

CARD_WIDTH = 210
GAP = 56
GUTTER = 22


def _rank(nodes, pairs):
    # Ordinary links, unlike refinements, may form cycles. Break ties for
    # placement only. Arrows are always drawn in the original direction.
    before = {key: set() for key in nodes}
    after = {key: set() for key in nodes}
    for source, target in pairs:
        after[source].add(target)
        before[target].add(source)
    order = []
    remaining = dict.fromkeys(nodes)
    while remaining:
        key = min(remaining, key=lambda k: len(before[k] & remaining.keys()))
        order.append(key)
        del remaining[key]
    levels = {}
    for key in order:
        neighbors = before[key] | after[key]
        levels[key] = max((levels[n]+1 for n in neighbors if n in levels), default=0)
    # Place a source near its first destination, without stretching a chain.
    for key in reversed(order):
        neighbors = before[key] | after[key]
        if levels[key] == 0 and neighbors:
            levels[key] = min(levels[n] for n in neighbors)-1
    return levels


def _component(keys, links, heights):
    pairs = [(r['source_id'],r['target_id']) for r in links]
    levels = _rank(keys,pairs)
    columns = [[] for _ in range(max(levels.values())+1)]
    left, right = defaultdict(list), defaultdict(list)
    for key in keys:
        columns[levels[key]].append(key)
    chains = {}
    for link, (start,end) in zip(links,pairs):
        rid = link['relation_id']
        a,b = sorted([start,end],key=levels.get)
        route = [a]
        # Reserve a clear channel through intermediate columns for long links.
        for level in range(levels[a]+1,levels[b]):
            waypoint = (rid,level)
            columns[level].append(waypoint)
            route.append(waypoint)
        route.append(b)
        for u,v in zip(route,route[1:]):
            left[v].append(u)
            right[u].append(v)
        chains[rid] = route if a == start else route[::-1]

    # Barycentric sweeps reduce crossings without depending on hash iteration order.
    def sweep(rows, incoming):
        previous = {}
        for row in rows:
            def barycenter(key):
                connected = incoming[key]
                return sum(previous[n] for n in connected)/len(connected) if connected else .5
            row.sort(key=barycenter)
            previous = {key:(i+.5)/len(row) for i,key in enumerate(row)}
    for _ in range(3):
        sweep(columns,left)
        sweep(reversed(columns),right)

    sizes = [sum(heights.get(key,12) for key in row)+14*(len(row)-1) for row in columns]
    height = max(sizes)
    positions = {}
    for level, row in enumerate(columns):
        y = (height-sizes[level])/2
        for key in row:
            h = heights.get(key,12)
            positions[key] = (level*(CARD_WIDTH+GAP),y+h/2)
            y += h+14
    width = len(columns)*(CARD_WIDTH+GAP)-GAP
    return width,height,positions,chains


def layout(links, heights):
    """Pack independent components into rows. Isolates have no supported links."""
    neighbors = defaultdict(list)
    for r in links:
        a,b = r['source_id'],r['target_id']
        neighbors[a].append(b)
        neighbors[b].append(a)
    seen = set()
    blocks = []
    for start in neighbors:
        if start in seen:
            continue
        queue = [start]
        seen.add(start)
        for key in queue:
            for other in neighbors[key]:
                if other not in seen:
                    queue.append(other)
                    seen.add(other)
        keys = set(queue)
        records = [r for r in links if r['source_id'] in keys]
        blocks.append(_component(queue,records,heights))
    blocks.sort(key=lambda item: -item[0]*item[1])
    limit = max(3*(CARD_WIDTH+GAP)-GAP,max(block[0] for block in blocks))
    positions, chains = {}, {}
    x = y = row_height = width = 0
    for w,h,coords,routes in blocks:
        if x and x+w > limit:
            y += row_height + GUTTER*2
            x = row_height = 0
        for key, (pos,center) in coords.items():
            positions[key] = (GUTTER+x+pos,GUTTER+y+center)
        chains.update(routes)
        row_height = max(h,row_height)
        width = max(width,x+w)
        x += w+GAP
    return width+2*GUTTER, y+row_height+2*GUTTER, positions, chains
