from tqdm import tqdm

all_map = open('input').readlines()
C, R = len(all_map[0]) - 1, len(all_map)
trees = [idx_column + 1j*(R-idx_row-1) for idx_row, l in enumerate(all_map) for idx_column, c in enumerate(l.strip()) if c == '#']
trees_set = set(trees)

def search_squares(deltas):
    total_squares = 0
    for tree in tqdm(trees):
        for delta in deltas:
            count, candidate = 0, tree + delta
            while (candidate in trees_set) and (count < 4):
                count += 1
                delta *= -1j
                candidate += delta
            total_squares += count == 4
    return total_squares

part1 = range(1, C)
print(search_squares(part1))

part2 = [a + 1j * b for a in range(1, C) for b in range(0, C)]
print(search_squares(part2))