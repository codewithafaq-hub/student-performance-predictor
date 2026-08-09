# 🎓 Student Performance Predictor

An AI/ML web application that predicts whether a student is likely to pass or fail based on academic and lifestyle factors.

## 🚀 Features

- Student performance prediction
- Study hours analysis
- Attendance analysis
- Previous marks consideration
- Assignment score consideration
- Sleep hours consideration
- Logistic Regression machine learning model
- Interactive Streamlit web interface
- PASS / FAIL prediction
- Data visualization

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Streamlit

## 📊 Machine Learning Model

The project uses **Logistic Regression** for binary classification.

### Input Features

1. Study Hours
2. Attendance Percentage
3. Previous Marks
4. Assignment Score
5. Sleep Hours

### Target

- `1` → Student Pass
- `0` → Student May Fail

## 📁 Project Structure

```text
Student-performance-predictor/
│
├── data/
│   ├── student_data.csv
│   ├── analysis.py
│   └── app.py
│
├── model.py
├── student_performance_model.pkl
└── README.md