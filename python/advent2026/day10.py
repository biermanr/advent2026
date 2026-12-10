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

        min_paths = []
        for start, end in itertools.product(starts, ends):
            d = min_path(grid, start, end)
            if d is None:
                continue

            min_paths.append((d, start, end))

        # Each end can only be assigned to one start
        # How to assign? Sort by min distance and greedily assign? 
        # NOTE: I peeked at the data, they were nice to us and each start and end are paired 1-to-1, so this sorting isn't necessary
        assert len(starts) == len(ends)
        assert len(starts) == len(min_paths)

        grid_score = 0
        assigned_starts = set()
        assigned_ends = set()
        for d,start,end in sorted(min_paths):
            if start in assigned_starts or end in assigned_ends:
                continue

            grid_score += d
            assigned_starts.add(start)
            assigned_ends.add(end)

        total_score *= grid_score

    return total_score

def part2(f_path: pathlib.Path) -> int:
    # NOTE: Now each robot responds to each command. Looking at the grid, robots can never collide with each other (very kind of AoC to do this)
    return 0