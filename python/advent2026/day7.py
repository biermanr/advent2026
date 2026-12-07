import pathlib

# TODO: Make into a dataclass
class Clue:
    def __init__(self, name: str):
        self.name = name

        self.visited = False
        self.x = None
        self.y = None

        self.offsets = {}
        self.betweens = []

        self.visited_offsets = {}
        self.visited_betweens = {}


def parse_map(f_path: pathlib.Path) -> None:
    clues = {}

    with open(f_path) as f_in:
        for line in f_in:
            line = line.strip()
            if "is at" in line:
                point,coords = line.split(" is at ", maxsplit=1)
                x,y = coords.split(",")
                if point not in clues:
                    clues[point] = Clue(point)

                clues[point].x = int(x)
                clues[point].y = int(y)

            if "from" in line:
                point,offset_ref = line.split(" is ", maxsplit=1)
                offset,ref = offset_ref.split(" from ", maxsplit=1)
                x,y = offset.split(",")

                if point not in clues:
                    clues[point] = Clue(point)

                clues[point].offsets[ref] = (int(x), int(y)) 
                clues[point].visited_offsets[ref] = False

                # Store the other offset direction
                if ref not in clues:
                    clues[ref] = Clue(ref)

                clues[ref].offsets[point] = (-int(x), -int(y))
                clues[ref].visited_offsets[point] = False

            if "between" in line:
                point,ref1_ref2 = line.split(" is between ", maxsplit=1)
                ref1,ref2 = ref1_ref2.split(" and ", maxsplit=1)

                if point not in clues:
                    clues[point] = Clue(point)

                clues[point].betweens.append((ref1, ref2))
                clues[point].visited_betweens[(ref1, ref2)] = False

                # Can we add more clues? If "A is between B and C" then we know
                # that A-B is the same offset as B-C, but we don't know what that offset might be
                # so is that helpful?

    return clues

def recur(point: str, clues) -> tuple[int, int]:
    print(point)

    if clues[point].x:
        return (clues[point].x, clues[point].y)

    if clues[point].offsets:
        for next_point in clues[point].offsets:
            if clues[point].visited_offsets[next_point]:
                continue

            clues[point].visited_offsets[next_point] = True

            offset_x,offset_y = clues[point].offsets[next_point]

            # NOTE: This is kind of ugly, only return if the results are not implicitly null
            results = recur(next_point, clues)
            if results:
                x,y = results
                return (x+offset_x, y+offset_y)

    if clues[point].betweens:
        for (point_a, point_b) in clues[point].betweens:
            if clues[point].visited_betweens[(point_a, point_b)]:
                continue

            clues[point].visited_betweens[(point_a, point_b)] = True

            results_a = recur(point_a, clues)
            if not results_a:
                continue
            xa,ya = results_a


            results_b = recur(point_b, clues)
            if not results_b:
                continue
            xb,yb = results_b

            return ((xa+xb)//2, (ya+yb)//2)

            
def part1(f_path: pathlib.Path) -> str:
    clues = parse_map(f_path)
    x,y = recur("SHOVEL", clues)
    return f"{x},{y}"

def part2(f_path: pathlib.Path) -> str:

    # NOTE: Update, there IS an X! I was searching for "X " in the input but didn't find it.
    # NOTE: I should have been looking for just X because there is a line:
    #       "NP is +7,-216 from X" which is exactly that "reflexive" info
    #       that I've been thinking about. So looks like I need to handle cycles.
    #       I'll make a custom example input that exercises this
    clues = parse_map(f_path)
    x,y = recur("X", clues)
    return f"{x},{y}"