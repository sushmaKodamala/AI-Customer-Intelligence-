import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📈 Insights Dashboard")

df=pd.read_csv("data/customers.csv")

corr=df.select_dtypes(include="number").corr()

fig,ax=plt.subplots()

sns.heatmap(
corr,
annot=True,
ax=ax
)

st.pyplot(fig)