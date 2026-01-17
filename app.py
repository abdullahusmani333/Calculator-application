import streamlit as st

# ---------- Calculation Functions ----------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b

# ---------- User Interface ----------
st.title("Web-Based Calculator")

num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

operation = st.selectbox(
    "Select Operation",
    ("Addition", "Subtraction", "Multiplication", "Division")
)

# ---------- Processing ----------
if operation == "Addition":
    result = add(num1, num2)

elif operation == "Subtraction":
    result = subtract(num1, num2)

elif operation == "Multiplication":
    result = multiply(num1, num2)

else:
    result = divide(num1, num2)

# ---------- Output ----------
st.subheader("Result")
st.write(result)
