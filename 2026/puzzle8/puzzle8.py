"""
Seed: hrcqnwdf
Password start: 1454
Password length: 16
"""

"""
            |   |
# a b c d e a c b e d  c  c  a
# 0 1 2 3 4 5 6 7 8 9 10 11 12
# 0 0 0 0 0 1 2 2 3 3  3  4  4



if copied from step 1, we know it must be from fist position
if from 10th step, it must be from 10th position + (10 - pos of char)

index 12
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
            ^

step 4 pos 1 -> must be copied from pos 3 + (3 - 1) = 5

                                                                   ^
step 11 pos 7 -> must be copied from position 10 + (10 - 7) = 13


"""
from math import isqrt

seed_string = "hrcqnwdf"
start = 1454 + 100000000000000
length = 16


seed = {i: seed_string[i] for i in range(len(seed_string))}

password = ""

# for each of the indices, find which step would write them, this will make it easier

def larger_root_floor(a, b, c):
    """Larger root of ax² + bx + c = 0, rounded down (integers, a > 0)"""
    return (-b + isqrt(b*b - 4*a*c)) // (2*a)

def find_step(index):
    return larger_root_floor(1, -1, -2 * (index - len(seed_string)))

def find_char(i):
    if i in seed: 
        return seed[i]

    # Find what step this index was written from
    step = find_step(i)
    pos = i - ((step**2 - step) // 2 + len(seed_string))
    char = find_char((step-1) + (step-1 - pos))
    seed[i] = char
    return char


for i in range(start-1, (start-1)+length):
    password += find_char(i)


print(password)
