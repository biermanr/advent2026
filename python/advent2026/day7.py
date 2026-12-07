import pathlib
import matplotlib.pyplot as plt

CLUES = {}

# TODO: Make into a dataclass
class Clue:
    def __init__(self, name: str):
        self.name = name

        self.visited = False
        self.x = None
        self.y = None

        self.offsets = {}
        self.betweens = []


def parse_map(f_path: pathlib.Path) -> None:

    with open(f_path) as f_in:
        for line in f_in:
            line = line.strip()
            if "is at" in line:
                point,coords = line.split(" is at ", maxsplit=1)
                x,y = coords.split(",")
                if point not in CLUES:
                    CLUES[point] = Clue(point)

                CLUES[point].x = int(x)
                CLUES[point].y = int(y)

            if "from" in line:
                point,offset_ref = line.split(" is ", maxsplit=1)
                offset,ref = offset_ref.split(" from ", maxsplit=1)
                x,y = offset.split(",")

                if point not in CLUES:
                    CLUES[point] = Clue(point)

                CLUES[point].offsets[ref] = (int(x), int(y)) 

                # We can store the other offset direction
                #if ref not in CLUES:
                #    CLUES[ref] = Clue(ref)

                #CLUES[ref].offsets[point] = (-int(x), -int(y))

            if "between" in line:
                point,ref1_ref2 = line.split(" is between ", maxsplit=1)
                ref1,ref2 = ref1_ref2.split(" and ", maxsplit=1)

                if point not in CLUES:
                    CLUES[point] = Clue(point)

                CLUES[point].betweens.append((ref1, ref2))

def recur(point) -> tuple[int, int]:
    # NOTE concerned about looping. Need to mark visited points?
    #if CLUES[point].visited:
    #    return 0

    #CLUES[point].visited = True
    if CLUES[point].x:
        return (CLUES[point].x, CLUES[point].y)

    if CLUES[point].offsets:
        # NOTE not sure how to handle multiple offset hints
        for next_point in CLUES[point].offsets:
            offset_x,offset_y = CLUES[point].offsets[next_point]
            x,y = recur(next_point)
            return (x+offset_x, y+offset_y)

    if CLUES[point].betweens:
        # NOTE not sure how to handle multiple between hints
        for (point_a, point_b) in CLUES[point].betweens:
            xa,ya = recur(point_a)
            xb,yb = recur(point_b)
            return ((xa+xb)//2, (ya+yb)//2)
            
def part1(f_path: pathlib.Path) -> str:
    parse_map(f_path)

    x,y = recur("SHOVEL")
    return f"{x},{y}"

def part2(f_path: pathlib.Path) -> str:

    # NOTE: I thought the answer would just be recur("X"), but there isn't an X!
    # NOTE: I think it instead means that the points on the map draw out a large X
    # NOTE: so I guess I need to get the coordinates of every point? I can try just looping?
    #
    # NOTE: Update, trying to get the coordinates of every point gives key errors.
    # NOTE: For example in the small example we have "G is +0,-0 from H" but we don't
    # NOTE: have any info on H and can't find G any other way. So right now I just skip
    # NOTE: when there is a keyerror. I can place 226 points, and skip 393 points on the
    # NOTE: real input. I'll just look at the graph of the points I have and visualy look
    # NOTE: for an X.
    #
    # NOTE: Update, I can't visually see the X in the image
    #
    # NOTE: I naively tried a second pass to see if that fills in any more info, but it doesn't
    parse_map(f_path)

    xs = []
    ys = []
    skipped_points = 0
    for point in CLUES:
        try:
            x,y = recur(point)
            CLUES[point].x = x
            CLUES[point].y = y
            xs.append(x)
            ys.append(y)
        except KeyError:
            skipped_points += 1
            continue

    print(f"Found {len(xs)} points")
    print(f"Skipped {skipped_points} points")

    # NOTE: can't visually see an X. Maybe I'm skipping the X points?
    # NOTE: This is zooming in on a dense region but I still don't see an X
    plt.scatter(xs, ys)
    plt.xlim(19_000, 21_000)
    plt.ylim(17_000, 21_000)
    plt.savefig("plot_day7.png")
    plt.close()

    breakpoint()