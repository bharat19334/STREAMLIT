import streamlit as st

st.title("hello streamlit")
st.subheader("Brewed with streamlit")
st.text("welcome to your first amazing website")
st.write("choose your fav. variety of guice")

guice = st.selectbox("fav guice :", ["banana","mango","pineapple"])
st.write(f"You choose {guice}. superb choice")

st.success("your guice is brewed")