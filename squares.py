print("Method 1: Using a for loop")
squares = []
for value in range(1, 11):
    square = value ** 2
    squares.append(square)
print(f"Squares from 1 to 10: {squares}\n\n")
print("Method 2: Using a list comprehension")
squares = [value ** 2 for value in range(1, 11)]
print(f"Squares from 1 to 10: {squares}\n\n")
print("Method 3: Using the map() function")
def square(value):
    return value ** 2
squares = list(map(square, range(1, 11)))
print(f"Squares from 1 to 10: {squares}")
