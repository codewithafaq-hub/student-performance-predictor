import streamlit as st
import joblib

# Load model
model = joblib.load("student_performance_model.pkl")

# Page settings
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.title {
    text-align: center;
    color: #1f4e79;
    font-size: 40px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #555;
    font-size: 18px;
    margin-bottom: 30px;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="title">🎓 Student Performance Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered student performance prediction system</div>',
    unsafe_allow_html=True
)

st.divider()

# Input section
st.subheader("📊 Student Information")

study_hours = st.number_input(
    "📚 Study Hours per Day",
    min_value=0.0,
    max_value=24.0,
    value=5.0
)

attendance = st.number_input(
    "📅 Attendance Percentage",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

previous_marks = st.number_input(
    "📝 Previous Marks",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)

assignment_score = st.number_input(
    "📋 Assignment Score",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

sleep_hours = st.number_input(
    "😴 Sleep Hours per Day",
    min_value=0.0,
    max_value=24.0,
    value=7.0
)

st.divider()

# Prediction button
if st.button("🔮 Predict Student Performance", use_container_width=True):

    new_student = [[
        study_hours,
        attendance,
        previous_marks,
        assignment_score,
        sleep_hours
    ]]

    prediction = model.predict(new_student)

    st.divider()

    if prediction[0] == 1:
        st.success("🎉 STUDENT WILL PASS")
        st.balloons()
    else:
        st.error("❌ STUDENT MAY FAIL")

# Footer
st.divider()

st.caption(
    "Machine Learning Project | Logistic Regression | Student Performance Prediction"
)