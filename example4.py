import numpy as np

arr = np.array([10, 20, 30, 40])

print(arr)

# Integer to float
a = arr.astype(float)

# Integer to string
b = arr.astype(str)

print(a)
print(a.dtype)

print(b)
print(b.dtype)