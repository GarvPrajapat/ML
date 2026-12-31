import streamlit as st 

st.set_page_config(layout="centered",initial_sidebar_state="collapsed")

st.markdown("## this is home page of Data Science Learning ")

st.title("Models")

health_page = st.button("Health")

if health_page:
    st.switch_page("./pages/health.py")
