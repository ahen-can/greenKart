import streamlit as st
from utils.supabase_client import supabase
import time

# --- Auth Check ---
if 'user_session' not in st.session_state:
    st.warning("Please log in to access this page.")
    st.page_link("pages/02_login.py", label="Go to Login", icon="➡️")
    st.stop()

st.set_page_config(page_title="Community", layout="centered")
st.title("💬 Community Feed")

# --- Data Fetching ---
user = st.session_state['user_session'].user

@st.cache_data(ttl=60)
def get_posts():
    """Fetches all community posts with user info, newest first."""
    try:
        # Join with the users table to get author's name
        posts_data = supabase.table("community_posts").select("*, users(full_name, avatar_url)").order("created_at", desc=True).execute()
        return posts_data.data
    except Exception as e:
        st.error(f"Error fetching posts: {e}")
        return []

# --- Create Post Logic ---
def create_post(content, user_id):
    """Inserts a new post into the database."""
    if not content.strip():
        st.warning("Post content cannot be empty.")
        return
    try:
        supabase.table("community_posts").insert({"content": content, "user_id": user_id}).execute()
        st.success("Your post has been published!")
        # Invalidate cache to show the new post
        st.cache_data.clear()
        # A small delay to let the user read the success message before rerun
        time.sleep(1)
        st.rerun()
    except Exception as e:
        st.error(f"Error creating post: {e}")

# --- UI ---

# Form to create a new post
st.subheader("Create a New Post")
with st.form("new_post_form", clear_on_submit=True):
    post_content = st.text_area("What's on your mind?")
    submitted = st.form_submit_button("Post")
    if submitted:
        create_post(post_content, user.id)

st.divider()

# Display existing posts
st.subheader("Recent Posts")
posts = get_posts()

if not posts:
    st.info("No posts yet. Be the first to share something!")
else:
    for post in posts:
        author_name = "Anonymous"
        # The joined user data is in a dictionary
        if post.get('users'):
            author_name = post['users'].get('full_name', 'Anonymous')

        # Using st.container to group elements for each post
        with st.container(border=True):
            st.markdown(f"**{author_name}** · <small>{post['created_at'][:10]}</small>", unsafe_allow_html=True)
            st.write(post['content'])

# Add a refresh button
if st.button("Refresh Feed"):
    st.cache_data.clear()
    st.rerun()