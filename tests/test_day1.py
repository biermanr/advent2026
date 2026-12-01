import advent2026
import pytest

@pytest.fixture
def data_path(tmp_path):
    f = tmp_path / "input.txt"
    input_data = (
        "57\n"
        "57\n"
        "55\n"
        "57\n"
        "76\n"
        "78\n"
        "57\n"
        "45\n"
        "43\n"
        "78\n"
        "43\n"
        "76\n"
        "43\n"
        "78\n"
        "57\n"
        "45\n"
        "57\n"
        "76\n"
        "43\n"
        "43\n"
        "76\n"
    )
    f.write_text(input_data)
    return f

def test_py_day1_part1(data_path):
    assert advent2026.day1.part1(data_path) == 186276

def test_py_day1_part2(data_path):
    assert advent2026.day1.part2(data_path) == 193050
