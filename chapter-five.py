import streamlit as st
import requests

st.title("Live currency converter")
amount = st.number_input("Enter the amount in INR", min_value=1)
target_currency = st.selectbox("Convert to:", ["USD", "EUR", "GBP", "JPY"])

if st.button("Convert"):
    Url = "https://api.exchangerate-api.com/v4/latest/inr"
    response = requests.get(Url)

    if response.status_code == 200:
        data = response.json()
        rate = data["rates"] [target_currency]
        converted = rate*amount
        st.success(f"{amount} INR = {converted:.2f} {target_currency}")
    else:
        st.error("Failed to fetch conersion rate")