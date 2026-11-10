# practice with numpy arrays, operations and broadcasting

import numpy as np

# creating arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])
print("a:", a)
print("a + b:", a + b)
print("a * b:", a * b)
print("a squared:", a ** 2)

# useful functions
marks = np.array([72, 85, 90, 65, 78, 88])
print("mean:", marks.mean())
print("max:", marks.max(), "min:", marks.min())
print("std:", round(marks.std(), 2))
print("marks above 80:", marks[marks > 80])

# 2d arrays
scores = np.array([[70, 80, 90],
                   [60, 75, 85],
                   [88, 92, 79]])
print("shape:", scores.shape)
print("column means:", scores.mean(axis=0))
print("row means:", scores.mean(axis=1))
print("first row:", scores[0])
print("element at row 1, col 2:", scores[1, 2])

# broadcasting: adding 5 grace marks to every score
print("with grace marks:")
print(scores + 5)

# broadcasting with a row: adding different bonus to each subject
bonus = np.array([0, 2, 5])
print("subject bonus:")
print(scores + bonus)

# useful extras
print("zeros:", np.zeros(3))
print("range:", np.arange(0, 10, 2))
print("evenly spaced:", np.linspace(0, 1, 5))