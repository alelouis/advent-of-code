from collections import deque


def apply_op(current, op):
    if op.isdigit():
        return op if current == '0' else current + op
    if op.startswith('*'):
        return str(int(current) * int(op[1]))
    if op.startswith('/'):
        return str(int(int(current) / int(op[1])))
    if '->' in op:
        a, b = op.split('->')
        return current.replace(a, b)
    if op == 'oct':
        return oct(int(current))[2:]
    if op == 'bksp':
        return '0' if len(current) == 1 else current[:-1]
    return current


def bfs(start, target):
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        value, depth = queue.popleft()
        if depth == target:
            continue
        for op in buttons:
            next_value = apply_op(value, op)
            if len(next_value) <= 4 and next_value not in seen:
                seen.add(next_value)
                queue.append((next_value, depth + 1))
    return seen


buttons = [b.strip().replace('[', '').replace(']', '').replace('][', ',') for b in open('input').read().split(' ')]
print(sum(int(i) for i in bfs('0', 3)))
print(sum(int(i) for i in bfs('0', 1000)))
