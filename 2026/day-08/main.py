from math import sqrt, ceil

def rollback(i):
    if i < len(seed):
        return seed[i]
    else:
        k = i - len(seed) + 1
        iteration = ceil((sqrt(1 + 8 * k) - 1) / 2.0)
        j = iteration - i + len(seed) + (iteration + 1) * iteration // 2 - 2
        return rollback(j)

lines = [l.strip() for l in open('input')]

seed = lines[0].split(': ')[1]
start = int(lines[1].split(': ')[1])
length = int(lines[2].split(': ')[1])

part1 = ''.join([rollback(i) for i in range(start-1, start-1+length)])
part2 = ''.join([rollback(i) for i in range(start-1+100000000000000, start-1+100000000000000+length)])
print(part1, part2)