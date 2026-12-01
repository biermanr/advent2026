import pathlib
import collections
import math

def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        item_id_counts = collections.Counter(f_in.readlines())

    # slight savings, only need to parse the 3 most common item_ids to int
    return math.prod(int(item_id) for item_id,_ in item_id_counts.most_common(3))

