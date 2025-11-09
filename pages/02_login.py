import streamlit as st
from utils.supabase_client import supabase

st.set_page_config(page_title="GreenKart Login", layout="centered")
st.title("Welcome to GreenKart")

# --- User Authentication ---

def login(email, password):
    try:
        session = supabase.auth.sign_in_with_password({"email": email, "password": password})
        st.session_state['user_session'] = session
        st.rerun() # Rerun the app to reflect the login state
    except Exception as e:
        st.error(f"Login failed: {e}")

def signup(email, password):
    try:
        session = supabase.auth.sign_up({"email": email, "password": password})
        if session:
            st.success("Sign up successful! Please check your email to verify your account.")
    except Exception as e:
        st.error(f"Sign up failed: {e}")

def logout():
    if 'user_session' in st.session_state:
        del st.session_state['user_session']
    st.rerun()

# --- UI ---

# If user is already logged in, show a welcome message and a logout button
if 'user_session' in st.session_state:
    user = st.session_state['user_session'].user
    st.write(f"Welcome, {user.email}!")
    st.button("Logout", on_click=logout)
    st.page_link("app.py", label="Go to Home", icon="🏠")

else:
    st.subheader("Please log in or sign up to continue")

    # TODO: Implement Google OAuth Sign-in Button
    # st.button("Sign in with Google") 

    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submit_button = st.form_submit_button("Login")
            if submit_button:
                if email and password:
                    login(email, password)
                else:
                    st.warning("Please enter both email and password.")

    with signup_tab:
        with st.form("signup_form"):
            email = st.text_input("Email", key="signup_email")
            password = st.text_input("Password", type="password", key="signup_password")
            confirm_password = st.text_input("Confirm Password", type="password")
            signup_button = st.form_submit_button("Sign Up")
            if signup_button:
                if email and password and (password == confirm_password):
                    signup(email, password)
                else:
                    st.warning("Please fill out all fields and ensure passwords match.")