import sys
import math

def read() -> list[list[int]]: 
    lines = [[int(y) for y in line.strip().split()] for line in sys.stdin]
    return lines

def first_part(list_1: list[int], list_2: list[int]) -> int:
    diff = []
    for idx in range(len(list_1)):
        diff.append(abs(list_1[idx] - list_2[idx]))
    return sum(diff)

def second_part(list_1: list[int], list_2: list[int]) -> int:
    # we could interate on l1, and find on l2, it will be long..
    # assuming they are sorted we can "catch up" on l2 untiiiiil equal to element l1. and sum up stuff.
    # in case we already did the element, we won't catchup anything, so its important to cache
    i2 = 0
    sim_score = 0
    sim_map = {}
    for element in list_1:
        if element in sim_map:
            sim_score += sim_map[element]
            continue
        current_score = 0
        while (i2 < len(list_2) and list_2[i2] < element):
            i2 += 1
        while (i2 < len(list_2) and list_2[i2] == element):
            current_score += element
            i2 += 1
        sim_score += current_score
        sim_map[element] = current_score
    return sim_score

def main() -> int:    
    inputs = read()
    list_1, list_2 = list(zip(*inputs))
    list_1 = sorted(list_1)
    list_2 = sorted(list_2)

    print(first_part(list_1, list_2))
    print(second_part(list_1, list_2))
    return 0

if __name__ == '__main__':
    sys.exit(main())
