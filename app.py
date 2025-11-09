import streamlit as st

st.set_page_config(
    page_title="GreenKart",
    layout="centered"
)

# Check if the user is logged in
if 'user_session' not in st.session_state:
    st.warning("You are not logged in. Please go to the Login page to sign in.")
    st.page_link("pages/02_login.py", label="Go to Login", icon="➡️")
    # Stop the app from running further for unauthenticated users
    st.stop()

# --- Main App for Logged-in Users ---
st.title("Welcome to GreenKart!")
st.write("Your guide to sustainable shopping.")
st.write("Use the sidebar to navigate to other pages.")

st.page_link("pages/04_scan.py", label="Scan a Product", icon="📷")
st.page_link("pages/05_rewards.py", label="View Rewards", icon="🏆")
st.page_link("pages/06_community.py", label="Community Feed", icon="💬")
st.page_link("pages/07_profile.py", label="My Profile", icon="👤")