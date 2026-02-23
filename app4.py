import streamlit as st

st.title("simple chatbot")

Question = st.text_input("Ask your question")

if st.button("Send"):
    st.write(f"Your question is: {Question}")
    st.write("Chatbot is on the process i will answer you soon")