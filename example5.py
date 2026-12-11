import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[0, 0])
print(arr[1, 2])
print(arr[2, 1])

# Access complete row
print(arr[0, :])

# Access complete column
print(arr[:, 1])

# Access a section
print(arr[0:2, 1:3])