import streamlit as st

st.title("chai maker")

if st.button("make chai"):
    st.success("your chai is being brewed")
    
add_masala = st.checkbox("add masala :")
if add_masala:
    st.write("masala added to your chai") # or we can use st.succes("masala added to your chai")

tea_type = st.radio("select your base :", ["milk","water","Almond Milk"])
st.success(f"selected base is {tea_type}")

flavour = st.selectbox("choose flavour :", ["Adrak","Kesar","Tulsi"])
st.success(f"your flavour is {flavour}")

level = st.slider("Sugar level(spoon) :", 0,5,1)
st.write(f"selected sugar spoon is {level}")

cup = st.number_input("How many cup",min_value = 1,max_value = 10,step = 1)
if cup:
    st.success(f"your {cup} cup is selected")
    
name = st.text_input("Enter your name :")
if name:
    st.write(f"Welcome {name} ! your chai is on the way")
    
date = st.date_input("Enter your date")

if date:
    st.success(f"your date is {date}")