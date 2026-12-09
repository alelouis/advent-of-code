from collections import deque

def compute_print_time(pcb):
    total_time = 0
    for coord, tile in pcb.items():
        position_factor = int(1 + coord.real + 1000 * coord.imag)
        base_time = print_time[tile]
        tile_time = base_time * position_factor
        total_time += tile_time
    return total_time

def show_pcb(pcb):
    for idx_row in range(pcb_rows):
        for idx_col in range(pcb_cols):
            print(pcb[idx_row + 1j * idx_col], end="")
        print()

def get_tile(pos, pcb):
    if pos not in pcb:
        return '#'
    else:
        return pcb[pos]


def is_compatible(source, target):
    return all(a == b for a, b in zip(source, target) if a != -1)

# (above, right, below, left), 1 OK, 0 NOK, -1 MAYBE
compatibility = {
    '|' : (1, 0, 1, 0),
    '-' : (0, 1, 0, 1),
    'F' : (0, 1, 1, 0),
    '7' : (0, 0, 1, 1),
    'L' : (1, 1, 0, 0),
    'J' : (1, 0, 0, 1),
    '#' : (0, 0, 0, 0),
    '.' : (-1, -1, -1, -1)
}

print_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.': 0,
}

lines = [l.strip() for l in open('example')]

pcb = dict()
pcb_rows = len(lines)
pcb_cols = len(lines[0])

for idx_row, row in enumerate(lines):
    for idx_col, col in enumerate(row):
        pcb[idx_row + 1j*idx_col] = col

queue = deque()
for k, v in pcb.items():
    if v == '.':
        queue.append(k)

checks_without_moves = 0
while queue and checks_without_moves <= len(queue):
    #print(f"Queue size : {len(queue)}, checks_without_moves = {checks_without_moves}")
    trace_coord = queue.popleft()
    above = get_tile(trace_coord - 1, pcb)
    right = get_tile(trace_coord + 1j, pcb)
    below = get_tile(trace_coord + 1, pcb)
    left  = get_tile(trace_coord - 1j, pcb)
    trace_compat = (
        compatibility[above][2],
        compatibility[right][3],
        compatibility[below][0],
        compatibility[left][1]
    )
    #print(f'{trace_coord} : {trace_compat}')
    tiles_compatibles = [tile for tile, compat in compatibility.items() if (tile not in '.#') and is_compatible(trace_compat, compat)]
    #print(f'- Compatible with {tiles_compatibles}')
    if len(tiles_compatibles) == 1:
        checks_without_moves = 0
        pcb[trace_coord] = tiles_compatibles[0]
        #print(f"- Updated {trace_coord} with {tiles_compatibles[0]}")
    else:
        checks_without_moves += 1
        queue.append(trace_coord)

show_pcb(pcb)
print(compute_print_time(pcb))


