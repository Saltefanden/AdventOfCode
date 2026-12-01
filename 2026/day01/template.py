#! /usr/bin/env python
import sys


def main():
    if len(sys.argv) != 2:
        print(f"Usage {sys.argv[0]} <filename>")
        return
    part1(sys.argv[1])
    part2(sys.argv[1])


def part1(filename: str):
    collection = dict()
    with open(filename, "r") as f:
        while line := f.readline().strip():
            n = int(line)
            if n in collection:
                collection[n] += 1
            else:
                collection[n] = 0

    prevalent = sorted(collection.items(), key=lambda x: x[1], reverse=True)
    ids = [x[0] for x in prevalent[:3]]
    print(ids[0] * ids[1] * ids[2])
    



def part2(filename: str):
    collection = dict()
    with open(filename, "r") as f:
        while line := f.readline().strip():
            n = int(line)
            if n in collection:
                collection[n] += 1
            else:
                collection[n] = 0

    least_prevalent = sorted(collection.items(), key=lambda x: x[1])
    ids = [x[0] for x in least_prevalent[:3]]
    print(ids[0] * ids[1] * ids[2])


if __name__ == "__main__":
    main()
