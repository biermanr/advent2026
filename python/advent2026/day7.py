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
        self.symbolic_offsets = []

        self.visited_offsets = {}
        self.visited_betweens = {}
        self.visited_symbolic_offsets = {}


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

                # If "B is between A and C" then we also know:
                # - A is B-C away from B
                # - C is B-A away from B
                if ref1 not in clues:
                    clues[ref1] = Clue(ref1)
                clues[ref1].symbolic_offsets.append((point, ref2))
                clues[ref1].visited_symbolic_offsets[(point, ref2)] = False

                if ref2 not in clues:
                    clues[ref2] = Clue(ref2)
                clues[ref2].symbolic_offsets.append((point, ref1))
                clues[ref2].visited_symbolic_offsets[(point, ref1)] = False


    return clues

def recur(point: str, clues) -> tuple[int, int]:

    # If we know the x,y then just return it
    if clues[point].x:
        return (clues[point].x, clues[point].y)

    # Try the offsets clues
    for next_point in clues[point].offsets:
        if clues[point].visited_offsets[next_point]:
            continue

        clues[point].visited_offsets[next_point] = True

        offset_x,offset_y = clues[point].offsets[next_point]

        # NOTE: This is kind of ugly, only return if the results are not implicitly null
        results = recur(next_point, clues)
        if not results:
            continue

        x,y = results
        return (x+offset_x, y+offset_y)

    # Try the "between" clues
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

    # Try the symbolic offset clues
    for (mid, other) in clues[point].symbolic_offsets:
        if clues[point].visited_symbolic_offsets[(mid, other)]:
            continue

        clues[point].visited_symbolic_offsets[(mid, other)] = True

        mid_results = recur(mid, clues)
        other_results = recur(other, clues)
        if not mid_results or not other_results:
            continue

        mid_x,mid_y = mid_results
        other_x,other_y = other_results
        return (2*mid_x-other_x,2*mid_y-other_y)


            
def part1(f_path: pathlib.Path) -> str:
    clues = parse_map(f_path)
    #x,y = recur("SHOVEL", clues)
    #return f"{x},{y}"
    return ""

def part2(f_path: pathlib.Path) -> str:

    clues = parse_map(f_path)

    # This is a hail-mary of filling in the coords of as many points as possible
    while clues["X"].x is None:
        num_coords_found = 0
        for point in clues:
            if clues[point].x:
                continue
            result = recur(point, clues)
            if result:
                num_coords_found += 1
                x,y = result
                clues[point].x = x
                clues[point].y = y

            # Unvisit all clues
            for p in clues:
                for pp in clues[p].visited_offsets:
                    clues[p].visited_offsets[pp] = False
                for pp in clues[p].visited_betweens:
                    clues[p].visited_betweens[pp] = False
                for pp in clues[p].visited_symbolic_offsets:
                    clues[p].visited_symbolic_offsets[pp] = False

        print("Found", num_coords_found)

    x = clues["X"].x
    y = clues["X"].y
    return f"{x},{y}"