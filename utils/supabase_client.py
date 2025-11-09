import streamlit as st
from supabase import create_client, Client

# Initialize connection.
# Uses st.cache_resource to only run once.
@st.cache_resource
def init_supabase_client() -> Client:
    """
    Initializes and returns a Supabase client using credentials from Streamlit secrets.
    """
    supabase_url = st.secrets["SUPABASE_URL"]
    supabase_key = st.secrets["SUPABASE_ANON_KEY"]
    return create_client(supabase_url, supabase_key)

supabase = init_supabase_client()