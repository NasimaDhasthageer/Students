import streamlit as st
import pickle
import numpy as np

# Load Model
with open("scholarship_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Student Scholarship Eligibility Prediction")

st.write("Enter Student Details")

cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0)

attendance = st.number_input("Attendance (%)", min_value=0, max_value=100)

family_income = st.number_input("Family Income (₹)", min_value=0)

backlogs = st.number_input("Number of Backlogs", min_value=0)

if st.button("Predict"):

    data = np.array([[cgpa, attendance, family_income, backlogs]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.success("Eligible for Scholarship")
    else:
        st.error("Not Eligible for Scholarship")