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

@pytest.mark.parametrize(
    "program,distance",
    [
        ("obbvb",16),
        ("roygbv",11),
        ("vbgyor",30),
        ("vvvvvv",35),
    ]
)
def test_py_day2_part1(create_input_file, program, distance):
    assert advent2026.day2.part1(create_input_file(program)) == distance

@pytest.mark.parametrize(
    "program,distance",
    [
        ("rybryb",32),
        ("vrvbvg",33),
        ("groovyyoyo",55),
        ("roygbvroygbvroygbv",103),
    ]
)
def test_py_day2_part2(create_input_file, program, distance):
    assert advent2026.day2.part2(create_input_file(program)) == distance
