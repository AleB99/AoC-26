hmap = {}  # id -> freq

with open("input.txt") as f:
    for line in f:
        id = int(line.strip())
        if id in hmap:
            hmap[id] += 1
        else:
            hmap[id] = 1

first = second = third = float('inf')
id1 = id2 = id3 = float('inf')

for id, freq in hmap.items():
    if freq < first:
        third, id3 = second, id2
        second, id2 = first, id1
        first, id1 = freq, id

    elif freq < second:
        third, id3 = second, id2
        second, id2 = freq, id

    elif freq < third:
        third, id3 = freq, id
        
print(id1 * id2 * id3)