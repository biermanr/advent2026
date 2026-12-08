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

def test_py_day7_part2_reflexive_no_loop(create_input_file):
    shovel_map = (
        "A is at 1,2\n"         #A: (1,2)
        "B is +3,-1 from A\n"   #B: (4,1)
        "B is -1,-1 from X"     #X: (5,1)
    )
    assert advent2026.day7.part2(create_input_file(shovel_map)) == "5,2"

def test_py_day7_part2_reflexive_loop(create_input_file):
    """Before tracking visited points in the 'at' recur branch this ran forever."""
    shovel_map = (
        "C is -1,-1 from X\n"   #X: (7,4)
        "A is at 1,2\n"         #A: (1,2)
        "B is +3,-1 from A\n"   #B: (4,1)
        "C is +2,+2 from B"     #C: (6,3)
    )
    assert advent2026.day7.part2(create_input_file(shovel_map)) == "7,4"

def test_py_day7_part2_reflexive_dead_end(create_input_file):
    """Used to cause a no-return issue visiting D. Fixed by tracking visited clues."""
    shovel_map = (
        "D is -1,+1 from C\n"   #D: (5,4)
        "C is -1,-1 from X\n"   #X: (7,4)
        "A is at 1,2\n"         #A: (1,2)
        "B is +3,-1 from A\n"   #B: (4,1)
        "C is +2,+2 from B"     #C: (6,3)
    )
    assert advent2026.day7.part2(create_input_file(shovel_map)) == "7,4"

def test_py_day7_part2_reflexive_between(create_input_file):
    """We add "X is C-A from C" and "A is C-X from C"."""
    shovel_map = (
        "A is at 1,2\n"         #A: (1,2)
        "B is +3,-1 from A\n"   #B: (4,1)
        "C is +2,+2 from B\n"   #C: (6,3)
        "C is between A and X"  #X:(11,4) 
    )
    assert advent2026.day7.part2(create_input_file(shovel_map)) == "11,4"

def test_py_day7_part2_system_of_equations(create_input_file):
    """Example of a setup that recursion can't solve.
    
    We only have A and X and B both depend on each other so recursion
    wouldn't be able to solve one of them first.

    Let's just think about the .x coordinate, it will be the same for .y
    We can notice:
        X-A = B-X          (the "between" clue)
        X-B =   2          (the "from" clue)

    Then we can:
        B = 2X-A
        B = X+2

    Then:
        2X-A = X+2
        x = A+2
        X = (0)+2
        X = 2
    """
    shovel_map = (
        "A is at 0,0\n"
        "X is between A and B\n"
        "B is +2,+2 from X"
    )
    assert advent2026.day7.part2(create_input_file(shovel_map)) == "2,2"

