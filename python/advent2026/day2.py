import pathlib
import itertools

def compute_distance(program: str) -> int:
    distance = 0
    waypoints = itertools.cycle("oygbvr") # NOTE: r moved to the back to get the "next" color match behavior

    for curr_waypoint in program:
        distance += 1 # we always take at least one step because of the next in the compare
        while curr_waypoint != next(waypoints):
            distance += 1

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
