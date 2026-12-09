import streamlit as st
import pandas as pd

st.title("Store KPI Dashboard")

df = pd.read_csv("sales_data.csv")

st.dataframe(df)
