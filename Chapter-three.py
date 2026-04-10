import streamlit as st

st.title("Chai Taste Poll")

col1,col2 = st.columns(2)

with col1:
    st.header("Masala Tea")
    st.image("C:\B-Tech\streamlit\Masala_tea.jpg",width = 230)
    Vote1 = st.button("Vote For Masala Chai")
         
with col2:
    st.header("Adrak Tea")
    st.image("C:\B-Tech\streamlit\Adrak_tea.jpg",width = 230)
    Vote2 = st.button("Vote For Adrak Chai")
    

if Vote1:
    st.success(f"Thank you for voting masala tea")
elif Vote2:
    st.success(f"Thank you for voting Adrak tea")
    
    
name = st.sidebar.text_input("Enter Name:")
Tea = st.sidebar.selectbox("Choose Your Tea",["Masala Tea","Kesar Tea","Adrak Tea"])

st.sidebar.write(f"Welcome {name} ,Your {Tea} is Being brewed")
# st.write(f"Welcome {name} ,Your {Tea} is Being brewed") it will see out of the side bar

with st.expander("Show Chai making instructions"):
    st.write("""
             1. Boil water with Tea leaves
             2. Add milk and spices
             3. Serve Hot
             """)
    
st.markdown("# Welcome to Chai Maker App")
st.markdown(" > Blockquote")