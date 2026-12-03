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

                if grid[j][i+s] != '#':
                    continue

                if grid[j+s][i+s] != '#':
                    continue

                if grid[j+s][i] != '#':
                    continue

                num_squares += 1

    return num_squares

def part2(f_path: pathlib.Path) -> int:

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

            # I'm imagining we walk:
            # 1. From the Top-Left to the Top-Right by going da units right, then db units down
            # 2. From the Top-Right to the Bot-Right by going da units down, then db units left 
            # 3. From the Bot-right to the Bot-Left by going da units left, then db units up

            for da in range(1,w-i):
                for db in range(h-j):

                    # Find the top_right coordinates, check for out of bounds, check for tree
                    top_right_x, top_right_y = i+da, j+db
                    if top_right_x >= w or top_right_y >= h or grid[top_right_y][top_right_x] != '#':
                        continue

                    # Find the bot_right coordinates, check for out of bounds, check for tree
                    bot_right_x, bot_right_y = top_right_x-db, top_right_y+da
                    if bot_right_x < 0 or bot_right_y >= h or grid[bot_right_y][bot_right_x] != '#':
                        continue

                    # Find the bot_left coordinates, check for out of bounds, check for tree
                    bot_left_x, bot_left_y = bot_right_x-da, bot_right_y-db
                    if bot_left_x < 0 or bot_left_y < 0 or grid[bot_left_y][bot_left_x] != '#':
                        continue

                    num_squares += 1

    return num_squares