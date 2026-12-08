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

    # NOTE: Too long to actually build (100 Trillion!)
    # NOTE: how many iterations would it take to get a string that long?
    # NOTE:   Iteration | Str len
    # NOTE:   --------- | -------
    # NOTE:           0 |       5
    # NOTE:           1 |       6
    # NOTE:           2 |       8
    # NOTE:           3 |       11
    # NOTE:           4 |       15
    # NOTE:           n | 5 + [(n+1)(n+2)/2]
    # NOTE:
    # NOTE: I plugged this into wolfram alpha and it's ~14M iterations to get to 100 Trillion

    start = int(start)+100000000000000
    end = int(end)

    #i = 0
    #while len(seed) < 500000000:#start+end:
    #    seed = seed+seed[i:i+i+1][::-1]
    #    i += 1

    # Just seeing how long 14 million iterations takes (it's very fast)
    for i in range(int(14e6)):
        i+1

    breakpoint()

    return seed[start-1:start+end-1]
