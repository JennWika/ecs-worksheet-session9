import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Chiemgau Studio",
    layout="wide"
)

st.title("CHIEMGAU STUDIO.")
st.caption("Regional Clothing | Sales Analytics")

df = pd.read_csv("sales_data(1).csv")

st.dataframe(df)
