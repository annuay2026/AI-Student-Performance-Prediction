import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Load dataset
# Load the 100-student Excel dataset
data = pd.read_excel(
    "AI_Student_Performance_Dataset_100_Students-1.xlsx",
    sheet_name="Student Dataset"
)

# Input features
X = data[
    [
        "Study_Hours_Per_Day",
        "Attendance_Percentage",
        "Previous_Exam_Marks",
        "Assignment_Marks"
    ]
]

# Actual final marks
y = data["Final_Marks"]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Test predictions
predictions = model.predict(X_test)

# Calculate MAE
mae = mean_absolute_error(y_test, predictions)

print("Model trained successfully!")
print("Mean Absolute Error:", round(mae,2))