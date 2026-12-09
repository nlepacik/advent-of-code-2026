#!/usr/bin/env python3
i = [l.strip().split(" ")[-1] for l in open("input.txt")]
seed = i[0]
start = int(i[1])-1
length = int(i[2])

# i = 0
# while len(seed) < start + length:
#     seed += seed[i:i+i+1][::-1] 
#     i += 1
# 
# print(seed[start:start+length])

def summ(n):
    return n*(n+1)//2

def inv_summ(n):
    return int(-1+(1+8*n)**0.5)//2

def get_letter(n):
    if n < len(seed):
        return seed[n]
    a = inv_summ(n-len(seed))
    b = a*2
    c = n-len(seed)-summ(a)
    return(get_letter(b-c))

def get_password(offset):
    out = ""
    for n in range(start+offset,start+length+offset):
        out += get_letter(n)
    return out

print("Part 1:",get_password(0))
print("Part 2:",get_password(100000000000000))
