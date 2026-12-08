
import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="HR Attrition Insight Generator",
    page_icon="📊",
    layout="wide"
)

# Project title
st.title("HR Attrition Insight Generator")
st.write("Understand employee attrition using Data Analytics and AI.")

st.divider()

# Required CSV columns
required_columns = [
    "emp_id",
    "department",
    "years_at_company",
    "monthly_income",
    "overtime",
    "job_satisfaction",
    "attrition"
]

# CSV upload
st.subheader("Upload Employee Dataset")

uploaded_file = st.file_uploader(
    "Choose your employee CSV file",
    type=["csv"]
)

# Load uploaded CSV or default CSV
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

elif os.path.exists("data/employee_attrition.csv"):
    df = pd.read_csv("data/employee_attrition.csv")

else:
    df = None
    st.info("Please upload an employee CSV file.")

# Validate and display dataset
if df is not None:

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if df.empty:
        st.error("The uploaded CSV file is empty.")

    elif missing_columns:
        st.error(f"Missing columns: {missing_columns}")

    else:
        st.success("Employee dataset loaded successfully!")

        st.subheader("Employee Dataset Preview")

        st.dataframe(df, use_container_width=True)

        st.write("Total Employees:", len(df))
        # Department-wise Attrition Analysis
        st.subheader("Department-wise Attrition Analysis")

        df["attrition"] = df["attrition"].astype(str).str.strip().str.title()

        department_summary = df.groupby("department").agg(
            total_employees=("emp_id", "count"),
            employees_left=("attrition", lambda x: (x == "Yes").sum())
        ).reset_index()

        department_summary["attrition_rate"] = (
            department_summary["employees_left"] /
            department_summary["total_employees"] * 100
        ).round(2)

        st.dataframe(department_summary, use_container_width=True)

        st.subheader("Attrition Rate by Department")
        st.bar_chart(
            department_summary.set_index("department")["attrition_rate"]
        )