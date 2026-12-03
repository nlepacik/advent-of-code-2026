#!/usr/bin/env python3
squares = 0
squares2 = 0
forest = open("input.txt", "r").readlines()
for a in range(0, len(forest)):
    for b in range(0, len(forest[a])):
        if forest[a][b] == '#':
            for c in range(1, min(len(forest) - a, len(forest[a]) - b)):
                if forest[a+c][b] == '#' and forest[a][b+c] == '#' and forest[a+c][b+c] == '#':
                    squares += 1
            for a2 in range(0, a+1):
                for b2 in range(1, len(forest[a]) - b):
                    if forest[a-a2][b+b2] == '#':
                        try:
                            if forest[a-a2+b2][b+a2+b2] == '#' and forest[a+b2][b+a2] == '#':
                                squares2 += 1
                        except:
                            pass
print(squares)
print(squares2)
