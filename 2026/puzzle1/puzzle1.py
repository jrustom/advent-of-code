from collections import defaultdict
import math

freqs = defaultdict(int)

with open("./input.txt", "r") as input:
    for id in input:
        freqs[int(id)] += 1

sorted_freqs = sorted(freqs.items(), key=lambda item: item[1], reverse=True) 


print(math.prod(item[0] for item in sorted_freqs[:3]))


## Part 2

print(math.prod(item[0] for item in sorted_freqs[-3:]))
