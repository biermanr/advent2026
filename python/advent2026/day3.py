import pathlib

def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        grid = f_in.readlines()

    h = len(grid)
    w = len(grid[0])

    num_squares = 0

    for i in range(w):
        for j in range(h):

            # Looking for the top-left corner of a square. If we're not at a tree, just skip
            if grid[j][i] == '.':
                continue

            # Look at all possible square sizes from this top-left corner
            max_s = min(w-i, h-j)

            for s in range(1,max_s):
                top_right = grid[j+s][i] == '#'
                bot_left  = grid[j][i+s] == '#'
                bot_right = grid[j+s][i+s] == '#'

                if all((top_right, bot_left, bot_right)):
                    num_squares += 1

    return num_squares

def part2(f_path: pathlib.Path) -> int:
    return 0