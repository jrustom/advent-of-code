# given k instructions to the reader, any positions i, j in the barcode that are k apart MUST have the same colour
# thus a specific distance d is BAD (ie a valid k cannot be of length d) if two positions are different colours are d distance apart

# e.g: rgbrgb
# d = 1 is bad since r (0) and g (1) are 1 distance apart, and are different colours
# d = 2 is bad since r (0) and b (2) are 2 distance apart and are different colours
# d = 3 is not bad because we can't find any i and j such that they are different and 3 distance apart (any multiply of this will also work)

# In this case really k is the smallest d such that d, and all its multiples up to n are good. so we need to try each d from 1 to n, see if its good or bad, and then
# find the smallest one such that it and all its multiples are good
import sys

with open("./input.txt") as barcodes:
    total_instructions = 0

    # part 2 enabled:
    if len(sys.argv) > 1 and sys.argv[1] == "True":
        barcodes = ["".join(barcode.strip() for barcode in barcodes)]

    for barcode in barcodes:

        barcode_length = len(barcode.strip())

        # Store different d's and track which are good or bad
        distances = {}

        for d in range(1, barcode_length):
            # Check if this distance works
            i, j = 0, d
            while j < barcode_length:
                if barcode[i] != '?' and barcode[j] != '?' and barcode[i] != barcode[j]:
                    distances[d] = False
                    break
                i += 1
                j += 1

            if d not in distances:
                distances[d] = True


        min_instruction = barcode_length
        for k in range(1, barcode_length):
            base_k = k
            valid = True
            while k < barcode_length:
                if not distances[k]:
                    valid = False
                    break
                k += base_k

            if valid:
                min_instruction = base_k
                break

        total_instructions += min_instruction

    print(total_instructions)
