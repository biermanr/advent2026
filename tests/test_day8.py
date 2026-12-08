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

def test_py_day8_part1(create_input_file):
    password_instructions = (
        "Seed: abcde\n"
        "Password start: 60\n"
        "Password length: 8"
    )
    assert advent2026.day8.part1(create_input_file(password_instructions)) == "dceacbed"

def test_py_day8_part2(create_input_file):
    password_instructions = (
        "Seed: abcde\n"
        "Password start: 60\n"
        "Password length: 8"
    )
    # NOTE: This crashes my computer doing it the naive way!
    #assert advent2026.day8.part2(create_input_file(password_instructions)) == "edebcaac"
    assert False