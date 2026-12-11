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

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr[0])    # First element
print(arr[1])    # Second element
print(arr[-1])   # Last element
print(arr[-2])   # Second last element

import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[1:4])
print(arr[:3])
print(arr[2:])
print(arr[::2])
print(arr[::-1])