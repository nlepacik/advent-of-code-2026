#!/usr/bin/env python3
def find_shortest(barcode) -> int:
    for l in range(1, len(barcode) + 1):
        inst = ['?'] * l
        valid = True
        for i, c in enumerate(barcode):
            if c == '?': continue
            if inst[i % l] == '?' or c == inst[i % l]:
                inst[i % l] = c
            else:
                valid = False
                break
        if valid:
            return l
    return len(barcode)

barcodes = open("input.txt", "r").read().splitlines()
sum = 0;
for b in barcodes:
    sum += find_shortest(b)
print(sum)
print(find_shortest("".join(barcodes)))
