from ortools.linear_solver import pywraplp

def get_or_create_var(name):
    if f"{name}_x" not in variables:
        variables[f"{name}_x"] = solver.NumVar(-solver.infinity(), solver.infinity(), f"{name}_x")
        variables[f"{name}_y"] = solver.NumVar(-solver.infinity(), solver.infinity(), f"{name}_y")
    return variables[f"{name}_x"], variables[f"{name}_y"]

instructions = [l.strip() for l in open('input').readlines()]
solver = pywraplp.Solver.CreateSolver("GLOP")
variables = {}


for instr in instructions:
    instr_split = instr.split(' ')
    seq = instr_split[0]

    if instr_split[2] == 'at':
        x, y = map(int, instr_split[3].split(','))
        seq_x, seq_y = get_or_create_var(seq)
        solver.Add(seq_x == x)
        solver.Add(seq_y == y)

    elif instr_split[3] == 'from':
        dx, dy = map(int, instr_split[2].split(','))
        target = instr_split[-1]
        seq_x, seq_y = get_or_create_var(seq)
        tgt_x, tgt_y = get_or_create_var(target)
        solver.Add(tgt_x + dx == seq_x)
        solver.Add(tgt_y + dy == seq_y)

    elif instr_split[2] == 'between':
        a, b = instr_split[3], instr_split[5]
        seq_x, seq_y = get_or_create_var(seq)
        a_x, a_y = get_or_create_var(a)
        b_x, b_y = get_or_create_var(b)
        solver.Add(a_x + b_x == 2 * seq_x)
        solver.Add(a_y + b_y == 2 * seq_y)

solver.Solve()
for target in ['SHOVEL', 'X']:
    x_val = int(variables[f"{target}_x"].solution_value())
    y_val = int(variables[f"{target}_y"].solution_value())
    print(f"{target}: {x_val},{y_val}")
