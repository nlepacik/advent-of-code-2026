#!/usr/bin/env python3
g = [set() for _ in range(3000)]
lights = set()

for k, v in [line.split("-") for line in open("input.txt").read().splitlines()]:
    lights.add(int(k))
    for k2 in v.split(","):
        g[int(k)].add(int(k2))
        g[int(k2)].add(int(k))

visited = set()
for i, conn in enumerate(g):
    if len(conn) == 2:
        visited.add(i)

while len(lights.difference(visited)) > 1:
    new = set()
    for light in visited:
        for conn in g[light]:
            new.add(conn)
    visited = visited.union(new)

print("Part 1:", *lights.difference(visited))

d1, d2, d3, dist = 0, 0, 0, 0
visited = {2026}
while (d1 == 0 or d2 == 0 or d3 == 0):
    dist += 1
    new = set()
    for light in visited:
        for conn in g[light]:
            if conn in visited:
                continue
            new.add(conn)
    if 1 in new: d1 = dist
    if 2 in new: d2 = dist
    if 3 in new: d3 = dist
    visited = visited.union(new)

pos1, pos2, pos3 = 47+30j, 29+59j, 56+35j

def get_coords(pos, dist):
    coords = set()
    for qx, qy in [[1,1],[1,-1],[-1,-1],[-1,1]]:
        for d in range(0, dist+1):
            coords.add(pos + (qx*d+qy*(dist-d)*1j))
    return coords

# for most inputs you will get multiple answers
# i got lucky and got only 2 answers so i just tried them both
ans = [f"{c.real:g},{c.imag:g}" for c in get_coords(pos1, d1).intersection(get_coords(pos2, d2)).intersection(get_coords(pos3, d3))]
print("Part 2:", *ans)
