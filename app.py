# import libraries
import pickle
import streamlit as st
import pandas as pd

# page config
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="churn_logo.jpeg"
)

# load model
with open("model.pkl","rb") as file:
    model = pickle.load(file)

# load training columns
with open("columns.pkl","rb") as file:
    model_columns = pickle.load(file)

# dataset for dropdown options
df = pd.read_csv("churn_data.csv")

# sidebar
with st.sidebar:
    st.title("Customer Churn Prediction")
    st.write("Predict whether a telecom customer will churn or stay.")
    st.image("churn_logo.jpeg", width=220)

# title
st.title("Customer Churn Prediction System")

# ================= INPUTS =================

gender = st.selectbox("Gender", df["gender"].unique())

senior = st.selectbox("Senior Citizen", [0,1])

tenure = st.slider("Tenure (Months)", 0,72)

contract = st.selectbox("Contract Type", df["Contract"].unique())

internet = st.selectbox("Internet Service", df["InternetService"].unique())

monthly = st.number_input("Monthly Charges", min_value=100)

total = st.number_input("Total Charges", min_value=0.0)

# ================= INPUT DATA =================

input_dict = {
    "gender": gender,
    "SeniorCitizen": senior,
    "tenure": tenure,
    "Contract": contract,
    "InternetService": internet,
    "MonthlyCharges": monthly,
    "TotalCharges": total
}

input_df = pd.DataFrame([input_dict])

# encoding
input_df = pd.get_dummies(input_df)

# align with training columns
input_df = input_df.reindex(columns=model_columns, fill_value=0)

# ================= BUTTON =================

col1, col2 = st.columns([1,2])

if col2.button("🔍 Predict Churn"):

    prediction = model.predict(input_df)[0]

    if int(prediction) == 1:
        st.error("⚠ Customer is likely to CHURN")
    else:
        st.success("✅ Customer will stay with the company")