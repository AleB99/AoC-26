"""
--- Part Two ---

That worked perfectly! The Elves quickly locate all the contraptions, apparatuses, and gizmos they need.

While they're loaded onto the train, you go to help the Elves looking for the remaining three types of things they need: thingamabobs, thingamajigs, and screws. One of the Elves vaguely recalls her grandfather complaining about how he had to walk all the way across the shed every time he needed a thingamajig, thingamabob, or a screw, since there were always so few containers of each.

This time, you'll need to identify the three least common IDs in the list. In the example list above, the three least common IDs are 45, 78, and 55; these multiply together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?
"""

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

"""
Solution: 117046800
"""
