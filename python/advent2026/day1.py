import pathlib
import collections
import math

def count_items(f_path: pathlib.Path) -> collections.Counter[str]:
    with open(f_path) as f_in:
        return collections.Counter(f_in.readlines())

def part1(f_path: pathlib.Path) -> int:
    item_id_counts = count_items(f_path)
    return math.prod(int(item_id) for item_id,_ in item_id_counts.most_common(3))

def part2(f_path: pathlib.Path) -> int:
    item_id_counts = count_items(f_path)
    return math.prod(int(item_id) for item_id,_ in item_id_counts.most_common()[:-4:-1]) # Hack since there is no Counter.least_common 
