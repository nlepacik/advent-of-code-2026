#!/usr/bin/env python3
import z3

x = z3.Solver()
y = z3.Solver()

nodes = {}

for line in open("input.txt").read().splitlines():

    w = line.split(" ")

    if w[0] not in nodes:
        nodes[w[0]] = z3.Real(w[0])

    match w[2]:

        case "at":
            pos = [*map(int, w[3].split(","))]
            x.add(nodes[w[0]] == pos[0])
            y.add(nodes[w[0]] == pos[1])

        case "between":
            if w[3] not in nodes:
                nodes[w[3]] = z3.Real(w[3])
            if w[5] not in nodes:
                nodes[w[5]] = z3.Real(w[5])

            x.add(nodes[w[0]] == (nodes[w[3]] + nodes[w[5]]) / 2)
            y.add(nodes[w[0]] == (nodes[w[3]] + nodes[w[5]]) / 2)

        case default:
            if w[4] not in nodes:
                nodes[w[4]] = z3.Real(w[4])

            pos = [*map(int, w[2].split(","))]
            x.add(nodes[w[0]] == nodes[w[4]] + pos[0])
            y.add(nodes[w[0]] == nodes[w[4]] + pos[1])

if x.check() == z3.sat and y.check() == z3.sat:
    print(f"Part 1: {x.model()[nodes["SHOVEL"]]},{y.model()[nodes["SHOVEL"]]}")
    print(f"Part 2: {x.model()[nodes["X"]]},{y.model()[nodes["X"]]}")
else:
    print("no solution")
