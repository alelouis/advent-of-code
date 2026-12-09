def compute_print_time(pcb):
    total_time = 0
    for coord, tile in pcb.items():
        position_factor = int(1 + coord.real + 1000 * coord.imag)
        base_time = print_time[tile]
        tile_time = base_time * position_factor
        total_time += tile_time
    return total_time

def get_tile(pos, pcb):
    if pos not in pcb:
        return '#'
    else:
        return pcb[pos]

def is_compatible(source, target):
    return all(a == b for a, b in zip(source, target) if a != -1)

def side(candidates, idx):
    opens = {compatibility[tile][idx] for tile in candidates}
    return opens.pop() if len(opens) == 1 else -1

def get_compatible_tiles(trace_coord, pcb):
    above = get_tile(trace_coord - 1, pcb)
    right = get_tile(trace_coord + 1j, pcb)
    below = get_tile(trace_coord + 1, pcb)
    left  = get_tile(trace_coord - 1j, pcb)
    trace_compat = (
        side(above, 2),
        side(right, 3),
        side(below, 0),
        side(left, 1)
    )
    return ''.join(tile for tile in pcb[trace_coord] if is_compatible(trace_compat, compatibility[tile]))

def get_open(coord, tile):
    return [coord + d for d, o in zip(directions, compatibility[tile]) if o == 1]

def other_end(p, pcb):
    done = [q for q in (p + d for d in directions) if len(get_tile(q, pcb)) == 1 and p in get_open(q, get_tile(q, pcb))]
    if len(done) != 1:
        return None
    a, b = p, done[0]
    while len(pcb[b]) == 1:
        a, b = b, [q for q in get_open(b, pcb[b]) if q != a][0]
    return b

directions = (-1, 1j, 1, -1j)

compatibility = {
    '|' : (1, 0, 1, 0),
    '-' : (0, 1, 0, 1),
    'F' : (0, 1, 1, 0),
    '7' : (0, 0, 1, 1),
    'L' : (1, 1, 0, 0),
    'J' : (1, 0, 0, 1),
    '#' : (0, 0, 0, 0),
}

print_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
}

lines = [l.strip() for l in open('input')]

pcb = dict()
for idx_row, row in enumerate(lines):
    for idx_col, col in enumerate(row):
        pcb[idx_row + 1j*idx_col] = '|-F7LJ' if col == '.' else col

for part in 1, 2:
    prev = {}
    while prev != pcb:
        prev = dict(pcb)
        for trace_coord in pcb:
            if len(pcb[trace_coord]) == 1:
                continue
            pcb[trace_coord] = get_compatible_tiles(trace_coord, pcb)
            if part == 2:
                b = other_end(trace_coord, pcb)
                pcb[trace_coord] = ''.join(tile for tile in pcb[trace_coord] if b not in get_open(trace_coord, tile))

    print(compute_print_time({k: v if len(v) == 1 else '#' for k, v in pcb.items()}))
