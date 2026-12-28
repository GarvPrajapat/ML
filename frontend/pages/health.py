import streamlit as st
import httpx

st.title("➕ health Score Predecter ➕")

input1 = st.number_input("Enter the Systolic")
input2 = st.number_input("Enter the Diatolic")
input3 = st.number_input("Enter the Sugar Level")

if st.button("Predect Health Score"):
    if not (input1 and input2 and input3):
        st.error("Fill all the input fields")
    else:
        response = httpx.post(
            url="http://127.0.0.1:8000/health/",
            json={'inputs':(input1,input2,input3)}
        )
        if response and response.status_code == 200:
            value = response.json()['response']
            st.title(f"the Health Score is : {value}")
        else:
            st.error("something went wrong...")
            