import networkx as nx
import heapq
from itertools import count
from collections import defaultdict

def construct_graph(field):
    G = nx.Graph()
    field_pos = {idx_row + 1j * idx_col : col for idx_row, row in enumerate(field) for idx_col, col in enumerate(row)}
    for tile_pos, tile in field_pos.items():
        if tile != "#":
            neighbors = [tile_pos + d for d in dirs if field_pos[tile_pos + d] != "#"]
            for n_pos in neighbors:
                G.add_node(tile_pos, tile=tile)
                G.add_node(n_pos, tile=field_pos[n_pos])
                G.add_edge(tile_pos, n_pos)
    return G

def dij(subgraph, start, end, part, heuristic):
    g_scores = defaultdict(lambda: float("inf"))
    g_scores[start], predecessors= 0, {start: None}
    tie_breaker = count()
    priority_queue = [(heuristic(start, end), next(tie_breaker), 0, start)]
    while priority_queue:
        f_score, _, g, pos = heapq.heappop(priority_queue)
        if (part == 2) & (pos == end): break
        if g > g_scores[pos]: continue
        for step in dirs_dict:
            if part == 1:
                if (neigh := pos + dirs_dict[step]) not in subgraph:
                    continue
            if part == 2:
                neigh = tuple((pos[i] + dirs_dict[step]) if pos[i] + dirs_dict[step] in subgraph[i] else pos[i] for i in range(len(pos)))
            try_g = g + 1
            if try_g < g_scores[neigh]:
                g_scores[neigh], predecessors[neigh] = try_g, pos
                f_score = try_g + heuristic(neigh, end)
                heapq.heappush(priority_queue, (f_score, next(tie_breaker), try_g, neigh))
    return g_scores


fields = [l.split("\n") for l in open("input").read().split("\n\n")]
dirs, dirs_dict, part1, part2 = [-1j, 1, 1j, -1], {"U": -1j, "R": 1, "D": 1j, "L": -1}, 1, 1

for field in fields:
    subgraph_distances, field_score = {}, 0,
    G = construct_graph(field)
    subgraphs = [G.subgraph(c) for c in nx.connected_components(G)]
    robots = tuple(next(n for n, attr in sg.nodes(data=True) if attr.get("tile") == "@") for sg in subgraphs)
    shelters = tuple(next(n for n, attr in sg.nodes(data=True) if attr.get("tile") == "S")for sg in subgraphs)

    # Part 1
    for idx_sub, (subgraph, robot, shelter) in enumerate(zip(subgraphs, robots, shelters)):
        subgraph_distances[idx_sub] = dij(
            set(subgraph.nodes),
            shelter,
            robot,
            part = 1,
            heuristic = lambda pos, end: 0
        )
        field_score += subgraph_distances[idx_sub][robot]
    part1 *= field_score

    # Part 2
    robots_shelters_distances = dij(
        [set(s.nodes) for s in subgraphs],
        robots,
        shelters,
        part = 2,
        heuristic = lambda pos, end: max(
            subgraph_distances[i][pos[i]] for i in range(len(subgraphs))
        ),
    )
    part2 *= robots_shelters_distances[tuple(shelters)]

print(part1, part2)