program = []
path = list("roygbv")
with open("../input.txt") as f:
    program = f.read().strip()
    
i = 0
j = 1 # path starts from next -> second element
count = 0
while i != len(program):
    if program[i] == path[j % len(path)]:
        i += 1
    count += 1
    j += 1

print(count) 