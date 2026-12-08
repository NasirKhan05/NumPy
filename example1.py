import numpy as np

#print(np.__version__)

# 1D array
a = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])

# 2D array
b = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# 3D array
c = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11,12]],
])

print("1D array =\n", a)
print("2D array =\n", b)
print("3D array =\n", c)