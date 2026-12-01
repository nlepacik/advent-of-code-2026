#!/usr/bin/python3
import math

d = {}

for n in map(int, open("input.txt", "r").read().split()):
    d[n] = d.get(n, 0) + 1

r = sorted(d, key=d.__getitem__)

print("part 1: ", math.prod(r[-3:]))
print("part 2: ", math.prod(r[:3]))
