
import numpy as np
from sklearn.linear_model import LinearRegression

# Input data: hours spent studying
X = np.array([
    [1],
    [2],
    [3],
    [4],
    [5],
    [6]
])

# Output data: examination scores
y = np.array([35, 42, 55, 65, 78, 85])

# Create a machine learning model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Make a prediction for 7 study hours
prediction = model.predict([[7]])

print("MACHINE LEARNING EXPERIMENT")
print("---------------------------")

print("Model coefficient:", model.coef_[0])
print("Model intercept:", model.intercept_)

print("Predicted score for 7 study hours:", prediction[0])

# Check how well the model fits the training data
print("Training R-squared:", model.score(X, y))
