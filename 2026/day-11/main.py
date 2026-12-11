def length(low, high):
    return high - low + 1


def transform(low, high, add, flip):
    return (add - high, add - low) if flip else (low + add, high + add)


def execute(instructions, start):
    acc = start
    for inst in instructions:
        if "if" in inst:
            inst += " else acc"
        exec(inst)
    return acc


def propagate(instructions, intervals, target):
    for inst in instructions:
        condition = inst.split("if")[1].lstrip() if "if" in inst else None
        flip = True if "+" not in inst else False
        add = int(inst.split("if")[0].split()[4 if "+" in inst else 2])
        next_intervals = {}
        for (low, high), count in intervals.items():
            if condition is not None:
                cond_split = condition.split(" ")
                direction, split = cond_split[1], int(cond_split[2])

                if direction == "<":
                    true_part = (low, min(high, split - 1))
                    false_part = (max(low, split), high)
                else:
                    true_part = (max(low, split + 1), high)
                    false_part = (low, min(high, split))

                if length(*true_part) > 0:
                    key = transform(*true_part, add, flip)
                    next_intervals[key] = next_intervals.get(key, 0) + count
                if length(*false_part) > 0:
                    next_intervals[false_part] = (
                        next_intervals.get(false_part, 0) + count
                    )
            else:
                key = transform(low, high, add, flip)
                next_intervals[key] = next_intervals.get(key, 0) + count

        intervals = next_intervals

    total_solutions = sum(
        count for (low, high), count in intervals.items() if low <= target <= high
    )
    return total_solutions


instructions = [l.strip() for l in open("input").readlines()]
target = 2026
intervals = {(-1e100, 1e100): 1}
print(execute(instructions, target))
print(propagate(instructions, intervals, target))
