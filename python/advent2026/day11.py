import pathlib

class Instruction:
    def __init__(self, l: str):
        self.s = l
        tokens = l.split()
        self.op = tokens[3]
        if self.op == "+":
            self.value = int(tokens[4])
        else:
            self.value = int(tokens[2])

        self.cond = None
        self.thresh = None
        if len(tokens) == 9:
            self.cond = tokens[-2]
            self.thresh = int(tokens[-1])

    def __repr__(self) -> str:
        return self.s

    def next(self, acc: int) -> int:
        if self.cond == "<" and acc >= self.thresh:
            return acc
        if self.cond == ">" and acc <= self.thresh:
            return acc

        if self.op == "+":
            return acc + self.value
        elif self.op == "-":
            return self.value - acc
        else:
            raise ValueError("Incorrect parsing or input")

    def priors(self, acc: int) -> set[int]:
        prior_accs = set()
        if self.op == "+":
            prior_acc = acc - self.value
        elif self.op == "-":
            prior_acc = self.value - acc
        else:
            raise ValueError("Incorrect parsing or input")

        if self.cond is None:
            # No conditional. just return a single prior 
            prior_accs.add(prior_acc)
            return prior_accs

        else:
            # If there's a conditional then we may return two prior values
            if self.cond == "<" and prior_acc < self.thresh:
                prior_accs.add(prior_acc)
            if self.cond == "<" and acc >= self.thresh:
                prior_accs.add(acc)
            if self.cond == ">" and prior_acc > self.thresh:
                prior_accs.add(prior_acc)
            if self.cond == ">" and acc <= self.thresh:
                prior_accs.add(acc)

        return prior_accs

        
class Computer:
    def __init__(self, f_path: pathlib.Path):
        self.acc = 2026
        self.instructions = self.load_instructions(f_path)

    def load_instructions(self, f_path: pathlib.Path) -> list[Instruction]:
        with open(f_path) as f_in:
            return [Instruction(l) for l in f_in]

    def forward_pass(self) -> int:
        """Part 1 forward pass."""
        for instruction in self.instructions:
            self.acc = instruction.next(self.acc)

        return self.acc

    def naive_reverse_pass(self) -> int:
        """Part 2 reverse pass counting the number of possible starting states."""
        currents = set([self.acc])
        priors = set()

        for i,instruction in enumerate(self.instructions[::-1]):
            print(f"At instruction {i} there are {len(currents)} to explore")
            for current in currents:
                priors.update(instruction.priors(current))

            currents = priors
            priors = set()

        return len(currents)


def part1(f_path: pathlib.Path) -> int:
    computer = Computer(f_path)
    return computer.forward_pass()

def part2(f_path: pathlib.Path) -> int:
    # NOTE: need to count the number of possible starting states
    # NOTE: that would result in a final value of 2026
    #
    # NOTE: Naively we can work backwards, keeping track of all values
    # NOTE: we've hit. This scales as 2^n where n is the number of conditional steps
    #
    # NOTE: Plan is:
    # NOTE: (1) Write a function that parses the directions since that will be required by both parts
    # NOTE: (2) Write a naive part2 solution that should be fast enough on the example data, but not the actual data
    # NOTE: (3) Start thinking of a better solution
    # NOTE:     - Initial thoughts are that naively the answer is always 2^n where n is the number of conditional steps
    # NOTE:       except that this will overcount situations where after two steps we reach the same number from two paths.
    # NOTE:     - Simply storing all observed values is likely not possible since 2^n scales so fast
    # NOTE:     - Maybe instead we can find out how often we end up at the same state and use that to dedup the counts?
    computer = Computer(f_path)
    return computer.naive_reverse_pass()