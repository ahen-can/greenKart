import streamlit as st
from utils.supabase_client import supabase

# --- Auth Check ---
if 'user_session' not in st.session_state:
    st.warning("Please log in to access this page.")
    st.page_link("pages/02_login.py", label="Go to Login", icon="➡️")
    st.stop()

st.set_page_config(page_title="Home", layout="centered")
st.title("🏠 Home")

# --- Data Fetching ---
user = st.session_state['user_session'].user

@st.cache_data(ttl=60)
def get_user_profile(user_id):
    """Fetches the user's profile data."""
    try:
        profile_data = supabase.table("users").select("full_name, eco_coins").eq("id", user_id).single().execute()
        return profile_data.data
    except Exception:
        return None

# --- UI ---
profile = get_user_profile(user.id)
name = user.email
if profile and profile.get('full_name'):
    name = profile['full_name']

st.header(f"Welcome back, {name}!", divider='rainbow')

if profile:
    st.metric("Your EcoCoin Balance", f"{profile.get('eco_coins', 0)} 🪙")

st.info("Ready to make a difference? Scan a product to get started!")

col1, col2 = st.columns(2)
with col1:
    st.page_link("pages/04_scan.py", label="Scan a Product", icon="📷", use_container_width=True)
with col2:
    st.page_link("pages/05_rewards.py", label="View Rewards", icon="🏆", use_container_width=True)

st.page_link("pages/06_community.py", label="Check the Community Feed", icon="💬", use_container_width=True)