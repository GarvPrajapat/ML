import streamlit as st
import httpx

st.title("health Score Predecter")

with st.expander("📋 Insurance Underwriting Guide"):
    st.markdown("""
    This model predicts an applicant's **Health Score** from their vitals to assist with insurance policy approval.

    **Reference Ranges:**
    * **Systolic BP:** `118–125 mmHg` (Ideal)
    * **Diastolic BP:** `78–82 mmHg` (Ideal)
    * **Sugar Level:** `88–102 mg/dL` (Ideal)

    **Policy Decision Tiers:**
    * **85 – 100:** Low Risk — Approve standard policy
    * **70 – 84:** Moderate Risk — Approve with higher premium / manual review
    * **Below 70:** High Risk — Decline or require medical exam

    *Note: Built on a small demo dataset (`health.csv`) for learning purposes.*
    """.title())

input1 = st.slider("Enter the Systolic (mmHg)", min_value=70, max_value=220, value=120)
input2 = st.slider("Enter the Diastolic (mmHg)", min_value=40, max_value=140, value=80)
input3 = st.slider("Enter the Sugar Level (mg/dL)", min_value=50, max_value=400, value=100)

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
            st.balloons()
        else:
            st.error("something went wrong...")
            