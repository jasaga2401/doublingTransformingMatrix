# Doubling the value
import numpy as np

# doubles the value of x, y (3, 2) to (6, 4)
A = np.array([
    [2, 0],
    [0, 2]
])

v = np.array([3, 2])

print(A @ v)

# transforming the value of x, y

# trandforms the value of x, y (3, 2) to (4, 6)
A = np.array([
    [0, 2],
    [2, 0]
])

v = np.array([3, 2])

print(A @ v)
