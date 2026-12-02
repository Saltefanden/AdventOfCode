#! /usr/bin/env python
import sys


def main():
    if len(sys.argv) != 2:
        print(f"Usage {sys.argv[0]} <filename>")
        return
    part1(sys.argv[1])
    part2(sys.argv[1])

char_to_num = lambda x: 'roygbv'.find(x)
dist_simple = lambda a, b: (char_to_num(b)-char_to_num(a)) % 6
dist = lambda a,b: dist_simple(a,b) if dist_simple(a,b)>0 else 6-dist_simple(a,b)

def part1(filename: str):
    with open(filename, "r") as f:
        while line := f.readline().strip():
            total_distance = 0
            current_char = 'r'
            for char in line:
                d = dist(current_char, char)
                total_distance += d
                current_char = char
            print(line, total_distance)




def part2(filename: str):
    with open(filename, "r") as f:
        while line := f.readline().strip():
            line_dict = {}
            for char in line:
                if char in line_dict:
                    line_dict[char] += 1
                else:
                    line_dict[char] = 1

            total_distance = 0
            current_char = 'r'

            while sum(val for _, val in line_dict.items()):
                max_dist_now = 0

                for char in line_dict: # Remember to pop the key!
                    this_distance = dist(current_char, char)
                    if this_distance > max_dist_now:
                        suggested_char = char
                        max_dist_now = this_distance

                total_distance += max_dist_now
                current_char = suggested_char
                line_dict[current_char] -= 1
                if line_dict[current_char] == 0:
                    line_dict.pop(current_char)

            print(line, total_distance)


if __name__ == "__main__":
    main()
