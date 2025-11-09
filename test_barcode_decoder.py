import os
import sys
from PIL import Image
import io
import numpy as np
import zxingcpp

# Add the project root to the Python path to allow importing from 'utils'
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__)))
sys.path.insert(0, project_root)

# This is a simplified version for testing outside Streamlit
def test_decode_barcode_from_bytes_standalone(image_bytes: bytes) -> str | None:
    """
    Decodes a barcode from an image provided as bytes, without Streamlit calls.
    """
    if not image_bytes:
        return None

    try:
        image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        image_np = np.array(image) # Convert PIL Image to numpy array
        
        results = zxingcpp.read_barcodes(image_np)
        
        if results:
            return results[0].text
        else:
            return None
            
    except Exception as e:
        print(f"Error during standalone barcode decoding: {e}")
        return None

# Path to the images directory
images_dir = os.path.join(project_root, "images")

# List of image files to test
image_files = [f for f in os.listdir(images_dir) if f.endswith(('.png', '.jpg', '.jpeg'))]

if not image_files:
    print(f"No image files found in {images_dir}")
else:
    for image_file in image_files:
        image_path = os.path.join(images_dir, image_file)
        print(f"\nAttempting to decode barcode from: {image_path}")

        if not os.path.exists(image_path):
            print(f"Error: Image not found at {image_path}")
            continue

        with open(image_path, "rb") as f:
            image_bytes = f.read()

        decoded_data = test_decode_barcode_from_bytes_standalone(image_bytes)

        if decoded_data:
            print(f"Successfully decoded barcode: {decoded_data}")
        else:
            print(f"Failed to decode barcode from {image_file}.")
            print("This could indicate an issue with the zxingcpp library or the image itself.")