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
    "grid,num_squares",
    [
        (
            "#...#\n"
            ".....\n"
            ".....\n"
            ".....\n"
            "#...#",
            1
        ),
        (
            "#.###\n"
            ".##.#\n"
            "##.##\n"
            ".#.#.\n"
            ".##.#",
            1
        ),
        (
            "#.#.#\n"
            ".....\n"
            "#.#.#\n"
            ".....\n"
            "#.#.#",
            5
        ),
        (
            "#####\n"
            "#####\n"
            "#####\n"
            "#####\n"
            "#####",
            30
        ),
    ]
)
def test_py_day3_part1(create_input_file, grid, num_squares):
    assert advent2026.day3.part1(create_input_file(grid)) == num_squares

@pytest.mark.parametrize(
    "grid,num_squares",
    [
        (
            "#...#\n"
            ".....\n"
            ".....\n"
            ".....\n"
            "#...#",
            1
        ),
        (
            ".#...\n"
            "....#\n"
            ".....\n"
            "#....\n"
            "...#.",
            1
        ),
        (
            "..#..\n"
            "....#\n"
            ".#...\n"
            "...#.\n"
            ".....",
            1
        ),
        (
            "..#..\n"
            ".....\n"
            "#...#\n"
            ".....\n"
            "..#..",
            1
        ),
        (
            "#..#..#\n"
            ".......\n"
            ".......\n"
            "#..#..#\n"
            ".......\n"
            ".......\n"
            "#..#..#",
            6
        ),
        (
            "..#....\n"
            "....#..\n"
            ".#....#\n"
            "...#...\n"
            "#....#.\n"
            "..#....\n"
            "....#..",
            6
        ),
        (
            "#######\n"
            "#######\n"
            "#######\n"
            "#######\n"
            "#######\n"
            "#######\n"
            "#######",
            196
        ),
    ]
)
def test_py_day3_part2(create_input_file, grid, num_squares):
    assert advent2026.day3.part2(create_input_file(grid)) == num_squares