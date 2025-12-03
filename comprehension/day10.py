square = [x**2 for x in range(10)]
print(square)

even = [x for x in range(10) if x % 2 == 0]
print(even)

unique_latter = {char for char in "banana"}
print(unique_latter)

square = {x: x**2 for x in range(1,6)}
print(square)

# Nested List Comprehension
matrix = [[i*j for j in range(1,4)] for i in range(1,4)]
print(matrix)

petrix = [[i*j for j in range(1,6)] for i in range(1,6)]
print(petrix)

#If-Else in Comprehension
result = ["Even" if x % 2 == 0 else "Odd" for x in range(1,6)]
print(result)

#Flatten List (2D to 1D)
matrix = [[1,2,3],[4,5,6],[7,8,9]]
flatten = [num for row in matrix for num in row]
print(flatten)

result = ["Even " if x % 2 == 0 else "Odd" for x in range(1,9)]
print(result)