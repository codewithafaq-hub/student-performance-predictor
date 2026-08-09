# 🎓 Student Performance Predictor

An AI/ML web application that predicts whether a student is likely to pass or fail based on academic and lifestyle factors.

## 🚀 Live Features

* 📚 Study hours analysis
* 📅 Attendance analysis
* 📝 Previous marks analysis
* 📋 Assignment score analysis
* 😴 Sleep hours analysis
* 🤖 Logistic Regression machine learning model
* 🌐 Interactive Streamlit web application
* 🎯 PASS / FAIL prediction

## 🛠️ Technologies

* Python
* Pandas
* Scikit-learn
* Matplotlib
* Seaborn
* Joblib
* Streamlit

## 🧠 Machine Learning

The project uses **Logistic Regression** for binary classification.

### Input Features

| Feature          | Description             |
| ---------------- | ----------------------- |
| Study Hours      | Daily study hours       |
| Attendance       | Attendance percentage   |
| Previous Marks   | Previous academic marks |
| Assignment Score | Assignment performance  |
| Sleep Hours      | Daily sleep hours       |

### Prediction

* `1` → Student will pass
* `0` → Student may fail

## 📊 Project Workflow

```text
Student Data
     ↓
Data Analysis
     ↓
Data Visualization
     ↓
Feature Selection
     ↓
Logistic Regression
     ↓
Model Training
     ↓
Student Input
     ↓
PASS / FAIL Prediction
```

## ▶️ Run the Project

Install the required libraries:

```bash
pip install pandas scikit-learn matplotlib seaborn joblib streamlit
```

Run the Streamlit application:

```bash
python -m streamlit run data/app.py
```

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
```
## 🖥️ Application Preview

![Student Performance Predictor](student-performance-predictor.png)





## 🎯 Project Objective

The objective of this project is to demonstrate the practical use of machine learning for predicting student academic performance using academic and lifestyle-related features.

## 👨‍💻 Author

**Afaq Ahmad**

Computer Science Student
