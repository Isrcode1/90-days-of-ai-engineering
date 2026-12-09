
import numpy as np
import pandas as pd
import matplotlib
import sklearn

print("WELCOME TO MY 90-DAY AI ENGINEERING CHALLENGE")

print("\nMY DEVELOPMENT ENVIRONMENT")
print("Python libraries are working!")

# Create a numerical array
numbers = np.array([10, 20, 30, 40, 50])

print("\nNumPy Array:")
print(numbers)

# Create a DataFrame
data = {
    "Name": ["Ada", "John", "Mary", "David"],
    "Score": [85, 72, 91, 78]
}

students = pd.DataFrame(data)

print("\nPandas DataFrame:")
print(students)

print("\nLibrary versions:")
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Scikit-learn:", sklearn.__version__)

print("\nDAY 1 ENVIRONMENT TEST COMPLETED!")
