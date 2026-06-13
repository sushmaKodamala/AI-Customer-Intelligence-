import streamlit as st
import joblib
import numpy as np

st.title("⚠️ Churn Analytics")

model=joblib.load(
"models/churn_model.pkl"
)

income=st.number_input("Income")
spending=st.slider("Spending",1,100)
tenure=st.slider("Tenure",1,10)
visits=st.slider("Visits",1,30)
purchase=st.slider("Purchase Frequency",1,20)

if st.button("Predict"):

    pred=model.predict([[
        income,
        spending,
        tenure,
        visits,
        purchase
    ]])

    if pred[0]==1:
        st.error("High Churn Risk")
    else:
        st.success("Low Churn Risk")