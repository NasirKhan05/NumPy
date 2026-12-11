import numpy as np

marks = np.array([45, 80, 65, 90, 30, 75])

# Students with marks greater than 60
result = marks[marks > 60]

print(result)

# Filter marks below 50
print(marks[marks < 50])

# Replace marks below 50 with zero
marks[marks < 50] = 0

print(marks.max())
print(marks.min())

