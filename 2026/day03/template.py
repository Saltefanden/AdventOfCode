#! /usr/bin/env python
import sys


def main():
    if len(sys.argv) != 2:
        print(f"Usage {sys.argv[0]} <filename>")
        return
    part1(sys.argv[1])
    part2(sys.argv[1])


def count(grid: list):
    nrows = len(grid)
    ncols = len(grid[0])
    nsquares = 0
    for ridx, row in enumerate(grid):
        for cidx, char in enumerate(row):
            if char == "#":
                for i in range(1, min(nrows-ridx, ncols-cidx)):
                    top_right = grid[ridx][cidx + i] == "#"
                    bot_left = grid[ridx+i][cidx] == "#"
                    bot_right = grid[ridx + i][cidx + i] == "#"
                    if top_right and bot_left and bot_right:
                        nsquares +=1
    return nsquares
                

def count2(grid: list):
    nrows = len(grid)
    ncols = len(grid[0])
    nsquares = 0
    for ridx, row in enumerate(grid):
        for cidx, char in enumerate(row):
            if char == "#":
                for i in range(1, min(nrows-ridx, ncols-cidx)):
                    for rot in range(0, min(nrows-ridx-i-1, cidx)+1):
                        #                   ^ Do not surpass nrows (bot right)
                        #       Do not dip below 0 (bot left) ^
                        top_right = grid[ridx+rot][cidx + i] == "#"
                        bot_left = grid[ridx+i][cidx-rot] == "#"
                        bot_right = grid[ridx + i+rot][cidx + i-rot] == "#"
                        if top_right and bot_left and bot_right:
                            nsquares +=1
    return nsquares




def part1(filename: str):
    with open(filename, "r") as f:
        grid = []
        while line := f.readline().strip():
            grid.append([char for char in line])

        print(f"With {count(grid) = }")
            

def part2(filename: str):
    print("PART 2")
    with open(filename, "r") as f:
        grid = []
        while line := f.readline().strip():
            grid.append([char for char in line])

        print(f"With {count2(grid) = }")
        # grid = []
        # while line := f.readline():
        #     if line == '\n':
        #         print(*grid, sep='\n')
        #         print(f"With {count2(grid) = }")
        #         grid = []
        #     else:
        #         grid.append([char for char in line.strip()])
        # print(*grid, sep='\n')
        # print(f"With {count2(grid) = }")


if __name__ == "__main__":
    main()
