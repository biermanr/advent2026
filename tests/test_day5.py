import advent2026
import pytest

def test_py_day5_part1(create_input_file):
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert advent2026.day5.part1(create_input_file(buttons)) == 4268

def test_py_day5_part2(create_input_file):
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert advent2026.day5.part2(create_input_file(buttons)) == 35332647
