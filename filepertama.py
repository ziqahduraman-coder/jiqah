import streamlit as st

# Title of the app
st.title("👋 Hello Streamlit!")

# Text input
name = st.text_input("Enter your name:")

# Button to trigger greeting
if st.button("Greet Me"):
    if name:
        st.success(f"Hi {name}, welcome to Streamlit!")
    else:
        st.warning("Please enter your name first.")
