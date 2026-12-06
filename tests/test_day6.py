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

def test_py_day6_part1(create_input_file):
    connections = (
        "7-8\n"
        "6-9,8\n"
        "1-4,6\n"
        "5-7,6,2\n"
        "9-2,4\n"
        "3-1\n"
        "8-3"
    )
    assert advent2026.day6.part1(create_input_file(connections)) == 6

def test_py_day6_part2(create_input_file):
    connections = (
        "7-8\n"
        "6-9,8\n"
        "1-4,6\n"
        "5-7,6,2\n"
        "9-2,4\n"
        "3-1\n"
        "8-3"
    )
    # NOTE: they don't make this easy to test on an example
    assert advent2026.day6.part2(create_input_file(connections)) == 1