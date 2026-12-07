import advent2026
import pytest

@pytest.fixture
def create_input_file(tmp_path):
    f = tmp_path / "input.txt"

    def _create_file(program):
        input_data = (
            f"{program}\n"
        )
        f.write_text(input_data)
        return f

    return _create_file

def test_py_day7_part1(create_input_file):
    shovel_map = (
        "A is at 10606,13707\n"
        "B is +17,-161 from A\n"
        "C is -91,+60 from D\n"
        "E is at 10379,13888\n"
        "G is +0,-0 from H\n"
        "SHOVEL is between F and C\n"
        "F is at 9960,13817\n"
        "D is between E and B"
    )
    assert advent2026.day7.part1(create_input_file(shovel_map)) == "10185,13797"

    # No small test input for part 2, just using this to trigger it
    advent2026.day7.part2(create_input_file(shovel_map))
    assert False