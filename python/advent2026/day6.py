import pathlib
import collections

def part1(f_path: pathlib.Path) -> int:
    connections = collections.defaultdict(set)

    # Populate an adjacency list. Add edges twice since bidirectional
    with open(f_path) as f_in:
        for l in f_in:
            source, dests = l.strip().split("-", maxsplit=1)
            for dest in dests.split(","):
                connections[source].add(dest)
                connections[dest].add(source)

    # Find a corner to start at
    for corner_light, dests in connections.items():
        if len(dests) == 2:
            curr_dests = dests
            break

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

    prior_dests = set()
    diagonal_path = [corner_light]

    while True:

        # TODO this is wasteful, make better lookup that doesn't check all lights
        for light, dests in connections.items():

            # Guard for finding the current light
            if dests == curr_dests:
                continue

            if len(dests & curr_dests) == 2 and len(dests & prior_dests) == 0:
                diagonal_path.append(light)
                prior_dests = curr_dests
                curr_dests = dests
                break

        # We've reached the other corner
        if len(curr_dests) == 2:
            break

    midpoint = len(diagonal_path)//2
    return int(diagonal_path[midpoint])

def part2(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        pass

    return 0