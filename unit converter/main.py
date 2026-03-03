import streamlit as st

# 1. Page Configuration (The Tab name and Icon)
st.set_page_config(page_title="Ultimate Converter", page_icon="⚖️", layout="centered")

# Custom CSS for a better look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("⚖️ Universal Unit Converter")
st.write("Convert between different units of measurement instantly.")

# 2. Organize into Categories
category = st.sidebar.selectbox("Select Category", ["Length", "Weight", "Temperature"])

# 3. Dynamic Conversion Logic
if category == "Length":
    unit_type = st.selectbox("Select Conversion", ["Kilometers to Miles", "Miles to Kilometers"])
elif category == "Weight":
    unit_type = st.selectbox("Select Conversion", ["Kilograms to Pounds", "Pounds to Kilograms"])
elif category == "Temperature":
    unit_type = st.selectbox("Select Conversion", ["Celsius to Fahrenheit", "Fahrenheit to Celsius"])

# 4. Input Layout
col1, col2 = st.columns(2)

with col1:
    value = st.number_input("Enter Value", value=0.0)

# 5. Conversion Brain
def perform_conversion(selection, val):
    if selection == "Kilometers to Miles": return val * 0.621371, "mi"
    if selection == "Miles to Kilometers": return val / 0.621371, "km"
    if selection == "Celsius to Fahrenheit": return (val * 9/5) + 32, "°F"
    if selection == "Fahrenheit to Celsius": return (val - 32) * 5/9, "°C"
    if selection == "Kilograms to Pounds": return val * 2.20462, "lbs"
    if selection == "Pounds to Kilograms": return val / 2.20462, "kg"
    return 0, ""

# 6. Display Result
result, unit_label = perform_conversion(unit_type, value)

with col2:
    st.write(f"### Result")
    st.success(f"{result:.2f} {unit_label}") 

# 7. Fun Feature: The Formula Info
with st.expander ("Show Formula"):

    if "Kilometers to Miles" in unit_type:
        st.write("Formula: $Miles = Kilometers \\times 0.621371$")
    elif "Celsius" in unit_type:
        st.write("Formula: $F = (C \\times 9/5) + 32$")

# Footer
st.markdown("---")
st.markdown("<center>Developed with ✨ by <b>Rida Khan</b></center>", unsafe_allow_html=True)
