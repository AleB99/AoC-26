"""
--- Part Two ---

You give the Elves the barcode printer instructions, but there seems to have been a miscommunication. That document they gave you wasn't a list of barcodes - it was one barcode. They aren't sure how all the random newlines got in there.

Start by removing all of the newlines in your document; this will leave you with the actual, very long barcode that needs reprinting. For example, suppose you were originally given this document:

rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r

Removing the extra whitespace leaves you with this long barcode:

rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r

You still need to find the shortest sequence of instructions which causes the printer to eventually produce the barcode. In this example, this requires a minimum of 16 instructions, such as rrovbrgogryybvro.

What is the fewest number of instructions required to reprint the single giant barcode?
"""
  
def is_valid(barcode: str, n: int) -> bool:
    for col in range(n):
        first_color = None  
        for i in range(col, len(barcode), n):
            color = barcode[i]
            if color == '?':
                continue               
            if first_color is None:
                first_color = color      
            elif color != first_color:
                return False              
    return True


def calc_instructions(barcode: str) -> int:
    for n in range(1, len(barcode) + 1):
        if is_valid(barcode, n):
            return n
            
barcode = ""   

with open("../input.txt") as f:
    for line in f:
        barcode += line.strip()

print(calc_instructions(barcode))

"""
Solution: 1526
"""
