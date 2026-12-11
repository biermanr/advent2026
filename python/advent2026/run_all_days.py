import advent2026 as py_advent2026
from advent2026 import advent2026 as rs_advent2026
import argparse
import time
import contextlib
import pathlib

@contextlib.contextmanager
def timer():
    start = time.perf_counter()
    yield
    print(f"({(time.perf_counter() - start)*1000:.2f}ms)")

def main():
    parser = argparse.ArgumentParser(description="Run all days of Advent of Code 2026")
    parser.add_argument("--data", type=str, default="data", help="Folder containing input data files like data/ where it expects to find data/day1.txt data/day2.txt etc.")
    args = parser.parse_args()

    days = [
        (1, "rust", [rs_advent2026.day1_part1, rs_advent2026.day1_part2]),
        (1, "python", [py_advent2026.day1.part1, py_advent2026.day1.part2]),
        (2, "rust", [rs_advent2026.day2_part1, rs_advent2026.day2_part2]),
        (2, "python", [py_advent2026.day2.part1, py_advent2026.day2.part2]),
        (3, "python", [py_advent2026.day3.part1, py_advent2026.day3.part2]),
        (4, "python", [py_advent2026.day4.part1, py_advent2026.day4.part2]),
        (4, "rust", [rs_advent2026.day4_part1, rs_advent2026.day4_part2]),
        (5, "python", [py_advent2026.day5.part1, py_advent2026.day5.part2]),
        (6, "python", [py_advent2026.day6.part1, py_advent2026.day6.part2]),
        (7, "python", [py_advent2026.day7.part1, py_advent2026.day7.part2]),
        (8, "python", [py_advent2026.day8.part1, py_advent2026.day8.part2]),
        (9, "python", [py_advent2026.day9.part1]), #py_advent2026.day9.part2]), #Didn't solve Day9p2 yet
        (10, "python", [py_advent2026.day10.part1]), #py_advent2026.day10.part2]), #Didn't solve Day10p2 yet. Too slow in real input
        (11, "python", [py_advent2026.day11.part1])#, py_advent2026.day11.part2]),
    ]

    for day, language, funcs in days:
        for part,func in enumerate(funcs):
            with timer():
                data_path = pathlib.Path(f"{args.data}/day{day}.txt")
                result = func(data_path)
                print(f"Day {day} part {part+1} result {result} using language {language}", end=" ")

if __name__ == "__main__":
    main()
