import streamlit as st
from datetime import date

st.title("Workshop Registration")
st.subheader("Section 1: Personal Details")
name = st.text_input("Enter Your Name :")
if name:
    st.success(f"Welcome {name} !")

start_date = date(2026, 4, 10)
end_date = date(2026, 4, 12)
date = st.date_input("Select your preferred workshop date",value = start_date ,min_value = start_date, max_value = end_date)
if date:
    st.success(f"Your date {date} is Confirmed")

st.subheader("Section 2: Technical Choice ")  
topic = st.selectbox("Choose your Workshop Topic",["AI/ML", "Data Science", "Web Development", "Cyber Security"])
if topic:
    st.write(f"Workshop topic is : {topic}")
    
Rate = st.slider("Rate your current skill level in this topic (0 to 10)",0,10,1)

st.subheader("Section 3: Preferences ")
st.radio("Select Attendance Mode",["Virtual (online)","Physical (Campus)"])

st.text("Additional Requirements :")
st.checkbox("Need Laptop on Rent")
st.checkbox("Need Lunch Coupon")
st.checkbox("Need Participation Certificate")

st.subheader("Section 4: Final Submission Logic")

generate = st.button("Generate My Digital Pass")
if generate:
    st.success(f"your pass is being generated ! Thanks For filling this form")