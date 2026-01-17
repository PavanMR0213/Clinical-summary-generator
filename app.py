import streamlit as st
import requests

API_URL = "http://localhost:8000/generate_summary"

st.title("🩺 Clinical Summary Generator")

patient_id = st.text_input("Enter Patient ID")

if st.button("Generate Summary"):
    response = requests.post(API_URL, json={"patient_id": patient_id})

    if response.status_code == 200:
        data = response.json()

        st.subheader("Clinical Summary")
        for item in data["summary"]:
            st.markdown(f"**• {item['statement']}**")
            st.caption(f"Source: {item['source']}")
    else:
        st.error("Failed to generate summary")
