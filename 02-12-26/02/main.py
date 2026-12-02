hmap = {} # color -> occ
path = list("roygbv")

with open("../input.txt") as f:
    program = f.read().strip()
    for c in program:
        if c in hmap:
            hmap[c] += 1
        else:
            hmap[c] = 1

print(hmap['r'] * 6 + (hmap['v'] * 6 - 1) + (hmap['g'] * 6 - 2) + (hmap['y'] * 6 - 1) + (hmap['o'] * 6 - 1))



"""
i = 0
j = 0
count = 0
n = len(path)

while i != len(program):
    for k in range(j + n, j, - 1):
        if path[k % n] in hmap and hmap[path[k % n]] > 0:
            hmap[path[k % n]] -= 1
            i += 1
            count += k % n
            break
    

print(count)
""" 