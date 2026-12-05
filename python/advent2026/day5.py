import abc
import pathlib
import itertools

class Button(abc.ABC):
    @abc.abstractmethod
    def press(self, display: int) -> int:
        pass

def create_button(button: str) -> Button:
    match button:
        case "oct":
            return OctButton()

        case "bksp":
            return BackspaceButton()

        case(b) if "->" in b:
            return ReplaceButton(b)

        case(b) if "*" in b:
            return MultiplyButton(b)

        case(b) if "/" in b:
            return DivideButton(b)

        case(b):
            return NumberButton(b)
    

def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        buttons_str = f_in.readline().strip()
        split_buttons = buttons_str[1:-1].split("] [")
        buttons = [create_button(b) for b in split_buttons]

    displays = set()

    for three_buttons in itertools.product(buttons, repeat=3):
        display = 0
        for b in three_buttons:
            display = b.press(display)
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
        new_displays = set()

        for b in buttons:
            # Don't let the display get larger than four digits
            new_display = b.press(display)
            new_displays.add(new_display if new_display <= 9999 else display)

        for new_display in new_displays:
            if new_display not in seen_displays:
                displays_to_process.append(new_display)
                seen_displays.add(new_display)

    return sum(seen_displays)


# Button classes
class NumberButton(Button):
    def __init__(self, button: str):
        self.n = int(button)

    def press(self, display: int) -> int:
        if display == 0:
            return self.n

        return int(str(display)+str(self.n))

class MultiplyButton(Button):
    def __init__(self, button: str):
        self.n = int(button[1:])

    def press(self, display: int) -> int:
        return display*self.n

class DivideButton(Button):
    def __init__(self, button: str):
        self.n = int(button[1:])

    def press(self, display: int) -> int:
        return display//self.n

class ReplaceButton(Button):
    def __init__(self, button: str):
        self.old, self.new = button.split("->", maxsplit=1)

    def press(self, display: int) -> int:
        return int(str(display).replace(self.old, self.new))

# TODO: we only ever need one instance of this button, it doesn't have state
class OctButton(Button):
    def press(self, display: int) -> int:
        return int(oct(display)[2:])

# TODO: we only ever need one instance of this button, it doesn't have state
class BackspaceButton(Button):
    def press(self, display: int) -> int:
        display = str(display)[:-1]
        return int(display) if display else 0
