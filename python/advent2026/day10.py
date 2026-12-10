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
        print("".join(map(str,r)))

def possible_next_points(grid: Grid, point: Point) -> list[Point]:
    x,y = point
    ok_squares = {".", "@"}

    next_points = []
    if x > 0 and grid[y][x-1] in ok_squares:
        next_points.append((x-1, y))
    if y > 0 and grid[y-1][x] in ok_squares:
        next_points.append((x, y-1))
    if y < len(grid)-1 and grid[y+1][x] in ok_squares:
        next_points.append((x, y+1))
    if x < len(grid[0])-1 and grid[y][x+1] in ok_squares:
        next_points.append((x+1, y))

    return next_points

def flood_fill(grid: Grid) -> Grid:
    safety_points = find_entries(grid, "S")
    flood_grid = copy.deepcopy(grid)

    next_points_queue = collections.deque((0,s) for s in safety_points)

    while next_points_queue:
        d,(x,y) = next_points_queue.popleft()
        flood_grid[y][x] = d

        for p in possible_next_points(flood_grid, (x,y)):
            next_points_queue.append((d+1, p))

    return flood_grid
            
def part1(f_path: pathlib.Path) -> int:
    grids = read_grids(f_path)
    total_score = 1

    for grid in grids:
        flood_grid = flood_fill(grid)
        robots = find_entries(grid, "@")
        total_score *= sum(flood_grid[y][x] for x,y in robots)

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
    flood_grid = flood_fill(grid)

    directions_queue = collections.deque([(0, robots)])

    prior_states = set(tuple(robots))

    while directions_queue:
        num_directions,robots = directions_queue.popleft() # BFS is correct but too slow
        #num_directions,robots = directions_queue.pop() # DFS is fast enough but gives the wrong answer

        if is_solved(grid, robots):
            print(f"Done with grid! Had {len(prior_states)} explored states, took {num_directions} directions")
            return num_directions

        for direction in ["left", "right", "up", "down"]:
            new_robots = issue_direction(grid, robots, direction)
            if tuple(new_robots) in prior_states:
                continue

            # NOTE: If the next direction will move all robots
            #       further from their correct path then we can skip it
            all_further = True
            for (x,y), (nx,ny) in zip(robots, new_robots):
                if flood_grid[ny][nx] <= flood_grid[y][x]:
                    all_further = False
                    break

            if all_further:
                continue

            prior_states.add(tuple(new_robots))
            directions_queue.append((num_directions+1, new_robots))

    return None

def part2(f_path: pathlib.Path) -> int:

    grids = read_grids(f_path)

    score = 1
    print("")
    for grid in grids:
        grid_score = min_directions(grid)
        print("")
        print(f"Score {grid_score}")
        score *= grid_score

    return score
