def compute_distance(program):
    total_distance, position = 0, "r"
    for instruction in program:
        position = waypoints.index(waypoints[total_distance%len(waypoints)])
        total_distance += waypoints[position+1:].index(instruction) + 1
    return total_distance

waypoints = "roygbvroygbv"
program = open("input").read().strip()

rearranged = ''.join(sorted(program, key = lambda l: waypoints[1:].index(l), reverse = True))
print(compute_distance(program))
print(compute_distance(rearranged))
