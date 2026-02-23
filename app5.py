import streamlit as st

st.markdown(""" 
<style>
            .stButton>button {
                background-color: green;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }

</style>

            

""", unsafe_allow_html=True)






import streamlit as st

st.title("Welcome to basic streamlit app")

age = st.slider("Select your age", 0, 100, 25)
city = st.selectbox("Select your city", ["Delhi", "Mumbai", "pune", "Nashik"])

if st.button("Show details"):
    st.write(f"Your age is {age} and you live in {city}.")