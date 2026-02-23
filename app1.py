import streamlit as st

st.title("Welcome to basic streamlit app")

age = st.slider("Select your age", 0, 100, 25)
city = st.selectbox("Select your city", ["Delhi", "Mumbai", "pune", "Nashik"])

if st.button("Show details"):
    st.write(f"Your age is {age} and you live in {city}.")