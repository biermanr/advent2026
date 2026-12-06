import pathlib
import collections
import numpy as np
import math

def load_connections(f_path: pathlib.Path) -> dict[str,set]:
    """Populate an adjacency list. Add edges twice since bidirectional."""
    connections = collections.defaultdict(set)
    with open(f_path) as f_in:
        for l in f_in:
            source, dests = l.strip().split("-", maxsplit=1)
            source = int(source)
            for dest in dests.split(","):
                dest = int(dest)
                connections[source].add(dest)
                connections[dest].add(source)

    return connections

def traverse_diagonally(light: str, connections: dict[str,set]) -> list[str]:
    # Walk diagonally until we find the opposite corner.
    # For example, if we're at light A, then it will only have
    # two connections (B, D) and only one other light, E will
    # also be connected to (B, C). 
    #
    # Then we'll have the current light (E), the prior light (A)
    # and we'll look for the next light which shares two connections
    # with the current light (E), while having no connections with
    # the prior light (A). In this case that's light (I).
    # -> Lights D and C also each share two nodes with (E), but they
    #    also share a node with the prior light (A) so they aren't chosen
    #  
    #    A - B - C
    #    |   |   |
    #    D - E - F
    #    |   |   |
    #    G - H - I

    curr_dests = connections[light]
    prior_dests = set()
    diagonal_path = [light]
    added_light = True

    while added_light:

        added_light = False

        # TODO this is wasteful, make better lookup that doesn't check all lights
        for light, dests in connections.items():

            # Guard for finding the current light
            if dests == curr_dests:
                continue

            if len(dests & curr_dests) == 2 and len(dests & prior_dests) == 0:
                diagonal_path.append(light)
                prior_dests = curr_dests
                curr_dests = dests
                added_light = True
                break

    return diagonal_path


def part1(f_path: pathlib.Path) -> int:
    connections = load_connections(f_path)

    # Find a corner to start at
    for corner_light, dests in connections.items():
        if len(dests) == 2:
            break

    diagonal_path = traverse_diagonally(corner_light, connections)

    midpoint = len(diagonal_path)//2
    return diagonal_path[midpoint]

def part2(f_path: pathlib.Path) -> str:

    connections = load_connections(f_path)
    num_lights = len(connections)
    grid_len = int(math.sqrt(num_lights))
    grid = np.zeros((grid_len, grid_len))
    coord_assigned_lights = set()

    # Start from a corner
    for curr_light, dests in connections.items():
        if len(dests) == 2:
            break

    # Then do a "rasterized" walk assigning coordinates
    x = 0
    y = 0
    s = 1
    for i in range(num_lights):
        #print("Iteration", i, "light", curr_light)
        grid[y][x] = curr_light

        coord_assigned_lights.add(curr_light)

        # The next connection we follow is the one that has the highest seen neighbors
        # and if there is a tie, then the one with the fewest total neighbors
        next_lights = []
        connectivity = []
        for light in connections[curr_light]:
            if light in coord_assigned_lights:
                continue

            next_lights.append(light)
            seen_neighbors = sum(l in coord_assigned_lights for l in connections[light])
            connectivity.append((seen_neighbors, -len(connections[light])))

        if connectivity:
            index = connectivity.index(max(connectivity))
            curr_light = next_lights[index]

        # At the ends of each column, step one to the right and then switch direction
        if i%grid_len == grid_len-1:
            s *= -1
            x += 1
        else:
            y += s

    # Now we have a grid, but it might be rotated and/or transposed and translated from the correct grid
    # where we're given the coordinates of three points, so we'll try all combinations
    #
    # NOTE: Very hardcoded because that's how the puzzle is written. I'm ok with this
    for rotation in range(3):
        grid = np.rot90(grid, k=rotation)
        grid_t = grid.T

        for g in [grid, grid_t]:
            # Subtract for translation correction
            y1, x1 = np.argwhere(g == 1)[0] - (47, 30)
            y2, x2 = np.argwhere(g == 2)[0] - (29, 59)
            y3, x3 = np.argwhere(g == 3)[0] - (56, 35)

            if (y1 == y2 and y2 == y3) and (x1 == x2 and x2 == x3):
                coords = (np.argwhere(g == 2026) - (y1, x1))
                answer = f"{coords[0][0]},{coords[0][1]}"
                return answer
