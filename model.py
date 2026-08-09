import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Dataset load
data = pd.read_csv("data/student_data.csv")

# Features (input)
X = data[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "assignment_score",
        "sleep_hours"
    ]
]

# Target (prediction)
y = data["passed"]

# Training aur testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Machine Learning model
model = LogisticRegression()

# Model ko train karna
model.fit(X_train, y_train)
joblib.dump(model, "student_performance_model.pkl")
print("Model saved successfully!")
# Test data par prediction
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model Training Complete!")
print("-------------------------")
print("Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, predictions))
# Interactive Student Prediction

print("\n==============================")
print(" STUDENT PERFORMANCE PREDICTOR")
print("==============================")

study_hours = float(input("Study hours per day: "))
attendance = float(input("Attendance percentage: "))
previous_marks = float(input("Previous marks: "))
assignment_score = float(input("Assignment score: "))
sleep_hours = float(input("Sleep hours per day: "))

# New student data
new_student = [[
    study_hours,
    attendance,
    previous_marks,
    assignment_score,
    sleep_hours
]]

# Prediction
prediction = model.predict(new_student)

print("\n------------------------------")

if prediction[0] == 1:
    print("Prediction: STUDENT WILL PASS ✅")
else:
    print("Prediction: STUDENT MAY FAIL ❌")

print("------------------------------")