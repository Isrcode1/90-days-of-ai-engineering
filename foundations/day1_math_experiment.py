
import numpy as np

# Our sample student examination scores
scores = np.array([40, 50, 60, 70, 80])

# Statistical calculations
mean = np.mean(scores)
median = np.median(scores)
variance = np.var(scores)
standard_deviation = np.std(scores)

print("STATISTICAL ANALYSIS")
print("--------------------")
print("Scores:", scores)
print("Mean:", mean)
print("Median:", median)
print("Variance:", variance)
print("Standard deviation:", standard_deviation)

# Linear algebra: matrix representation
student_data = np.array([
    [25, 65, 110],
    [40, 82, 130],
    [55, 90, 145]
])

print("\nSTUDENT DATA MATRIX")
print(student_data)

# Matrix dimensions
print("Matrix shape:", student_data.shape)
