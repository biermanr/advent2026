import pathlib

ORDER="roygbv"

def compute_distance(program: str) -> int:
    distance = 0

    prev_waypoint = "r"
    for curr_waypoint in program:
        prev_index = ORDER.index(prev_waypoint)
        curr_index = ORDER.index(curr_waypoint)

        if prev_index == curr_index:
            distance += len(ORDER)
        elif prev_index < curr_index:
            distance += curr_index-prev_index
        else:
            distance += len(ORDER)-prev_index+curr_index

        prev_waypoint = curr_waypoint

    return distance

def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        program = f_in.readline().strip()
        return compute_distance(program)

def part2(f_path: pathlib.Path) -> int:
    optimal_waypoint_order = "rvbgyo"
    with open(f_path) as f_in:
        program = f_in.readline().strip()
        program = sorted(program, key=lambda l: optimal_waypoint_order.index(l))
        return compute_distance(program)
