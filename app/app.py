import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ..api.gemini_predict import predict_with_gemini

st.title("🤖 Loan Approval AI System")


st.markdown("### Please provide your details:")

has_guarantor = st.selectbox("Do you have a guarantor?", ["yes", "no"])
owns_home = st.selectbox("Do you own a home?", ["yes", "no"])
job_title = st.selectbox("Job Title", ["Engineer", "Doctor", "Teacher", "Driver", "Unemployed"])
monthly_income = st.number_input("Monthly Income", min_value=0)
loan_amount = st.number_input("Requested Loan Amount", min_value=0)

if st.button("Check Loan Decision"):
    input_data = {
        "has_guarantor": has_guarantor,
        "owns_home": owns_home,
        "job_title": job_title,
        "monthly_income": monthly_income,
        "loan_amount": loan_amount
    }

    decision = predict_with_gemini(input_data)
    st.success(f"🎯 Decision: **{decision}**")
