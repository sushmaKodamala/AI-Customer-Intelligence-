import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Dashboard")

df=pd.read_csv("data/customers.csv")

c1,c2,c3=st.columns(3)

c1.metric("Customers",len(df))
c2.metric("Revenue",f"${df['income'].sum():,}")
c3.metric("Avg Spending",round(df['spending_score'].mean(),2))

fig=px.histogram(
df,
x="spending_score"
)

st.plotly_chart(fig,use_container_width=True)