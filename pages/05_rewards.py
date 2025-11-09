import streamlit as st
from utils.supabase_client import supabase

# --- Auth Check ---
if 'user_session' not in st.session_state:
    st.warning("Please log in to access this page.")
    st.page_link("pages/02_login.py", label="Go to Login", icon="➡️")
    st.stop()

st.set_page_config(page_title="Rewards", layout="centered")
st.title("🏆 Rewards Center")

# --- Data Fetching ---
user = st.session_state['user_session'].user

@st.cache_data(ttl=60)
def get_user_coins(user_id):
    """Fetches the current user's EcoCoin balance."""
    try:
        user_data = supabase.table("users").select("eco_coins").eq("id", user_id).single().execute()
        return user_data.data.get("eco_coins", 0)
    except Exception as e:
        st.error(f"Error fetching coin balance: {e}")
        return 0

@st.cache_data(ttl=300)
def get_rewards():
    """Fetches the list of available rewards."""
    try:
        rewards_data = supabase.table("rewards").select("*").order("cost", desc=False).execute()
        return rewards_data.data
    except Exception as e:
        st.error(f"Error fetching rewards: {e}")
        return []

# --- Redeem Logic ---
def redeem_reward(reward_cost, user_id):
    """Attempts to redeem a reward by decrementing user's coins."""
    current_coins = get_user_coins(user_id)
    if current_coins >= reward_cost:
        try:
            # Use the RPC to decrement coins atomically
            supabase.rpc('increment_eco_coins', {'user_id_in': user_id, 'coins_to_add': -reward_cost}).execute()
            st.success(f"Reward redeemed! Your new balance is {current_coins - reward_cost} EcoCoins.")
            # Invalidate caches to show updated data
            st.cache_data.clear()
        except Exception as e:
            st.error(f"Redemption failed: {e}")
    else:
        st.warning("You don't have enough EcoCoins to redeem this reward.")

# --- UI ---
user_coins = get_user_coins(user.id)
st.metric("Your EcoCoin Balance", f"{user_coins} 🪙")

st.divider()

st.subheader("Available Rewards")
rewards = get_rewards()

if not rewards:
    st.info("No rewards available at the moment. Check back later!")
else:
    for reward in rewards:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**{reward['title']}**")
            st.caption(reward.get('description', ''))
        with col2:
            st.button(f"{reward['cost']} 🪙", key=f"redeem_{reward['id']}", on_click=redeem_reward, args=(reward['cost'], user.id))

# Add a refresh button to manually clear cache
if st.button("Refresh Data"):
    st.cache_data.clear()
    st.rerun()