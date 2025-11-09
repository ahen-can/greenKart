import streamlit as st

st.set_page_config(page_title="How It Works", layout="centered")

st.title("♻️ How GreenKart Works")

st.header("A simple guide to sustainable shopping.", divider='green')

st.markdown(
    """
    Welcome to GreenKart! Our mission is to empower you to make environmentally conscious decisions every time you shop.

    ### 1. Scan & Discover
    - Use the **Scan** page to take a picture of any product's barcode.
    - We instantly decode the barcode and fetch the product's details, including its **Eco-Score** (if available) from the OpenFoodFacts database.

    ### 2. Earn EcoCoins
    - For every product you scan with a good Eco-Score (A, B, or C), you earn **EcoCoins**!
    - The better the score, the more coins you get.

    ### 3. Redeem Rewards
    - Visit the **Rewards** page to see your coin balance.
    - Spend your EcoCoins on cool rewards and discounts.

    ### 4. Join the Community
    - Share your sustainable finds, ask questions, and connect with others on the **Community** page.

    **Ready to get started?**
    """
)

st.page_link("pages/02_login.py", label="Sign Up or Login", icon="➡️")