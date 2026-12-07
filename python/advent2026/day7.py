import pathlib

class Clue:
    def __init__(self, name: str):
        self.name = name

        self.visited = False
        self.x = None
        self.y = None

        self.offsets = {}
        self.betweens = []


def parse_map(f_path: pathlib.Path): # TODO typehint 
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

                # We can store the other offset direction
                #if ref not in clues:
                #    clues[ref] = Clue(ref)

                #clues[ref].offsets[point] = (-int(x), -int(y))

            if "between" in line:
                point,ref1_ref2 = line.split(" is between ", maxsplit=1)
                ref1,ref2 = ref1_ref2.split(" and ", maxsplit=1)

                if point not in clues:
                    clues[point] = Clue(point)

                clues[point].betweens.append((ref1, ref2))
            
    return clues

def part1(f_path: pathlib.Path) -> str:
    clues = parse_map(f_path)

    def recur(point) -> tuple[int, int]:
        # NOTE concerned about looping. Need to mark visited points?
        #if clues[point].visited:
        #    return 0

        #clues[point].visited = True
        if clues[point].x:
            return (clues[point].x, clues[point].y)

        if clues[point].offsets:
            # NOTE not sure how to handle multiple offset hints
            for next_point in clues[point].offsets:
                offset_x,offset_y = clues[point].offsets[next_point]
                x,y = recur(next_point)
                return (x+offset_x, y+offset_y)

        if clues[point].betweens:
            # NOTE not sure how to handle multiple between hints
            for (point_a, point_b) in clues[point].betweens:
                xa,ya = recur(point_a)
                xb,yb = recur(point_b)
                return ((xa+xb)//2, (ya+yb)//2)

    x,y = recur("SHOVEL")
    return f"{x},{y}"

def part2(f_path: pathlib.Path) -> int:
    return 0