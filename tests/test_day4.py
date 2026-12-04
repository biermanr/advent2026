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
    "barcodes,num_instructions",
    [
        (
            "rgbrgbrgbr\n"
            "?rv\n"
            "o??v???y\n"
            "??bg?v??\n"
            "??b?????\n"
            "???",
            16
        ),
    ]
)
def test_py_day4_part1(create_input_file, barcodes, num_instructions):
    assert advent2026.day4.part1(create_input_file(barcodes)) == num_instructions

@pytest.mark.parametrize(
    "barcodes,num_instructions",
    [
        (
            "rro??\n"
            "?g\n"
            "?g???\n"
            "??r?????\n"
            "??g?\n"
            "??\n"
            "yy?v?o\n"
            "???v\n"
            "b?g??\n"
            "?y??v?or\n"
            "????r?o\n"
            "??\n"
            "?????\n"
            "?r??v?r",
            16
        ),
    ]
)
def test_py_day4_part2(create_input_file, barcodes, num_instructions):
    assert advent2026.day4.part2(create_input_file(barcodes)) == num_instructions