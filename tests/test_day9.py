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

def test_py_day9_part1(create_input_file):
    circuit_input = (
        "...#..\n"
        "......\n"
        "F...F.\n"
        "L..7..\n"
        "......\n"
        "...#.."
    )
    assert advent2026.day9.part1(create_input_file(circuit_input)) == 290521

def test_py_day9_score_small_circuit(create_input_file):
    filled_circuit = (
        "F-7\n"
        "|#|\n"
        "L-J"
    )
    f_path = create_input_file(filled_circuit)
    circuit = advent2026.day9.read_circuit(f_path)
    assert advent2026.day9.score_circuit(circuit) == 50104

def test_py_day9_score_large_circuit(create_input_file):
    filled_circuit = (
        "F7F-.....7\n"
        "|||F..|L..\n"
        "..||FJL-..\n"
        "...LJF-..J\n"
        "L..7#L..-7\n"
        "F..JF-.F7|\n"
        "|F7#L..|||\n"
        "|||F...JLJ\n"
        "||||..---7\n"
        "LJLJL----J"
    )
    f_path = create_input_file(filled_circuit)
    circuit = advent2026.day9.read_circuit(f_path)
    assert advent2026.day9.score_circuit(circuit) == 1853455


def test_py_day9_fill_small_circuit(create_input_file):
    unfilled_circuit_input = (
        "...\n"
        ".#.\n"
        "..."
    )
    unfilled_f_path = create_input_file(unfilled_circuit_input)
    circuit = advent2026.day9.read_circuit(unfilled_f_path)

    filled_circuit_input = (
        "F-7\n"
        "|#|\n"
        "L-J"
    )
    filled_f_path = create_input_file(filled_circuit_input)
    filled_circuit = advent2026.day9.read_circuit(filled_f_path)

    advent2026.day9.fill_circuit(circuit)

    assert circuit == filled_circuit

def test_py_day9_fill_large_circuit(create_input_file):
    unfilled_circuit_input = (
        "..........\n"
        ".|.F..|...\n"
        "..|....-..\n"
        "...L.F-..J\n"
        "L...#...-.\n"
        ".....-...|\n"
        "..7#L..|..\n"
        "|.........\n"
        "..||..-.-.\n"
        ".........."
    )
    unfilled_f_path = create_input_file(unfilled_circuit_input)
    circuit = advent2026.day9.read_circuit(unfilled_f_path)

    filled_circuit_input = (
        "F7F-.....7\n"
        "|||F..|L..\n"
        "..||FJL-..\n"
        "...LJF-..J\n"
        "L..7#L..-7\n"
        "F..JF-.F7|\n"
        "|F7#L..|||\n"
        "|||F...JLJ\n"
        "||||..---7\n"
        "LJLJL----J"
    )
    filled_f_path = create_input_file(filled_circuit_input)
    filled_circuit = advent2026.day9.read_circuit(filled_f_path)

    advent2026.day9.fill_circuit(circuit)

    assert circuit == filled_circuit
