import pathlib
import collections
import math

def sort_items_by_count(f_path: pathlib.Path) -> list[int]:
    with open(f_path) as f_in:
        item_counts = collections.Counter(f_in.readlines())
        return [int(k) for k,_ in item_counts.most_common()]

def part1(f_path: pathlib.Path) -> int:
    return math.prod(sort_items_by_count(f_path)[:3])

def part2(f_path: pathlib.Path) -> int:
    return math.prod(sort_items_by_count(f_path)[-3:])
