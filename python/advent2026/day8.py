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
    # NOTE: So it's solving a quadratic
    # NOTE: - simplifying saying n^2 = 100Trillion, requires 10M iterations which is an upper limit
    # NOTE: - simplifying saying n^3 = 100Trillion, requires 46,000 iterations which is a lower limit
    # NOTE:
    # NOTE: So with 10M as an upper-bounds, it's feasible to me that we would do every iteration, we just wouldn't build the entire string

    start = int(start)+100000000000000
    end = int(end)

    # NOTE: naively hope to see a pattern of the start index of the original seed? (only see it at 0 and 11029 after 50M length string)
    inds = [0]

    i = 0
    while len(seed) < 500000000:#start+end:
        seed = seed+seed[i:i+i+1][::-1]
        
        found_i = seed[inds[-1]+1:].find("abcde")
        if found_i > 0:
            inds.append(found_i)
        i += 1

    breakpoint()

    return seed[start-1:start+end-1]
