import streamlit as st

st.title("🧮 Expression Calculator")

# User input
expression = st.text_input(
    "Enter mathematical expression",
    placeholder="Example: 2+3-5*4"
)

if st.button("Calculate"):

    try:
        # Allow only numbers and mathematical operators
        allowed_characters = "0123456789+-*/(). "

        if all(char in allowed_characters for char in expression):

            result = eval(expression)

            st.success(f"Result = {result}")

        else:
            st.error("Invalid characters in expression!")

    except:
        st.error("Please enter a valid expression")