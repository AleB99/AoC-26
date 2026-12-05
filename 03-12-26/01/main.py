"""
--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?
"""
"""
def calc_squares(i: int, j: int) -> int:
    if matrix[i][j] == '.':
        return 0
    return square((i+1, j), (i+1, j+1), (i, j+1))

def square(leftT: tuple, bottomT: tuple, diagonalT:tuple) -> int:
    if (leftT[0] >= len(matrix) or leftT[1] >= len(matrix[0]) or
    bottomT[0] >= len(matrix) or bottomT[1] >= len(matrix[0]) or
    diagonalT[0] >= len(matrix) or diagonalT[1] >= len(matrix[0])):
        return 0 
    
    if (matrix[leftT[0]][leftT[1]] != '#' or 
    matrix[bottomT[0]][bottomT[1]] != '#' or
    matrix[diagonalT[0]][diagonalT[1]] != '#'):
        return 0 + square((leftT[0]+1, leftT[1]), (bottomT[0]+1, bottomT[1]+1), (diagonalT[0], diagonalT[1]+1))
    
    return 1 + square((leftT[0]+1, leftT[1]), (bottomT[0]+1, bottomT[1]+1), (diagonalT[0], diagonalT[1]+1))
"""        

matrix = []

with open("../input.txt") as f:
    for line in f:
        matrix.append(line.strip())

count = 0
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        count += calc_squares(i, j)
        
print(count)

"""
Solution: 306
"""
