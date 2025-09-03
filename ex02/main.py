import sys
import math
from itertools import pairwise
from typing import Optional


def read() -> list[list[int]]: 
    lines = [[int(y) for y in line.strip().split()] for line in sys.stdin]
    return lines

def is_sequence_safe(sequence: list[int]) -> bool:
    trend = None
    last_trend = None
    for prev, curr in pairwise(sequence):
        if abs(prev - curr) > 3:
            return False
        if prev - curr > 0:
            trend = 'decrease'
        elif prev - curr < 0:
            trend = 'increase'
        else:
            return False
        if last_trend != None and last_trend != trend:
            return False
        last_trend = trend
    return True

def is_pair_ok(thing1, thing2, last_trend):
    if abs(thing1 - thing2) > 3:
        return False, None
    if thing1 - thing2 > 0:
        trend = 'decrease'
    elif thing1 - thing2 < 0:
        trend = 'increase'
    else:
        return False, None
    if last_trend != None and last_trend != trend:
        return False, None
    return True, trend

def is_sequence_safe_with_tolerant_fault(sequence: list[int]) -> bool:
    sublists = [sequence[:i] + sequence[i+1:] for i in range(len(sequence))] + [sequence]
    return any([is_sequence_safe(sequence) for sequence in sublists])

def first_part(levels: list[list[int]]) -> int:
    safe_count = 0
    for sequence in levels:
        if is_sequence_safe(sequence):
            safe_count += 1
    return safe_count

def second_part(levels: list[list[int]]) -> int:
    safe_count = 0
    for sequence in levels:
        if is_sequence_safe_with_tolerant_fault(sequence):
            safe_count += 1
    return safe_count

def main() -> int:
    levels = read()
    print(first_part(levels))
    print(second_part(levels))
    return 0

if __name__ == '__main__':
    sys.exit(main())
