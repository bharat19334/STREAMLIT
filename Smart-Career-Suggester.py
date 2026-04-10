import streamlit as st

st.title("Smart Career Suggester")
st.subheader("this is for taking your interest like which programing language you like and suitable for coding task")
st.text("welcome to your first amazing website")
st.write("choose your fav. programing language")

language = st.selectbox("Select your Fav Programing lang. :", ["Python","C++","c","Java"])
st.write(f"You have choice {language}. which is fantastic")

st.success("your language is Selected")