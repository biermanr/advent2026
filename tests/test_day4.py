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