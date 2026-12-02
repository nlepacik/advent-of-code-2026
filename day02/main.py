#!/usr/bin/env python3

pos = 0
dist = 0
colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
instructions = open("input.txt", "r").readline().strip()
for c in instructions:
    i = colors.get(c, 0)
    if (i <= pos):
        i += len(colors)
    dist += i - pos
    pos = i % len(colors)
print(dist)
print((len(instructions)*6) - 5)
