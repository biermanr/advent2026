import pathlib

def part1(f_path: pathlib.Path) -> int:

    acc = 2026

    with open(f_path) as f_in:
        for l in f_in:
            tokens = l.split()
            op = tokens[3]
            if len(tokens) == 9:
                cond = tokens[-2]
                thresh = int(tokens[-1])

                if cond == "<" and acc >= thresh:
                    continue
                if cond == ">" and acc <= thresh:
                    continue

            if op == "+":
                acc += int(tokens[4])
            elif op == "-":
                acc = int(tokens[2]) - acc
            else:
                raise ValueError("Incorrect parsing or input")

    return acc
