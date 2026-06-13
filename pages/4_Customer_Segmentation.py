import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans
import plotly.express as px

st.title("👥 Customer Segmentation")

df=pd.read_csv("data/customers.csv")

X=df[["income","spending_score"]]

kmeans=KMeans(
n_clusters=4,
random_state=42
)

df["cluster"]=kmeans.fit_predict(X)

fig=px.scatter(
df,
x="income",
y="spending_score",
color="cluster"
)

st.plotly_chart(fig)