import pathlib

def find_min_operations(barcode) -> int:
    """Return the minimum number of operations."""

    def _k_length_solution_exists(k) -> bool:
        """Helper function so I can return early on mismatches."""

        kmer = ["?"]*k

        # Read the barcode in k-mer sized chunks and check for violations in the kmer
        for i in range(0, len(barcode), k):
            for j in range(k):

                # If we"re past the end of the barcode then the kmer must have entirely fit
                if i+j >= len(barcode):
                    return True

                # If the barcode has a ? here then it will fit the kmer
                if barcode[i+j] == "?":
                    continue

                # If the barcode and the kmer match at this position then the kmer fits
                if barcode[i+j] == kmer[j]:
                    continue

                # If the kmer is still undecided at this position then set it to the barcode
                if kmer[j] == "?":
                    kmer[j] = barcode[i+j]
                    continue

                # Otherwise the barcode and kmer disagree and neither is "?" so this kmer doesn't work
                return False

        return True

    # Try to find repeating k-mers starting from k = 1-mer up to the full length minus one
    for k in range(1, len(barcode)):
        if _k_length_solution_exists(k):
            return k

    # If no k-mer smaller than the barcode length has been found, then we require len(barcode) instructions
    return len(barcode)


def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        return sum(find_min_operations(barcode.strip()) for barcode in f_in)


def part2(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        barcode = "".join(l.strip() for l in f_in.readlines())
        return find_min_operations(barcode)