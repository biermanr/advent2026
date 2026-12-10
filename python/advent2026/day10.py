import pathlib
import collections
import itertools
import copy

Grid = list[list[str]]
Point = tuple[int, int]

def read_grids(f_path: pathlib.Path) -> list[Grid]:
    grids = []
    grid = []
    with open(f_path) as f_in:
        for l in f_in:
            l = l.strip()
            if len(l) == 0:
                grids.append(grid)
                grid = []
            else:
                grid.append(list(l))

    # Add the last grid
    grids.append(grid)

    return grids

def find_entries(grid: Grid, search: str) -> list[Point]:
    points = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == search:
                points.append((x,y))

    return points


def print_grid(grid: Grid) -> None:
    for r in grid:
        print("".join(r))

def possible_next_points(grid: Grid, point: Point) -> list[Point]:
    x,y = point

    next_points = []
    if x > 0 and grid[y][x-1] != "#":
        next_points.append((x-1, y))
    if y > 0 and grid[y-1][x] != "#":
        next_points.append((x, y-1))
    if y < len(grid)-1 and grid[y+1][x] != "#":
        next_points.append((x, y+1))
    if x < len(grid[0])-1 and grid[y][x+1] != "#":
        next_points.append((x+1, y))

    return next_points

def min_path(grid: Grid, start: Point, end: Point) -> int:
    """Breadth first search returns the number of steps or None if no path exists."""

    # Copy the grid and modify the copy to mark visited squares
    visited_grid = copy.deepcopy(grid)
    next_points_queue = collections.deque((1,p) for p in possible_next_points(visited_grid, start))

    while next_points_queue:
        num_steps,(x,y) = next_points_queue.popleft()
        if (x,y) == end:
            return num_steps

        visited_grid[y][x] = "#"

        for p in possible_next_points(visited_grid, (x,y)):
            next_points_queue.append((num_steps+1, p))

    return None

def steps_to_safety_each_robot(grid: Grid, robots: list[Point]) -> dict[Point, int]:
    dists = {}
    ends = find_entries(grid, "S")
    for start, end in itertools.product(robots, ends):
        d = min_path(grid, start, end)
        if d is None:
            continue
        dists[(start,end)] = d

    return dists
            
def part1(f_path: pathlib.Path) -> int:
    grids = read_grids(f_path)
    total_score = 1

    for grid in grids:
        robots = find_entries(grid, "@")
        dists = steps_to_safety_each_robot(grid, robots)
        total_score *= sum(dists.values())

    return total_score

def issue_direction(grid: Grid, robots: list[Point], direction: str) -> list[Point]:

    direction_to_offsets = {
        "left": (-1, 0),
        "right": (1, 0),
        "up": (0, -1),
        "down": (0, 1),
    }
    dx,dy = direction_to_offsets[direction]

    new_robots = []

    for (x,y) in robots:
        new_x, new_y = x+dx, y+dy 
        if new_x < 0 or new_x >= len(grid[0]) or new_y < 0 or new_y >= len(grid):
            new_robots.append((x,y))
        elif grid[new_y][new_x] == "#":
            new_robots.append((x,y))
        else:
            new_robots.append((new_x,new_y))

    return new_robots

def is_solved(grid: Grid, robots: list[Point]) -> bool:
    return all(grid[y][x] == "S" for x,y in robots)

def min_directions(grid: Grid) -> int:
    """Breadth first search returns the minimum number of directions."""

    robots = find_entries(grid, "@")
    dists = steps_to_safety_each_robot(grid, robots)
    ith_robot_to_end = {i:end for (i,(_,end)) in enumerate(dists.keys())}

    directions_queue = collections.deque([(0, robots)])

    prior_states = set()

    while directions_queue:
        num_directions,robots = directions_queue.popleft() # BFS is correct but too slow
        #num_directions,robots = directions_queue.pop() # DFS is fast enough but gives the wrong answer

        if is_solved(grid, robots):
            print(f"Done with grid! Had {len(prior_states)} explored states, took {num_directions} directions")
            return num_directions

        prior_states.add(tuple(robots))


        for direction in ["left", "right", "up", "down"]:
            new_robots = issue_direction(grid, robots, direction)
            if tuple(new_robots) in prior_states:
                continue

            # NOTE: is it true that the correct next direction will always
            #       get at least one robot closer to it's solution?
            #
            # NOTE: I guess not, I'm running out of directions with "<"
            #       but "<=" seems to be working. It's slower though because
            #       I have to keep solving the maze? Instead I could annotate
            #       the grid with the distance from safety for each robot and
            #       then it's just a quick lookup
            #
            #any_closer = False
            #for i in range(len(robots)):
            #    end = ith_robot_to_end[i]
            #    d = min_path(grid, robots[i], end)
            #    nd = min_path(grid, new_robots[i], end)
            #    if nd <= d:
            #        any_closer = True
            #        break

            #if not any_closer:
            #    continue

            directions_queue.append((num_directions+1, new_robots))

    return None

def part2(f_path: pathlib.Path) -> int:

    grids = read_grids(f_path)

    score = 1
    print("")
    for grid in grids:
        score *= min_directions(grid)

    return score
