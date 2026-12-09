"""
"""

memo = {}
lines = []

def find(target: str) -> list[str] | None:
    for line in lines:
        if line[0] == target:
            return line
    return None

def get_dependencies(target: str, line: str) -> list[str]:
    if line[2] == "at":
        return []

    elif line[2] == "between":
        return [line[3], line[5]]

    elif line[3] == "from":
        return [line[4]]

    return []

def calc_coordinates(target: str) -> tuple[int, int]:
    if target in memo:
        return memo[target]
    
    line = find(target)
    if line is None:
        raise ValueError(f"Unknown location: {target}")
    
    dependencies = get_dependencies(target, line)
    if len(dependencies) == 0:
        x, y = map(int, line[3].split(","))
    elif len(dependencies) == 1:
        ref_x, ref_y = calc_coordinates(dependencies[0])
        dx, dy = map(int, line[2].split(","))
        
        x = ref_x + dx
        y = ref_y + dy
    elif len(dependencies) == 2:
        x1, y1 = calc_coordinates(dependencies[0])
        x2, y2 = calc_coordinates(dependencies[1])

        x = (x1 + x2) // 2
        y = (y1 + y2) // 2
    
    memo[target] = (x, y)
    return memo[target]
    

with open("../input.txt") as f:
    for line in f:
        lines.append(line.strip().split())
        
x, y = calc_coordinates("SHOVEL")
print(f"{x},{y}")
    
"""
Solution: 17845,13930
"""
