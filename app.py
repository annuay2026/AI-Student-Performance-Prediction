import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

h1 {
    color: #173b65;
    text-align: center;
}

h2, h3 {
    color: #24527a;
}

.stButton > button {
    background-color: #245b9e;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #173b65;
    color: white;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dbe5f0;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

st.title("🎓 AI-Based Student Performance Prediction System")

st.subheader("About Our Project")

st.write(
    "The AI-Based Student Performance Prediction System "
    "uses Machine Learning to predict students' final marks "
    "based on study hours, attendance, previous exam marks, "
    "and assignment marks."
)

st.write("Predict student performance using Machine Learning.")

st.header("📊 Student Performance Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Students", "100")

with col2:
    st.metric("Model Status", "Trained")

with col3:
    st.metric("Model Error (MAE)", "6.79")


st.divider()
st.subheader("🎯 Predict Student Performance")

# Load the 100-student Excel dataset
data = pd.read_excel(
    "AI_Student_Performance_Dataset_100_Students-1.xlsx",
    sheet_name="Student Dataset"
)

st.divider()

st.header("📈 Student Performance Analysis")

st.bar_chart(
    data,
    x="Student_Name",
    y="Final_Marks"
)

st.divider()

st.subheader("📊 Student Performance Categories")

data["Performance_Category"] = pd.cut(
    data["Final_Marks"],
    bins=[-1, 40, 60, 80, 100],
    labels=["Needs Improvement", "Average", "Good", "Excellent"]
)

category_counts = data["Performance_Category"].value_counts().reindex(
    ["Needs Improvement", "Average", "Good", "Excellent"],
    fill_value=0
)

st.bar_chart(category_counts)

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

# Train model
model = LinearRegression()
model.fit(X, y)

col1,col2=st.columns(2)

with col1:
    st.header("Student Information")

    name = st.text_input("Enter Student Name")

    study_hours = st.number_input(
    "Daily Study Hours", min_value=0.0, max_value=24.0
)
with col2:
    attendance = st.number_input(
    "Attendance Percentage", min_value=0.0, max_value=100.0
)

    previous_marks = st.number_input(
    "Previous Exam Marks", min_value=0.0, max_value=100.0
)

    assignment_marks = st.number_input(
    "Assignment Marks", min_value=0.0, max_value=100.0
)

left,center,right=st.columns([1,2,1])

with center:
    if st.button("Predict Final Marks"):
        if name.strip() == "":
            st.warning("Please enter the student name")

        else:
            new_student = pd.DataFrame(
              [[study_hours, attendance, previous_marks,
 assignment_marks]],
              columns=[
                    "Study_Hours_Per_Day",
                    "Attendance_Percentage",
                    "Previous_Exam_Marks",
                    "Assignment_Marks"
              ]
            )
        
            st.write("input values:",new_student)
            
            prediction = model.predict(new_student)[0]

            prediction = max(0, min(100, prediction))

            if prediction >= 80:
                    category = "Excellent"
            elif prediction >= 60:
                    category = "Good"
            elif prediction >= 40:
                    category = "Average"
            else:
                    category = "Needs Improvement"

            st.success("Prediction completed!")

            st.subheader("Student: " + name)

            st.metric(
               "Predicted Final Marks",
               f"{prediction:.2f} / 100"
            )   

            st.info(f"Performance Category:{category}")   
            
st.divider()

st.header("👥 Project Team")

team1, team2, team3 = st.columns(3)

with team1:
    st.markdown("### Yasir.")
    st.caption("Team Member 1")

with team2:
    st.markdown("### Annuay.")
    st.caption("Team Member 2")

with team3:
    st.markdown("### Abdulla.")
    st.caption("Team Member 3")