#! /usr/bin/env python
import sys


def main():
    if len(sys.argv) != 2:
        print(f"Usage {sys.argv[0]} <filename>")
        return
    part1(sys.argv[1])
    part2(sys.argv[1])

def find(s, c):
    return [idx for idx, char in enumerate(s) if char==c]

def part1(filename: str):
    letters = "roygbv"
    with open(filename, "r") as f:
        cost = 0
        while line := f.readline().strip():
            for modulus in range(1, len(line)+1):
                lidx = {letter: { el % modulus for el in find(line, letter) } for letter in letters}
                # print(modulus, ": ", {key: val for key, val in lidx.items() if val})            
                individual_lengths = sum(len(val) for _, val in lidx.items() )
                collected_lengths = len({item for _, val in lidx.items() for item in val})
                # print(individual_lengths, collected_lengths)
                if individual_lengths==collected_lengths:
                    # print(line, ": Solution:", modulus, ":", {key: val for key, val in lidx.items() if val})
                    cost += modulus
                    break 
                
        print(cost)
                # If all sets contain distinct elements solved
            

# v??r?r???g
#[v?gr?r?]

            


# ????? < base case =1
# ????gv < idx(g) = 4, idx(v) = 5 Relatively prime , one instruction each?
# ?????goo  g=6, o=7, o=8 ANS 3
#           1,2,3   1,7  2,2,2 
#            [o,o,g]
# ?????ogo  o=6, g=7, o=8 ANS 2 this case, the 
#          1,2,3,6 1,7   2,2,2
# ybbb???? 
# vyb??b?? vybvybvyb  why? 2 and 5 are relatively prime pis mig i øret, use order 3 and 6 instead.
#           v 1    y 2     b 3  b 6 
#                   1,2     1,3  1,2,3,6
# ??rv?v??
# vg???o ANS 3
# vg????o ANS 4
# vg??o ANS 5
# ITerate??? Give it an index in the solution guess
# [] == 1 
# [r] == 1
# [rg] == 2
# The "prime" factors (and 1) of each characters index is the possible positions it can take. in position 6, you can be 1, 2, 3 or 6
# Place the numbers in the lowest unoccupied "positions" possible . The highest occupied is the cost
# Remember that the factors need to be present for all instances of each letter
# If the factor is on both numbers, you can combine them. If they are not they are two individual ones...
# prefer combined factors? 
# Give an example where this is not optimal?
# Something with hiiiiiigh factors apart from 2.
# v??r?r???g      v 1   r 4   r 6   g 10
#                   1     1, 2        1, 2, 5, 10
#                 Should be 5?  vr??g
# Problem! If I reduce by a factor of 5 I need to do this everywhere???  Everything needs to be "mod" this number, and where do they then fit in????
# Mod the highest possible prime factor should be possible!



# What is the lowest modulo that fits all the numbers
# 



def part2(filename: str):
    with open(filename, "r") as f:
        lines = ''
        while line := f.readline().strip():
            lines+=line
        line = lines
        letters = "roygbv"
        for modulus in range(6, len(line)+1):
            lidx = {letter: { el % modulus for el in find(line, letter) } for letter in letters}
            individual_lengths = sum(len(val) for _, val in lidx.items() )
            collected_lengths = len({item for _, val in lidx.items() for item in val})
            if individual_lengths==collected_lengths:
                cost = modulus
                break

        print(cost)


if __name__ == "__main__":
    main()
