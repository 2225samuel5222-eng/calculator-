import streamlit as st

num1 = st.number_input("enter first number")
operator = st.text_input("enter_operator(+, -,/,_ ):")
num2 = st.number_input("enter second number")

if st.button("Calculate"):
    if operator == "+":
        results = num1+num2
    elif operator == "_":
        results = num1*num2
    elif operator == "/":
        results = num1/num2
    elif operator == "-":
        results = num1-num2
    else:
        results = ("invalid operator")
    st.write("results:", results)

