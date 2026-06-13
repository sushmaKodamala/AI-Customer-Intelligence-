import streamlit as st

st.title("🎁 Recommendation Engine")

income=st.number_input("Income")
spending=st.slider("Spending",1,100)

if income>100000 and spending>70:
    st.success("Premium Products")
elif spending>50:
    st.info("Regular Products")
else:
    st.warning("Budget Products")