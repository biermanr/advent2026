import pathlib

def read_circuit(f_path: pathlib.Path) -> list[str]:
    circuit = []
    with open(f_path) as f_in:
        for line in f_in:
            circuit.append(list(line.strip()))

    return circuit

def simple_fill_circuit(circuit: list[str]) -> None:
    # TODO: naive approach would be to greedily fill each square based on it's neighbors,
    #       keeping track of which squares were filled. Then start another iteration looking
    #       at all squares adjacent to the filled squares in the prior iteration and
    #       keep going until the iteration that no squares are changed


    while True:
        filled_squares = []
        h = len(circuit)
        w = len(circuit[0])

        # NOTE: Not using the filled_squares from last iteration yet. Searching whole grid each time
        for row in range(h):
            for col in range(w):

                if circuit[row][col] != '.':
                    continue

                top = circuit[row-1][col] if row > 0   else '#'
                lft = circuit[row][col-1] if col > 0   else '#'
                rgt = circuit[row][col+1] if col < w-1 else '#'
                dwn = circuit[row+1][col] if row < h-1 else '#'

                top_connect = top in ("|", "F", "7")
                top_blocked = top in ("#", "-", "L", "J")

                lft_connect = lft in ("-", "F", "L")
                lft_blocked = lft in ("#", "|", "7", "J")

                rgt_connect = rgt in ("-", "7", "J")
                rgt_blocked = rgt in ("#", "|", "F", "L")

                dwn_connect = dwn in ("|", "L", "J")
                dwn_blocked = dwn in ("#", "-", "F", "7")

                new_trace = "."

                num_connect = top_connect+lft_connect+rgt_connect+dwn_connect
                if num_connect == 2:
                    new_trace = "J" if top_connect and lft_connect else new_trace
                    new_trace = "L" if top_connect and rgt_connect else new_trace
                    new_trace = "|" if top_connect and dwn_connect else new_trace
                    new_trace = "7" if dwn_connect and lft_connect else new_trace
                    new_trace = "F" if dwn_connect and rgt_connect else new_trace
                    new_trace = "-" if lft_connect and rgt_connect else new_trace

                num_blocked = top_blocked+lft_blocked+rgt_blocked+dwn_blocked
                if num_blocked == 2:
                    new_trace = "F" if top_blocked and lft_blocked else new_trace
                    new_trace = "7" if top_blocked and rgt_blocked else new_trace
                    new_trace = "-" if top_blocked and dwn_blocked else new_trace
                    new_trace = "L" if dwn_blocked and lft_blocked else new_trace
                    new_trace = "J" if dwn_blocked and rgt_blocked else new_trace
                    new_trace = "|" if lft_blocked and rgt_blocked else new_trace

                if new_trace == '.':
                    continue

                circuit[row][col] = new_trace
                filled_squares.append((row,col))

        if not filled_squares:
            break

def guess_trace(circuit: list[list[str]]) -> None:
    pass

def circuit_complete(circuit: list[list[str]]) -> bool:
    for row in circuit:
        for trace in row:
            if trace == '.':
                return False

    return True

def full_fill_circuit(circuit: list[str]) -> None:
    # NOTE: need to actually come up with an implementation.
    #       Maybe I try alternately doing deterministic filling and 
    #       then guessing. Will probably be too slow

    #while not circuit_complete(circuit):
    #    simple_fill_circuit(circuit)
    #    guess_trace(circuit)


    # TEMP IMPLEMENTATION
    simple_fill_circuit(circuit)

def score_circuit(circuit: list[str]) -> int:
    row_penalty = 1
    col_penalty = 1000
    trace_penalty = {
        "|":  2,
        "-":  3,
        "F":  5,
        "7":  7,
        "L": 11,
        "J": 13,
    }

    score = 0
    for row in range(len(circuit)):
        for col in range(len(circuit[row])):
            trace = circuit[row][col]
            score += (1 + row*row_penalty + col*col_penalty) * trace_penalty.get(trace, 0)

    return score

            
def part1(f_path: pathlib.Path) -> str:
    circuit = read_circuit(f_path)
    simple_fill_circuit(circuit)
    score = score_circuit(circuit)

    return score

def part2(f_path: pathlib.Path) -> str:
    circuit = read_circuit(f_path)

    # need to fully fill now which I think is recursive

    score = score_circuit(circuit)

    return score
