import streamlit as st
from utils.supabase_client import supabase
from utils.barcode import decode_barcode_from_bytes
from utils.openfoodfacts import lookup_barcode

# --- Auth Check ---
if 'user_session' not in st.session_state:
    st.warning("Please log in to access this page.")
    st.page_link("pages/02_login.py", label="Go to Login", icon="➡️")
    st.stop()

st.set_page_config(page_title="Scan Product", layout="centered")
st.title("📷 Scan Product Barcode")

# --- Helper Functions ---

def award_eco_coins(eco_score: str, user_id):
    """Calculates and awards EcoCoins based on the product's eco-score."""
    coin_map = {"A": 50, "B": 30, "C": 10}
    coins_to_award = coin_map.get(eco_score.upper(), 0)

    if coins_to_award > 0:
        try:
            # Use Supabase RPC to atomically increment the user's coin balance
            supabase.rpc('increment_eco_coins', {'user_id_in': user_id, 'coins_to_add': coins_to_award}).execute()
            st.success(f"🎉 You earned {coins_to_award} EcoCoins!")
        except Exception as e:
            st.error(f"Failed to award EcoCoins: {e}")
    else:
        st.info("This product does not earn EcoCoins.")

def add_product_manually(barcode, name, brand, category):
    """Adds a new product to the database."""
    try:
        product_data = {
            "barcode": barcode,
            "name": name,
            "brand": brand,
            "category": category,
        }
        supabase.table("products").insert(product_data).execute()
        st.success(f"Successfully added '{name}' to the product database!")
    except Exception as e:
        st.error(f"Error adding product: {e}")

# --- UI and Main Logic ---

# Initialize session state for scanning
if 'barcode_found' not in st.session_state:
    st.session_state.barcode_found = False
if 'decoded_barcode_data' not in st.session_state:
    st.session_state.decoded_barcode_data = None

st.info("Point camera at a product barcode and click 'Scan'.")

# Display camera input
camera_image = st.camera_input("Take a picture of the barcode", key="unique_camera_input")

# Only process if an image is captured and a barcode hasn't been found yet
if camera_image is not None and not st.session_state.barcode_found:
    image_bytes = camera_image.getvalue()
    barcode = decode_barcode_from_bytes(image_bytes)

    if barcode:
        st.session_state.barcode_found = True
        st.session_state.decoded_barcode_data = barcode
        st.success(f"Barcode found: {barcode}")
        st.rerun() # Rerun to display product info
    else:
        st.warning("No barcode detected in this image. Try again.")

# --- UI and Main Logic (after barcode is found) ---
if st.session_state.barcode_found and st.session_state.decoded_barcode_data:
    barcode = st.session_state.decoded_barcode_data
    
    # 2. Look up barcode in OpenFoodFacts
    product_info = lookup_barcode(barcode)
    
    if product_info:
        # --- Product Found ---
        st.subheader("Product Found!")
        col1, col2 = st.columns(2)
        with col1:
            if product_info.get("image_url"):
                st.image(product_info["image_url"], width=150)
        with col2:
            st.metric("Product Name", product_info.get("name", "N/A"))
            st.metric("Brand", product_info.get("brand", "N/A"))
            st.metric("Eco-Score", product_info.get("eco_score", "Unknown"))

        # 3. Award EcoCoins
        user = st.session_state['user_session'].user
        award_eco_coins(product_info["eco_score"], user.id)

    else:
        # --- Product Not Found ---
        st.subheader("Product Not Found")
        st.write(f"We couldn't find a product with barcode `{barcode}`.")
        
        with st.expander("Add Product Manually"):
            with st.form("manual_add_form"):
                st.write("Help our community by adding this product!")
                name = st.text_input("Product Name")
                brand = st.text_input("Brand")
                category = st.text_input("Category (e.g., Snack, Drink)")
                
                submitted = st.form_submit_button("Add Product")
                if submitted:
                    if name and brand:
                        add_product_manually(barcode, name, brand, category)
                    else:
                        st.warning("Please provide at least a name and brand.")