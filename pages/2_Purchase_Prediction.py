import streamlit as st

st.title("🧠 Purchase Prediction")

income=st.number_input("Income")
spending=st.slider("Spending Score",1,100)
visits=st.slider("Visits",1,30)

prob=(spending+visits)/130

st.metric(
"Purchase Probability",
f"{round(prob*100,2)}%"
)