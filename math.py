import math
import random

# Built-in functions
print("Min:", min(5, 10, 2))
print("Max:", max(5, 10, 2))
print("Absolute:", abs(-7))
print("Round:", round(3.6))
print("Power:", pow(2, 3))

# Math module
print("\nMath module:")
print("Square root:", math.sqrt(16))
print("Ceil:", math.ceil(3.2))
print("Floor:", math.floor(3.8))
print("Pi:", math.pi)
print("Euler's number:", math.e)

# Random module
numbers = [1, 2, 3, 4, 5]

print("\nRandom:")
print("Random float:", random.random())
print("Random int:", random.randint(1, 10))
print("Random choice:", random.choice(numbers))

random.shuffle(numbers)
print("Shuffled list:", numbers)