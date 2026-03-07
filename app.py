# ================= IMPORT LIBRARIES =================

import pickle
import streamlit as st
import pandas as pd

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="churn_logo.jpeg"
)

# ================= LOAD MODEL =================

with open("logistic_model.pkl","rb") as file:
    model = pickle.load(file)

# load training columns
with open("columns.pkl","rb") as file:
    model_columns = pickle.load(file)

# ================= SIDEBAR =================

with st.sidebar:
    st.title("Customer Churn Prediction")
    st.write("Predict whether a telecom customer will churn or stay.")
    st.image("churn_logo.jpeg", width=220)

# ================= TITLE =================

st.markdown(
    "<h1 style='text-align: center;'>Customer Churn Prediction</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h4 style='text-align: center;'>Predict whether a customer will churn or stay</h4>",
    unsafe_allow_html=True
)

st.write("")

# ================= INPUT SECTION =================

col1, col2 = st.columns(2)

with col1:

    gender = st.radio("Gender", ["Female","Male"])

    senior = st.radio("Senior Citizen", ["No","Yes"])

    tenure = st.slider("Tenure (Months)",0,72)

with col2:

    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month","One year","Two year"]
    )

    internet = st.selectbox(
        "Internet Service",
        ["DSL","Fiber optic","No"]
    )

    monthly = st.number_input("Monthly Charges",min_value=0.0)

    total = st.number_input("Total Charges",min_value=0.0)

# ================= INPUT DATA =================

senior = 1 if senior=="Yes" else 0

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

# ================= ENCODING =================

input_df = pd.get_dummies(input_df)

# match training columns
input_df = input_df.reindex(columns=model_columns, fill_value=0)

# ================= CENTER BUTTON =================

c1, c2, c3 = st.columns([1,2,1])

with c2:
    predict = st.button("🔍 Predict Churn")

# ================= PREDICTION =================

if predict:

    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.error("⚠ Customer is likely to CHURN")
    else:
        st.success("✅ Customer will stay with the company")