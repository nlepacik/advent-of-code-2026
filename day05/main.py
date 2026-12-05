#!/usr/bin/env python3
import re
import sys

input = open("input.txt", "r").read().strip().split(" ")
buttons = list()

def append(value):
    return lambda a: int(str(a) + str(value))

def mult(value):
    return lambda a: a * value

def div(value):
    return lambda a: a // value

def replace(fr, to):
    return lambda a: int(str(a).replace(fr, to))

for i in input:
    if re.search(r"\[[0-9]+\]", i):
        buttons.append(append(int(i[1:-1])))
    if re.search(r"\[\*[0-9]+\]", i):
        buttons.append(mult(int(i[2:-1])))
    if re.search(r"\[\/[0-9]+\]", i):
        buttons.append(div(int(i[2:-1])))
    if re.search(r"\[[0-9]+->[0-9]+\]", i):
        buttons.append(replace(*(re.findall(r"\d+", i))))
    if i == "[oct]":
        buttons.append(lambda a: int(str(oct(a))[2:]))
    if i == "[bksp]":
        buttons.append(lambda a: int("0" + (str(a))[:-1]))

nums = set()

for a in buttons:
    for b in buttons:
        for c in buttons:
            nums.add(a(b(c(0))))
        nums.add(a(b(0)))
    nums.add(a(0))

print(sum(nums))

nums = set()

def press(n):
    if n in nums or n > 9999:
        return
    nums.add(n)
    for b in buttons:
        press(b(n))

sys.setrecursionlimit(10000)
press(0)
print(sum(nums))
