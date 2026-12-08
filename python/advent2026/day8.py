import pathlib
            
def part1(f_path: pathlib.Path) -> str:
    with open(f_path) as f_in:
        seed = f_in.readline().strip().split(": ")[-1]
        start = f_in.readline().strip().split(": ")[-1]
        end = f_in.readline().strip().split(": ")[-1]

    start = int(start)
    end = int(end)

    i = 0
    while len(seed) < start+end:
        seed = seed+seed[i:i+i+1][::-1]
        i += 1

    return seed[start-1:start+end-1]

def part2(f_path: pathlib.Path) -> str:
    with open(f_path) as f_in:
        seed = f_in.readline().strip().split(": ")[-1]
        start = f_in.readline().strip().split(": ")[-1]
        end = f_in.readline().strip().split(": ")[-1]

    start = int(start)+100000000000000 # NOTE: Too long to actually build
    end = int(end)

    i = 0
    while len(seed) < start+end:
        seed = seed+seed[i:i+i+1][::-1]
        i += 1

    return seed[start-1:start+end-1]
