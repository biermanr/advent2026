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
            
def part1(f_path: pathlib.Path) -> int:
    grids = read_grids(f_path)
    total_score = 1

    for grid in grids:
        starts = find_entries(grid, "@")
        ends = find_entries(grid, "S")

        grid_score = 0
        for start, end in itertools.product(starts, ends):
            d = min_path(grid, start, end)
            if d is None:
                continue

            # NOTE: I peeked at the data, they were nice to us and each start
            # NOTE: and end are paired 1-to-1, so if there's a path it's the best one
            grid_score += d

        total_score *= grid_score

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

    directions_queue = collections.deque([(0, robots)])

    prior_states = set()

    while directions_queue:
        num_directions,robots = directions_queue.popleft()

        if is_solved(grid, robots):
            return num_directions

        prior_states.add(tuple(robots))

        for direction in ["left", "right", "up", "down"]:
            new_robots = issue_direction(grid, robots, direction)
            if tuple(new_robots) not in prior_states:
                directions_queue.append((num_directions+1, new_robots))

    return None

def part2(f_path: pathlib.Path) -> int:
    # NOTE: Now each robot responds to each command. 
    # NOTE: Looking at the grid, robots can never collide with each other (very kind of AoC to do this)
    #
    # NOTE: Thinking I can find the minimal set of directions for each robot to it's end
    # NOTE: and then try to "align" the steps to each other. Where I'm not able to align them
    # NOTE: I'll need to add in steps that push one into a wall while the other continues
    #
    # NOTE: It's more complicated than that though because a robot is not allowed to ignore directions
    # NOTE: so I need to "fill" the gaps as well
    #
    # NOTE: Maybe instead I can just do a BFS, but now I'm issuing commands and it's ok to issue a direction
    # NOTE: so long as I haven't been in that situation before for all robots?
    grids = read_grids(f_path)

    score = 1
    for grid in grids:
        score *= min_directions(grid)

    return score
