import streamlit as st

st.title("Age calculator")
Year = st.number_input("Enter The Birth year",min_value = 2000,max_value = 2025)
if Year:
    st.success(f"Your age is {2026 - Year}")