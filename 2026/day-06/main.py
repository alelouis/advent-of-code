from collections import deque

import networkx as nx


def bfs(G, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in G.neighbors(u):
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def grid_coords(G):
    corners = [n for n in G.nodes if G.degree(n) == 2]
    a = corners[0]
    da = bfs(G, a)
    b = min(corners[1:], key=lambda c: da[c])
    db = bfs(G, b)
    coords = {}
    for n in G.nodes:
        c = (da[n] - db[n] + 40) // 2
        coords[n] = (da[n] - c, c)
    return coords


def flip_and_rotate(p, k, flip, shift=(0, 0)):
    r, c = p
    if flip:
        c = -c
    for _ in range(k):
        r, c = c, -r
    return r + shift[0], c + shift[1]

lines = [line.strip() for line in open("input")]
G = nx.Graph()
for line in lines:
    source, targets = line.split('-')
    for t in targets.split(','):
        G.add_edge(source, t)

coords = grid_coords(G)
part1 = next(k for k, v in coords.items() if v == (20, 20))
print(part1)

fixed = {'1' : (47,30), '2': (29,59), '3': (56,35)}
target = '2026'

for flip in (False, True):
    for k in range(4):
        ar, ac = flip_and_rotate(coords['1'], k, flip)
        shift = (fixed['1'][0] - ar, fixed['1'][1] - ac)
        if all(flip_and_rotate(coords[n], k, flip, shift) == pos for n, pos in fixed.items()):
            part2 = flip_and_rotate(coords[target], k, flip, shift)
            print(f"{part2[0]},{part2[1]}")
