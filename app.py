import streamlit as st
import pickle
import pandas as pd

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓")

st.title("🎓 Student Performance Predictor")
st.markdown("Predict final grade using ML")

# Load model
model = pickle.load(open("student_model.pkl", "rb"))

# Inputs
gender = st.selectbox("Gender", ["Male", "Female"])
attendance_rate = st.slider("Attendance Rate (%)", 0, 100)
study_hours_week = st.slider("Study Hours Per Week", 0, 60)
previous_grade = st.slider("Previous Grade", 0, 100)
online_classes = st.slider("Online Classes Taken", 0, 50)

extracurricular = st.selectbox(
    "Extracurricular Activities Level",
    ["1.0", "1.5203761755485894", "2.0", "3.0"]
)

parental_support = st.selectbox("Parental Support", ["Low", "Medium", "High"])

# Encoding
gender = 1 if gender == "Male" else 0

# Dummy encoding for extracurricular
extra_1 = 1 if extracurricular == "1.0" else 0
extra_15 = 1 if extracurricular == "1.5203761755485894" else 0
extra_2 = 1 if extracurricular == "2.0" else 0
extra_3 = 1 if extracurricular == "3.0" else 0

# Dummy encoding for parental support
parent_low = 1 if parental_support == "Low" else 0
parent_medium = 1 if parental_support == "Medium" else 0

# Feature Engineering (IMPORTANT)
total_study_effort = study_hours_week + online_classes
study_attendance_score = (study_hours_week * attendance_rate) / 100

# Prediction
if st.button("🚀 Predict Final Grade"):
    try:
        input_df = pd.DataFrame([{
            'Gender': gender,
            'AttendanceRate': attendance_rate,
            'StudyHoursPerWeek': study_hours_week,
            'PreviousGrade': previous_grade,
            'Online Classes Taken': online_classes,

            'ExtracurricularActivities_1.0': extra_1,
            'ExtracurricularActivities_1.5203761755485894': extra_15,
            'ExtracurricularActivities_2.0': extra_2,
            'ExtracurricularActivities_3.0': extra_3,

            'ParentalSupport_Low': parent_low,
            'ParentalSupport_Medium': parent_medium,

            'TotalStudyEffort': total_study_effort,
            'Study_Attendance_Score': study_attendance_score
        }])

        prediction = model.predict(input_df)

        st.success(f"🎯 Predicted Final Grade: {prediction[0]:.2f}")

        if prediction[0] >= 85:
            st.info("🌟 Excellent performance!")
        elif prediction[0] >= 60:
            st.info("👍 Good performance!")
        else:
            st.warning("⚠️ Needs improvement!")

    except Exception as e:
        st.error("Error occurred")
        st.write(e)

st.markdown("---")
st.caption("Built with ❤️ using Streamlit")