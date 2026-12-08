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

def get_letter(seed: str, index: int) -> str:

    # Go backwards one processing step at a time
    # 1. Find what step (n) added our index of interest
    #    - If we're in step 0, then we're done! 
    # 2. Find the position of the end of the prior step
    #    - NOTE: be careful about landing directly on a step I think
    # 3. Then get the offset of the index to that position
    #
    # 3. We know that in (step n), n values were added to the end
    #    of the result of (step n-1) and they were sourced from
    #    (position step) after being reversed

    # NOTE: might be a float because it's offset from the start of the step
    # NOTE: rounding down with int() gives the prior step ???
    step = int(index_to_step(seed, index))

    while step > 0:

        step_start = len(seed)+(step*(step-1))/2 # NOTE: not sure why it's -1
        offset_within_step = index-int(step_start)

        # step 2 added 2 elements from positions [1,2]     in order [2,1]
        # step 3 added 3 elements from positions [2,3,4]   in order [4,3,2]
        # step 4 added 4 elements from positions [3,4,5,6] in order [5,4,3,2]
        # step n added n elements from positions [n-1, n, n+1, ..., 2n-2] in reverse order
        # so being offset 0 means index 2n-2, being offset 1 means index 2n-1, so it's 2n-2+offset 
        index = 2*step-2-offset_within_step

        step = int(index_to_step(seed, index))

    return seed[index]

def part2(f_path: pathlib.Path) -> str:
    with open(f_path) as f_in:
        seed = f_in.readline().strip().split(": ")[-1]
        start = f_in.readline().strip().split(": ")[-1]
        end = f_in.readline().strip().split(": ")[-1]

    start = int(start)+100000000000000-1 #subtract 1 because 1-index
    end = int(end)

    answer = ""
    for index in range(start,start+end):
        answer += get_letter(seed, index)

    return answer
