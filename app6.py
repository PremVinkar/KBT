import streamlit as st

st.title("Simple Registration Form")


with st.form("my_form"):
    
    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", step=1, format="%d")
    email = st.text_input("Enter your email")
    gender = st.selectbox("Select Gender", ["Male", "Female", "Other"])
    
    submit = st.form_submit_button("Submit")

if submit:
    st.success("Form Submitted Successfully ✅")
    st.write("### Submitted Details")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Email:", email)
    st.write("Gender:", gender)

  