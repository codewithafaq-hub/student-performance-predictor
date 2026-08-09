import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

# ==============================
# 1. Load Dataset
# ==============================

data = pd.read_csv("data/student_data.csv")

print("Dataset loaded successfully!")
print(data.head())

# ==============================
# 2. Visualization
# ==============================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=data,
    x="study_hours",
    y="previous_marks",
    hue="passed",
    palette="Set1",
    s=100
)

plt.title("Study Hours vs Previous Marks")
plt.xlabel("Study Hours")
plt.ylabel("Previous Marks")

# Graph show nahi karna
# plt.show()

# ==============================
# 3. Load Saved Model
# ==============================

model = joblib.load("student_performance_model.pkl")

print("\nModel loaded successfully!")

# ==============================
# 4. Student Inputs
# ==============================

print("\n==============================")
print(" STUDENT PERFORMANCE PREDICTOR")
print("==============================")

study_hours = float(input("Study hours per day: "))
attendance = float(input("Attendance percentage: "))
previous_marks = float(input("Previous marks: "))
assignment_score = float(input("Assignment score: "))
sleep_hours = float(input("Sleep hours per day: "))

# ==============================
# 5. Prediction
# ==============================

new_student = [[
    study_hours,
    attendance,
    previous_marks,
    assignment_score,
    sleep_hours
]]

prediction = model.predict(new_student)

print("\n------------------------------")

if prediction[0] == 1:
    print("Prediction: STUDENT WILL PASS ✅")
else:
    print("Prediction: STUDENT MAY FAIL ❌")

print("------------------------------")