import streamlit as st
from utils.supabase_client import supabase

# --- Auth Check ---
if 'user_session' not in st.session_state:
    st.warning("Please log in to access this page.")
    st.page_link("pages/02_login.py", label="Go to Login", icon="➡️")
    st.stop()

st.set_page_config(page_title="My Profile", layout="centered")
st.title("👤 My Profile")

# --- Data Fetching ---
user = st.session_state['user_session'].user

@st.cache_data(ttl=60)
def get_user_profile(user_id):
    """Fetches the user's profile data."""
    try:
        profile_data = supabase.table("users").select("*").eq("id", user_id).single().execute()
        return profile_data.data
    except Exception as e:
        st.error(f"Error fetching profile: {e}")
        return None

# --- Update Logic ---
def update_profile(user_id, full_name):
    """Updates the user's full name."""
    if not full_name.strip():
        st.warning("Full name cannot be empty.")
        return
    try:
        supabase.table("users").update({"full_name": full_name}).eq("id", user_id).execute()
        st.success("Profile updated successfully!")
        st.cache_data.clear()
    except Exception as e:
        st.error(f"Error updating profile: {e}")

# --- UI ---
profile = get_user_profile(user.id)

if profile:
    st.metric("Email", user.email)
    st.metric("EcoCoin Balance", f"{profile.get('eco_coins', 0)} 🪙")

    st.divider()

    st.subheader("Edit Profile")
    with st.form("update_profile_form"):
        full_name = st.text_input("Full Name", value=profile.get("full_name", ""))
        submitted = st.form_submit_button("Save Changes")
        if submitted:
            update_profile(user.id, full_name)
else:
    st.error("Could not load user profile.")

# Add a refresh button
if st.button("Refresh Profile"):
    st.cache_data.clear()
    st.rerun()