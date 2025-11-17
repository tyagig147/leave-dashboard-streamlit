import streamlit as st
import requests

st.set_page_config(page_title="Employee Leave Management", page_icon="🏢", layout="wide")

st.title("🏢 Employee Leave Management Dashboard")

API_URL = "http://localhost:4000/api/leaves"  # Change this later to your deployed backend link

# Fetch leave data
try:
    response = requests.get(API_URL)
    response.raise_for_status()
    leaves = response.json()
except Exception as e:
    st.error(f"Error connecting to API: {e}")
    st.stop()

# Display leave data
if not leaves:
    st.info("No leave requests found.")
else:
    for leave in leaves:
        st.markdown(f"""
        **Employee:** {leave['employeeName']}  
        **From:** {leave['startDate']} → **To:** {leave['endDate']}  
        **Reason:** {leave['reason']}  
        **Status:** :blue[{leave['status']}]  
        ---
        """)

st.caption("Data fetched from Node.js backend API")
