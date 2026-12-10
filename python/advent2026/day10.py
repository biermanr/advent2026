import pathlib

Grid = list[list[str]]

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

def print_grid(grid: Grid) -> None:
    for r in grid:
        print(r)
            
def part1(f_path: pathlib.Path) -> int:
    grids = read_grids(f_path)
    #breakpoint()

    return 0
