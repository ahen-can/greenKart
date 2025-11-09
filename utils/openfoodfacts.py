import requests
import streamlit as st

# Base URL for the OpenFoodFacts API
OPENFOODFACTS_API_URL = "https://world.openfoodfacts.org/api/v0/product/"

def lookup_barcode(barcode: str) -> dict | None:
    """
    Queries the OpenFoodFacts API for a product using its barcode.

    Args:
        barcode: The product barcode string.

    Returns:
        A dictionary containing product information if found, otherwise None.
    """
    if not barcode:
        return None

    api_url = f"{OPENFOODFACTS_API_URL}{barcode}.json"
    
    try:
        response = requests.get(api_url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        
        data = response.json()

        if data.get("status") == 1:
            product = data.get("product")
            if product:
                # Extract relevant information
                product_info = {
                    "name": product.get("product_name", "N/A"),
                    "brand": product.get("brands", "N/A"),
                    "image_url": product.get("image_url", None),
                    "eco_score": product.get("ecoscore_grade", "unknown").upper(),
                    "barcode": barcode,
                }
                return product_info
        else:
            st.warning(f"Product with barcode '{barcode}' not found in OpenFoodFacts.")
            return None

    except requests.exceptions.RequestException as e:
        st.error(f"An error occurred while querying the OpenFoodFacts API: {e}")
        return None
    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")
        return None