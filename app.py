import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Chiemgau Studio",
    layout="wide"
)

st.title("CHIEMGAU STUDIO.")
st.caption("Regional Clothing | Sales Analytics")

# Import dataset
df = pd.read_csv("sales_data.csv")

# Prepare the dates
df["date"] = pd.to_datetime(df["date"])
yesterday = df["date"].max()

# Region filter
regions = ["All regions"] + sorted(df["region"].unique().tolist())

selected_region = st.selectbox("Select region", regions)

if selected_region != "All regions":
    df = df[df["region"] == selected_region]

# Display dataset
st.dataframe(
    df,
    hide_index=True,
    column_config={
        "order_id": "Order ID",
        "date": st.column_config.DateColumn(
            "Order Date", format="DD.MM.YYYY"
        ),
        "region": "Region",
        "category": "Category",
        "product": "Product Name",
        "quantity": "Quantity",
        "unit_price": st.column_config.NumberColumn(
            "Unit Price", format="€%.2f"
        ),
        "revenue": st.column_config.NumberColumn(
            "Revenue", format="€%.2f"
        )
    }
)
