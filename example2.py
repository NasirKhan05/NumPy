import numpy as np

# Array of zeros
a = np.zeros((3, 3))

# Array of ones
b = np.ones((2, 3))

# Empty array (values are uninitialized)
c = np.empty((2, 2))

# Array with a specific value
d = np.full((2, 3), 7)

# Identity matrix
e = np.eye(3)

# Range of numbers
f = np.arange(1, 11, 2)

# Equally spaced numbers
g = np.linspace(0, 10, 5)

print("Zeros:\n", a)
print("Ones:\n", b)
print("Empty:\n", c)
print("Full:\n", d)
print("Identity:\n", e)
print("Arange:", f)
print("Linspace:", g)