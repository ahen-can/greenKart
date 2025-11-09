from PIL import Image
import io
import streamlit as st
import numpy as np
import zxingcpp

def decode_barcode_from_bytes(image_bytes: bytes) -> str | None:
    """
    Decodes a barcode from an image provided as bytes using zxingcpp.

    Args:
        image_bytes: The image file bytes (e.g., from st.camera_input).

    Returns:
        The decoded barcode as a string if found, otherwise None.
    """
    if not image_bytes:
        return None

    try:
        # Open the image from bytes using Pillow
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert PIL Image to numpy array (zxingcpp expects this format)
        image_np = np.array(image)
        
        # Decode barcodes using zxingcpp
        results = zxingcpp.read_barcodes(image_np)
        
        if results:
            # Return the text from the first barcode found
            barcode_data = results[0].text
            st.success(f"Barcode detected: {barcode_data}")
            return barcode_data
        else:
            st.warning("No barcode detected in the image.")
            return None
            
    except Exception as e:
        st.error(f"An error occurred during barcode decoding: {e}")
        return None
