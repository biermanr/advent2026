import pathlib
import math
            
def part1(f_path: pathlib.Path) -> str:
    with open(f_path) as f_in:
        seed = f_in.readline().strip().split(": ")[-1]
        start = f_in.readline().strip().split(": ")[-1]
        span = f_in.readline().strip().split(": ")[-1]

    start = int(start)
    span = int(span)

    i = 0
    while len(seed) < start+span:
        seed = seed+seed[i:i+i+1][::-1]
        i += 1

    return seed[start-1:start+span-1]

def index_to_step(seed: str, index: int) -> int:
    """Return the step that wrote the specific index.

    For example step 0 wrote the original seed "abcde"
                step 1 wrote the index after   "abcdea"
                step 2 wrote the 2 indices     "abcdeabc"
    
    Works by:
    - let L be the length of the passcode after iteration n

      L = len(seed)+n(n+1)/2

      0 = n^2 + n + 2*len(seed) - 2*L

      Then solve with quadratic equation
    """
    if index < len(seed):
        return 0

    c = 2*(len(seed) - index)
    step = (-1 + math.isqrt(1-4*c))//2
    step += 1 # we floor so it's the step before and we need to add one
    return step

def get_letter(seed: str, index: int) -> str:
    """Get the letter at an index in the passcode.

    Go backwards one processing step at a time
    1. Find what step (n) added our index of interest
       - If we're in step 0, then we're done! 
    2. Find the position of the end of the prior step
    3. Then get the offset of the index to that position
    4. We know that in (step n), n values were added to the end
       of the result of (step n-1) and they were sourced from
       (position step) after being reversed, so undo this
    """

    while index >= len(seed):

        step = index_to_step(seed, index)
        step_start = len(seed)+(step*(step-1))//2 # NOTE: not sure why it's -1. (because this is getting the end of the prior step)
        offset_within_step = index-step_start

        # step 0 is the original starting seed and index < len(seed), so step>0
        # step 1 added 1 element  from positions [0]       in order [0]
        # step 2 added 2 elements from positions [1,2]     in order [2,1]
        # step 3 added 3 elements from positions [2,3,4]   in order [4,3,2]
        # step 4 added 4 elements from positions [3,4,5,6] in order [5,4,3,2]
        # step n added n elements from positions [n-1, n, n+1, ..., 2n-2] in reverse order
        # so being offset 0 means index 2n-2, being offset 1 means index 2n-1, so it's 2n-2-offset 
        index = 2*step-2-offset_within_step

    return seed[index]

def part2(f_path: pathlib.Path) -> str:
    with open(f_path) as f_in:
        seed = f_in.readline().strip().split(": ")[-1]
        start = f_in.readline().strip().split(": ")[-1]
        span = f_in.readline().strip().split(": ")[-1]

    start = int(start)+100000000000000-1 #subtract 1 because 1-index
    span = int(span)

    answer = ""
    for index in range(start,start+span):
        answer += get_letter(seed, index)

    return answer
