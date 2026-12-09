import pathlib

def read_circuit(f_path: pathlib.Path) -> list[str]:
    circuit = []
    with open(f_path) as f_in:
        for line in f_in:
            circuit.append(list(line.strip()))

    return circuit

def find_possible_traces(circuit, row, col) -> set[str]:
    if circuit[row][col] != ".":
        raise ValueError("Finding possible traces for a filled spot")

    h = len(circuit)
    w = len(circuit[0])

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

    # If connected on more than two sides there is no possible fitting trace
    num_connect = top_connect+lft_connect+rgt_connect+dwn_connect
    if num_connect > 2:
        return set()

    # If blocked on more than two sides there is no possible fitting trace
    num_blocked = top_blocked+lft_blocked+rgt_blocked+dwn_blocked
    if num_blocked > 2:
        return set()

    possible_traces = set()

    if not top_blocked and not lft_blocked and not rgt_connect and not dwn_connect:
        possible_traces.add("J")
    if not top_blocked and not rgt_blocked and not lft_connect and not dwn_connect:
        possible_traces.add("L")
    if not top_blocked and not dwn_blocked and not lft_connect and not rgt_connect:
        possible_traces.add("|")
    if not dwn_blocked and not lft_blocked and not top_connect and not rgt_connect:
        possible_traces.add("7")
    if not dwn_blocked and not rgt_blocked and not top_connect and not lft_connect:
        possible_traces.add("F")
    if not lft_blocked and not rgt_blocked and not top_connect and not dwn_connect:
        possible_traces.add("-")

    return possible_traces


def simple_fill_circuit(circuit: list[str]) -> bool:
    """Walk all unfilled squares, filling the ones with only a single possible trace.
    Squares with 0 or more than 1 possible trace are skipped.
    """
    while True:
        filled_squares = []
        h = len(circuit)
        w = len(circuit[0])

        # NOTE: Not using the filled_squares from last iteration yet. Searching whole grid each time
        for row in range(h):
            for col in range(w):

                if circuit[row][col] != '.':
                    continue

                possible_traces = find_possible_traces(circuit, row, col)

                # If there is not just one possible trace then skip
                if len(possible_traces) != 1:
                    continue

                circuit[row][col] = possible_traces.pop()
                filled_squares.append((row,col))

        if not filled_squares:
            break

def circuit_complete(circuit: list[list[str]]) -> bool:
    h = len(circuit)
    w = len(circuit[0])
    for r in range(h):
        for c in range(w):
            if circuit[r][c] == ".":
                return False

    return True

def has_subcircuits(circuit) -> bool:
    all_traces = set()
    h = len(circuit)
    w = len(circuit[0])
    for r in range(h):
        for c in range(w):
            if circuit[r][c] != "#":
                all_traces.add((r,c))

    # Check that all traces can be visited in a single loop
    prev_r, prev_c = None, None
    r, c = all_traces.pop()
    all_traces.add((r,c))
    visited_traces = set()

    # NOTE: This is SUPER ugly!
    while True:
        visited_traces.add((r,c))

        # Try to go up
        if r > 0 and circuit[r-1][c] in {"|", "7", "F"} and ((prev_r, prev_c) != (r-1, c)):
            prev_r, prev_c = r, c
            r -= 1
            if (r,c) in visited_traces:
                return visited_traces != all_traces
            continue

        # Try to go right
        if c < w-1 and circuit[r][c+1] in {"-", "7", "J"} and ((prev_r, prev_c) != (r, c+1)):
            prev_r, prev_c = r, c
            c += 1
            if (r,c) in visited_traces:
                return visited_traces != all_traces
            continue

        # Try to go down
        if r < h-1 and circuit[r+1][c] in {"|", "J", "L"} and ((prev_r, prev_c) != (r+1, c)):
            prev_r, prev_c = r, c
            r += 1
            if (r,c) in visited_traces:
                return visited_traces != all_traces
            continue

        # Try to go left
        if c > 0 and circuit[r][c-1] in {"-", "L", "F"} and ((prev_r, prev_c) != (r, c-1)):
            prev_r, prev_c = r, c
            c -= 1
            if (r,c) in visited_traces:
                return visited_traces != all_traces
            continue

        # Only get here if couldn't walk in any other direction
        break

    return visited_traces != all_traces

def guess_trace(circuit: list[list[str]], failed_guesses: set[tuple[int,int,str]]) -> tuple[int,int,str]:
    h = len(circuit)
    w = len(circuit[0])
    for r in range(h):
        for c in range(w):
            if circuit[r][c] != ".":
                continue

            for trace in find_possible_traces(circuit, r, c):
                if (r,c,trace) in failed_guesses:
                    continue

                circuit[r][c] = trace
                return (r,c,trace)

    # Get here if the circuit is already filled OR we've made all guesses
    raise ValueError("We shouldn't have gotten here?")

def full_fill_circuit(circuit: list[str]) -> None:

    # NOTE: I'm getting sub-circuits. I don't think I'm doing every possible recursion
    def _recur(circuit) -> bool:
        # Impossible circuit found, just return
        if not simple_fill_circuit(circuit):
            return False

        if circuit_complete(circuit):
            # Circuit is done, just return
            return True
        else:
            # Otherwise we'll need to recurse with another guess
            guess_trace(circuit, failed_guesses)
            _recur(circuit)


    simple_fill_circuit(circuit)
    failed_guesses = set()
    while True:

        # Make a copy to "play" with
        temp_circuit = [[t for t in row] for row in circuit]

        # Make an initial guess by filling in one trace from the "known" circuit
        guess = guess_trace(temp_circuit, failed_guesses)

        _recur(temp_circuit)

        if circuit_complete(temp_circuit):# and not has_subcircuits(temp_circuit):
            # We succeeded!
            return temp_circuit

        failed_guesses.add(guess)

def print_circuit(circuit: list[list[str]]) -> int:
    chars = {
        "|": "│",
        "-": "─",
        "F": "┌",
        "7": "┐",
        "L": "└",
        "J": "┘",
        "#": "#",
        ".": ".",
    }
    printable_rows = ["".join([chars[c] for c in r]) for r in circuit]
    for r in printable_rows:
        print(r)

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
    circuit = full_fill_circuit(circuit)
    score = score_circuit(circuit)

    print_circuit(circuit)

    return score
