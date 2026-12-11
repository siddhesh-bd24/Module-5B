import numpy as np

x = np.array([10, 20, 30, 40, 50])
y = np.array([15, 20, 25, 45, 35])

print("Array x:", x)
print("Array y:", y)
print("x > y:", x > y)
print("x == y:", x == y)

indices = np.where(x >= y)
print("Indices where x >= y:", indices[0])
