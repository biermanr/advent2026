import advent2026

program_input = (
    "acc = acc + 48 if acc < 460\n"
    "acc = 1538 - acc\n"
    "acc = 2109 - acc if acc > 1055\n"
    "acc = acc + 513\n"
    "acc = acc + -8 if acc > 1554\n"
    "acc = 3937 - acc\n"
    "acc = 4773 - acc if acc > 2385\n"
    "acc = acc + 1 if acc > 2380\n"
    "acc = 4765 - acc if acc < 2382\n"
    "acc = acc + -1 if acc < 2384\n"
    "acc = 4769 - acc if acc < 2385\n"
    "acc = acc + -359"
)

def test_py_day11_part1(create_input_file):
    assert advent2026.day11.part1(create_input_file(program_input)) == 3545

def test_py_day11_part2(create_input_file):
    assert advent2026.day11.part2(create_input_file(program_input)) == 40


def test_py_day11_part2_single_no_branch_step(create_input_file):
    """One step non-splitting case.
    We know we end with 2026 and we got there with a step of +6
    if the prior state was less than 2030.

    This means we could have started only at 2020
    - 2020 then go to 2026

    If we started at 2026 then we would have gone to 2032 so it
    wouldn't end at 2026
    """
    simple_input = (
        "acc = acc + 6 if acc < 2030"
    )
    assert advent2026.day11.part2(create_input_file(simple_input)) == 1

def test_py_day11_part2_single_branch_step(create_input_file):
    """One step splitting case.

    Two options
    - Start at 2032 then go to 2026
    - Start at 2026 and stay at 2026
    """
    simple_input = (
        "acc = acc + -6 if acc > 2030"
    )
    assert advent2026.day11.part2(create_input_file(simple_input)) == 2

def test_py_day11_part2_two_step_case1(create_input_file):
    """Two step splitting case.

    Backwards flow
    - Start at ACC={2026}
    - After first instruction ACC={2026, 2032}
    - After second instruction ACC={2024, 2030}
    """

    simple_input = (
        "acc = acc + 2 if acc > 2020\n" # RHS ACC is {2026, 2032} at this point
        "acc = acc + -6 if acc > 2030"  # RHS ACC is only 2026 at this point
    )
    assert advent2026.day11.part2(create_input_file(simple_input)) == 2

def test_py_day11_part2_two_step_case2(create_input_file):
    """Two step splitting case.

    Backwards flow
    - Start at ACC={2026}
    - After first instruction ACC={2026, 2032}
    - After second instruction ACC={2024, 2030, 2032}
    """

    simple_input = (
        "acc = acc + 2 if acc < 2032\n" # RHS ACC is {2026, 2032} at this point
        "acc = acc + -6 if acc > 2030"  # RHS ACC is only 2026 at this point
    )
    assert advent2026.day11.part2(create_input_file(simple_input)) == 3

def test_py_day11_part2_three_step_case1(create_input_file):
    """Two step splitting case.

    Backwards flow
    - Start at ACC={2026}
    - After first instruction ACC={2026, 2032}
    - After second instruction ACC={2020, 2026, 2032}
    - After third instruction ACC={2020, 2024, 2032, 2038}
    """

    simple_input = (
        "acc = acc + -6 if acc > 2024\n"  # RHS ACC is {2020, 2026, 2032}
        "acc = acc + 6 if acc < 2032\n"   # RHS ACC is {2026, 2032} at this point
        "acc = acc + -6 if acc > 2030"    # RHS ACC is only 2026 at this point
    )
    assert advent2026.day11.part2(create_input_file(simple_input)) == 4