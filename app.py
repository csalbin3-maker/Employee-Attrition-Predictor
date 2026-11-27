import streamlit as st
import pandas as pd
import pickle

with open("employee_attrition_model.pkl", "rb") as file:
    model = pickle.load(file)

    st.set_page_config(page_title="Employee Attrition Predictor")

    st.title("Employee Attrition Prediction")

    """'Monthly_Income',
             'Job_Satisfaction',
             'Work_Life_Balance',
             'Manager_Rating',
             'Performance_Rating',
             'Employee_Engagement_Score',
             'Savings_Ratio',
             'Work_Stress_Score',
             'Job_Hopping_Count',
             'Absenteeism_Days',
             'Salary_Hike_Percentage'"""

    Monthly_Income = st.number_input("Monthly Income", min_value=0.0)

    rating_map = {"Excellent": 4.0,
                   "Good": 3.0,
                   "Average": 2.0,
                   "Poor": 1.0
            }
    Job_satisfaction = rating_map[
        st.selectbox(
            "Job Satisfaction",
            list(rating_map.keys())
        )
    ]
    
    Work_Life_Balance = rating_map[
        st.selectbox(
            "Work Life Balance",
            list(rating_map.keys())
        )
    ]

    Manager_Rating = rating_map[
        st.selectbox(
            "Manager Rating",
            list(rating_map.keys())
        )
    ]

    Performance_Rating = rating_map[
            st.selectbox(
                "Performance Rating",
                list(rating_map.keys())
            )
        ]

    Employee_Engagement_Score = st.slider("Employee Engagement Score", 1.0, 10.0, 5.0)

    Savings_Ratio = st.number_input("Savings Ratio", min_value=0.0)

    Work_Stress_Score = st.slider("Work Stress Score", 1.0, 10.0, 20.0)

    Job_Hopping_Count = st.number_input("Job Hopping Count", min_value=0)
    
    Absenteeism_Days = st.number_input("Absenteeism Days", min_value=0)

    Salary_Hike_Percentage = st.number_input("Salary Hike Percentage", min_value=0.0)

if st.button("Predict Attrition"):
    input_data = pd.DataFrame({
    'Monthly_Income': [Monthly_Income],
    'Job_Satisfaction': [Job_satisfaction],
    'Work_Life_Balance': [Work_Life_Balance],
    'Manager_Rating': [Manager_Rating],
    'Performance_Rating': [Performance_Rating],
    'Employee_Engagement_Score': [Employee_Engagement_Score],
    'Savings_Ratio': [Savings_Ratio],
    'Work_Stress_Score': [Work_Stress_Score],
    'Job_Hopping_Count': [Job_Hopping_Count],
    'Absenteeism_Days': [Absenteeism_Days],
    'Salary_Hike_Percentage': [Salary_Hike_Percentage]})

    prediction = model.predict(input_data)
    if prediction[0] == 1:
        st.error(
            f"The employee is likely to leave the company.")
    else:
        st.success(
            f"The employee is likely to stay with the company.")