import pathlib
import collections
import numpy as np

def load_connections(f_path: pathlib.Path) -> dict[str,set]:
    """Populate an adjacency list. Add edges twice since bidirectional."""
    connections = collections.defaultdict(set)
    with open(f_path) as f_in:
        for l in f_in:
            source, dests = l.strip().split("-", maxsplit=1)
            for dest in dests.split(","):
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
    return int(diagonal_path[midpoint])

def part2(f_path: pathlib.Path) -> int:

    connections = load_connections(f_path)
    coord_assigned_lights = set()

    # I think we need to assign coordinates to every light for this part.
    # From part1 we only walk one major diagonal, but I can label those:
    # (0,0), (1,1), (n,n)
    #
    # Then can I build off those? Or I can just keep making diagonals?
    for corner_light, dests in connections.items():
        if len(dests) == 2:
            break

    major_diagonal = traverse_diagonally(corner_light, connections)

    grid = [['?' for _ in major_diagonal] for _ in major_diagonal]
    for i,light in enumerate(major_diagonal):
        grid[i][i] = light
        coord_assigned_lights.add(light)

    # Then we can walk the non-major diagonals first "right" then "down"
    # from the original corner
    start_lights = list(connections[corner_light])
    start_light = start_lights[0]
    print("STARTING AT ", start_light)
    for i in range(1,len(major_diagonal)-1):

        diagonal = traverse_diagonally(start_light, connections)
        for i,light in enumerate(diagonal):
            grid[i+1][i] = light
            coord_assigned_lights.add(light)

        for next_start in connections[start_light]:

            # Avoid starting from an internal light
            if len(connections[start_light]) == 4:
                continue

            # Avoid starting from a light we've already assigned a coordinate
            if start_light in coord_assigned_lights:
                continue

        start_light = next_start



    print(np.array(grid))

    return 0