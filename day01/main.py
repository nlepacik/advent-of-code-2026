#!/usr/bin/python3

import math

file = open("input.txt", "r")

counts = [0] * 1000

for line in file:
    counts[int(line.strip())] += 1

largest = []
smallest = []

for i in range(0, 3):

    a = 0
    b = 0

    for n in range(0, len(counts)):

        if counts[n] == 0:
            continue

        if not n in largest and counts[n] > counts[a]:
            a = n

        if not n in smallest and (counts[n] < counts[b] or b == 0):
            b = n

    largest.append(a)
    smallest.append(b)

print("part 1: ", math.prod(largest))
print("part 2: ", math.prod(smallest))

file.close()
