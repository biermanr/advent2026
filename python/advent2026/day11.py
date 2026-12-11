import pathlib
import functools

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
            for current in currents:
                priors.update(instruction.priors(current))

            currents = priors
            priors = set()

        return len(currents)

    def recursive_reverse_pass(self) -> int:
        """Part 2 reverse pass DFS build sets of solutions and intersect them up"""

        instructions = self.instructions[::-1]


        @functools.lru_cache
        def _recur(acc: int, depth: int) -> set[int]:
            node_set = set()
            priors = instructions[depth].priors(acc)

            if depth == len(instructions)-1:
                return set(priors)

            for prior in instructions[depth].priors(acc):
                node_set.update(_recur(prior, depth+1))

            return node_set

        return _recur(self.acc, 0)


def part1(f_path: pathlib.Path) -> int:
    computer = Computer(f_path)
    return computer.forward_pass()

def part2(f_path: pathlib.Path) -> int:
    # NOTE: Update after getting the naive implementation working
    #  - The code is kind of ugly, but works. Have a class with basically a part1 and part2 method 
    #  - Took me a while to realize that even if an instruction has a conditional, it doesn't
    #    definitely mean there will be a branch occurring. For example the only possible prior
    #    of "acc = acc + 6 if acc < 2030" is 2020. 2026 doesn't work because it would have been
    #    advanced to 2032 since it's less than 2030.
    #  - So there's actually less branching than I realized, but it's still too much for the naive solution
    #    of keeping track of all the possibilities after each instruction
    #
    #  - Every possibility after instruction i will have had at least 1 and at most 2
    #    prior possible values from before the instruction.
    #  
    # NOTE: Start thinking of a better solution
    #  - Initial thoughts are that naively the answer is always 2^n where n is the number of conditional steps
    #    except that this will overcount situations where after two steps we reach the same number from two paths.
    #  - Simply storing all observed values is likely not possible since 2^n scales so fast
    #  - Maybe instead we can find out how often we end up at the same state and use that to dedup the counts?
    #
    # NOTE: Maybe I can just do a DFS to build a tree to the "final original" values keeping track of how many
    #       solutions each node further down has? This would require getting a complete "lowest" level, which
    #       is just as hard as trying every level? No, not necessarily. 
    #
    #       Let's say there are only 4 instructions that have a possibility of branching (A, B, C, D).
    #       For a given acc, each of these will produce either one or two prior accs. For example
    #       a1b1c1d1 is the frist output result of applying D to the acc a1b1c1. a1b1c1d2 is the other
    #       possible result
    #
    #       2026 -> a1 -> a1b1 -> a1b1c1 -> a1b1c1d1
    #          |             |         |
    #          |             |         L -> a1b1c1d2
    #          |             |
    #          |             L -> a1b1c2 -> a1b1c2d1
    #          |                       |
    #          |                       L -> a1b1c2d2
    #          |
    #          L -> a2
    #
    #       
    #       At this point we know a1b1c1 can't have any more output nodes. Same for a1b1c2.
    #       We can say that the seen results of a1b1c1 are {a1b1c1d1, a1b1c1d2} and a1b1c2 are {a1b1c2d1, a1b1c2d2}
    #       so then we can take their union for the a1b1 node without re-exploring the edges.
    # 
    #       Summary of the idea is that we reach all the down, then build knowledge as we go back up
    #
    # NOTE: Actually I don't think this helps. My current approach is to keep a set of all possible values
    #       in a BFS at each level. All of these values are going to lead to at least 1 solution and the
    #       calculations were already getting slow. I'll end up storing the same amount of data if I
    #       do the tree-based approach since I'll still be building a unique set of solutions 
    #
    # NOTE: Actually, while letting the naive solution run for a while, I see that the number of possible solutions increases
    #       AND decreases! For example at instruction 83 there are 63,258,020 elements in the set, but then at instruction
    #       84 there are only 58,943,750 to explore. How can this be happening? I thought each element of the set was guaranteed
    #       to have at least one prior element? Oh, it is, but many elements in the prior set could all point to the same prior element
    #      
    #       If this is true, then the BFS would be better since we are finding the final answers immediately then building back.
    #       This should guarantee that we explore the minimal sample space I believe, but can't prove right now.
    #
    #       Revisiting this. It's not that many elements in the current set all point to the same prior element, I believe only
    #       at most two current elements can point to a single prior element, but multiple of these pairwise collapsings could be
    #       occuring which is leading to the significant decrease in elements that need to be tracked


    computer = Computer(f_path)
    naive_answer = computer.naive_reverse_pass()
    #recur_answer = len(computer.recursive_reverse_pass())

    return naive_answer

