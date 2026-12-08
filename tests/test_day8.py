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
    assert advent2026.day8.part2(create_input_file(password_instructions)) == "edebcaac"

@pytest.mark.parametrize(
        "index,step",
        (
            (0, 0),
            (4, 0),
            (5, 1),
            (6, 2),
            (8, 3),
            (11, 4),
            (15, 5),
        )
)
def test_py_day8_part2_index_to_step(index,step):
    assert advent2026.day8.index_to_step("abcde", index) == step

@pytest.mark.parametrize(
        "pos,letter",
        (
            (3,"d"),
            (4,"e"),
            (5,"a"),
            (6,"c"),
            (7,"b"),
            (8,"e"),
            (9,"d"),
            (10,"c"),
            (11,"c"),
        )
)
def test_py_day8_part2_get_letter(pos,letter):
    assert advent2026.day8.get_letter("abcde", pos) == letter