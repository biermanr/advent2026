import pathlib

def find_min_operations(barcode) -> int:

    # Try to find repeating k-mers starting from k = 1-mer up to the full length
    for k in range(1, len(barcode)+1):

        # Create a k-mer that we"ll compare against the barcode
        kmer = ["?"]*k
        fit = True

        # Read the barcode in k-mer sized chunks and check for violations in the kmer
        for i in range(0, len(barcode), k):
            for j in range(k):

                # If we"re past the end of the barcode then we"re good
                if i+j >= len(barcode):
                    continue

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

                # Otherwise the barcode and kmer must not match and neither is "?" so the kmer doesn"t work
                fit = False

        # The kmer fit, return the k
        if fit:
            return k


def part1(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        return sum(find_min_operations(barcode.strip()) for barcode in f_in)


def part2(f_path: pathlib.Path) -> int:
    with open(f_path) as f_in:
        barcode = "".join(l.strip() for l in f_in.readlines())
        return find_min_operations(barcode)