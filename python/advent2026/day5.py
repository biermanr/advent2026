import pathlib
import itertools
from collections.abc import Callable

def create_button(button: str) -> Callable[[int], int]:

    if button == "oct":
        return lambda d: int(oct(d)[2:])

    if button == "bksp":
        return lambda d: int(str(d)[:-1]) if d >= 10 else 0

    if "->" in button:
        old, new = button.split("->", maxsplit=1)
        return lambda d: int(str(d).replace(old, new))

    if "*" in button:
        n = int(button[1:])
        return lambda d: d*n

    if "/" in button:
        n = int(button[1:])
        return lambda d: d//n

    # Otherwise assume just a number button
    n = int(button)
    return lambda d: int(str(d)+str(n))
    

def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        buttons_str = f_in.readline().strip()
        split_buttons = buttons_str[1:-1].split("] [")
        buttons = [create_button(b) for b in split_buttons]

    displays = set()

    # TODO: This is inefficient, it checks A, B, C then A, B, D etc.
    # TODO: This could be made a special case of part2 by keeping track
    # TODO: of the number of button presses
    for three_buttons in itertools.product(buttons, repeat=3):
        display = 0
        for b in three_buttons:
            display = b(display)
            displays.add(display)

    return sum(displays)


def part2(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        buttons_str = f_in.readline().strip()
        split_buttons = buttons_str[1:-1].split("] [")
        buttons = [create_button(b) for b in split_buttons]

    seen_displays = set()
    displays_to_process = [0]

    while displays_to_process:
        display = displays_to_process.pop()
        if display in seen_displays:
            continue

        seen_displays.add(display)

        for b in buttons:
            new_display = b(display)
            new_display = new_display if new_display <= 9999 else display
            displays_to_process.append(new_display)

    return sum(seen_displays)