import pathlib
import math
            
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

def index_to_step(seed: str, index: int) -> int:
    """Return the step that wrote the specific index.
    
    For example, if seed is abcde, then indices 0 through 4 would be iteration 0

    Works by:
    - let L be the length of the passcode after iteration n

      L = len(seed)+n(n+1)/2

      0 = n^2 + n + 2*len(seed) - 2*L

      Then solve with quadratic equation
    """
    if index < len(seed):
        return 0

    c = 2*(len(seed) - index)
    step = (1 + math.sqrt(1-4*c))/2
    return step

def part2(f_path: pathlib.Path) -> str:
    with open(f_path) as f_in:
        seed = f_in.readline().strip().split(": ")[-1]
        start = f_in.readline().strip().split(": ")[-1]
        end = f_in.readline().strip().split(": ")[-1]

    start = int(start)+100000000000000
    end = int(end)

    #i = 0
    #while len(seed) < 500000000:#start+end:
    #    seed = seed+seed[i:i+i+1][::-1]
    #    i += 1


    return "WRONG"
