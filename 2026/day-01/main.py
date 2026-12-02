ids = [int(l.split()[0]) for l in open("input")]
counts = {id: ids.count(id) for id in set(ids)}
sorted_counts = sorted(counts, key = lambda x: counts[x])

part1 = sorted_counts[-1] * sorted_counts[-2] * sorted_counts[-3]
part2 = sorted_counts[0] * sorted_counts[1] * sorted_counts[2]
print(part1, part2)
