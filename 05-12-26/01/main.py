"""

"""

def execute_command(n: int, command: str) -> int:
    command = command.strip().removeprefix("[").removesuffix("]")

    if command == "oct":
        return int(f"{n:o}")
    elif command == "bksp":
        return n // 10
    elif "->" in command:
        old, new = command.split("->")
        return int(str(n).replace(old, new))
    elif command.startswith("*"):
        return n * int(command[1:])
    elif command.startswith("/"):
        return n // int(command[1:])
    else:
        # Plain number: [A]
        return int(str(n) + command)
     

with open("../input.txt") as f:
    buttons = f.read().strip().split()
    
numbers = set()

for first in buttons:
    n1 = execute_command(0, first)
    numbers.add(n1)
    for second in buttons:
        n2 = execute_command(n1, second)
        numbers.add(n2)
        for third in buttons:
            n3 = execute_command(n2, third)
            numbers.add(n3)

print(sum(numbers))

"""
Solution: 
"""
