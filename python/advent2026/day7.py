import pathlib
import numpy as np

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

                # Store the other offset direction
                if ref not in clues:
                    clues[ref] = Clue(ref)

                clues[ref].offsets[point] = (-int(x), -int(y))

            if "between" in line:
                point,ref1_ref2 = line.split(" is between ", maxsplit=1)
                ref1,ref2 = ref1_ref2.split(" and ", maxsplit=1)

                if point not in clues:
                    clues[point] = Clue(point)

                clues[point].betweens.append((ref1, ref2))

                # If "B is between A and C" then we also know:
                # - A is B-C away from B
                # - C is B-A away from B
                if ref1 not in clues:
                    clues[ref1] = Clue(ref1)
                clues[ref1].symbolic_offsets.append((point, ref2))

                if ref2 not in clues:
                    clues[ref2] = Clue(ref2)
                clues[ref2].symbolic_offsets.append((point, ref1))


    return clues

def recur(point: str, clues, used_clues, found_coords) -> tuple[int, int]:
    #print(f"At {point} with {len(found_coords)} id'd points")

    # If we know the x,y then just return it
    if clues[point].x:
        return (clues[point].x, clues[point].y)

    # Try the offsets clues
    for next_point in clues[point].offsets:
        offset_clue = ("offset", point, next_point)
        if offset_clue in used_clues:
            continue

        used_clues = used_clues | {offset_clue}

        offset_x,offset_y = clues[point].offsets[next_point]

        # NOTE: This is kind of ugly, only return if the results are not implicitly null
        if next_point in found_coords:
            results = found_coords[next_point]
        else:
            results = recur(next_point, clues, used_clues, found_coords)
        if not results:
            continue
        found_coords[next_point] = results

        x,y = results
        return (x+offset_x, y+offset_y)

    # Try the "between" clues
    for (point_a, point_b) in clues[point].betweens:
        between_clue = ("between", point, point_a, point_b)
        if between_clue in used_clues:
            continue

        used_clues = used_clues | {between_clue}

        if point_a in found_coords:
            results_a = found_coords[point_a]
        else:
            results_a = recur(point_a, clues, used_clues, found_coords)
        if not results_a:
            continue
        found_coords[point_a] = results_a
        xa,ya = results_a

        if point_b in found_coords:
            results_b = found_coords[point_b]
        else:
            results_b = recur(point_b, clues, used_clues, found_coords)
        if not results_b:
            continue
        found_coords[point_b] = results_b
        xb,yb = results_b

        return ((xa+xb)//2, (ya+yb)//2)

    # Try the symbolic offset clues
    for (mid, other) in clues[point].symbolic_offsets:
        symbolic_offset_clue = ("symbolic_offset", point, mid, other)
        if symbolic_offset_clue in used_clues:
            continue

        used_clues = used_clues | {symbolic_offset_clue}

        if mid in found_coords:
            mid_results = found_coords[mid]
        else:
            mid_results = recur(mid, clues, used_clues, found_coords)
        if mid_results:
            found_coords[mid] = mid_results

        if other in found_coords:
            other_results = found_coords[other]
        else:
            other_results = recur(mid, clues, used_clues, found_coords)
        if other_results:
            found_coords[other] = other_results

        if not mid_results or not other_results:
            continue

        mid_x,mid_y = mid_results
        other_x,other_y = other_results
        return (2*mid_x-other_x,2*mid_y-other_y)


            
def part1(f_path: pathlib.Path) -> str:
    clues = parse_map(f_path)
    used_clues = set()
    x,y = recur("SHOVEL", clues, used_clues, {})
    return f"{x},{y}"

def linear_system(clues, axis="x"):
    # All the rules are really just a system of linear equations for x and y separately.
    point_to_index = {p:i for i,p in enumerate(clues)}
    n = len(point_to_index)

    coef_matrix = []
    constant_vector = []

    for point in clues:
        i = point_to_index[point]

        # - A at (1,2) then that translates to coefficiants [1, 0, 0, etc] and contants [1]
        if clues[point].x is not None:
            coef_row = np.zeros(n)
            coef_row[i] = 1
            coef_matrix.append(coef_row)
            constant_vector.append(clues[point].x if axis == "x" else clues[point].y)

        # - B at +1,-1 A is [-1, 1, 0, 0, etc] and [1]
        for next_point in clues[point].offsets:
            next_point_index = point_to_index[next_point]
            offset_x,offset_y = clues[point].offsets[next_point]
            coef_row = np.zeros(n)
            coef_row[i] = 1
            coef_row[next_point_index] = -1
            coef_matrix.append(coef_row)
            constant_vector.append(offset_x if axis == "x" else offset_y)

        # - C between A and B is [-1, -1, 2, 0, 0, etc] and [0]
        for (point_a, point_b) in clues[point].betweens:
            a_index = point_to_index[point_a]
            b_index = point_to_index[point_b]
            coef_row = np.zeros(n)
            coef_row[i] = 2
            coef_row[a_index] = -1
            coef_row[b_index] = -1
            coef_matrix.append(coef_row)
            constant_vector.append(0)
    
    coef_matrix = np.array(coef_matrix)
    constant_vector = np.array(constant_vector)

    results, _, _, _ = np.linalg.lstsq(coef_matrix, constant_vector)

    value = round(results[point_to_index["X"]])
    return value


def part2(f_path: pathlib.Path) -> str:
    clues = parse_map(f_path)
    x = linear_system(clues, axis="x")
    y = linear_system(clues, axis="y")
    return f"{x},{y}"
