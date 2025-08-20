# vision/image_loader.py
from PIL import Image
from pdf2image import convert_from_bytes
import io

def load_image(uploaded_file):
    """
    Loads an image from an uploaded file object.
    Supports JPG, PNG, and PDF formats. For PDFs, it converts the first page.
    
    Args:
        uploaded_file: A file-like object from Streamlit's file_uploader.

    Returns:
        A PIL.Image.Image object or None if the format is unsupported.
    """
    if uploaded_file is None:
        return None

    file_extension = uploaded_file.name.split('.')[-1].lower()
    file_bytes = uploaded_file.getvalue()

    try:
        if file_extension in ["jpg", "jpeg", "png"]:
            image = Image.open(io.BytesIO(file_bytes))
            return image
        elif file_extension == "pdf":
            # Convert the first page of the PDF to an image
            images = convert_from_bytes(file_bytes, first_page=1, last_page=1)
            if images:
                return images[0]
            else:
                return None
        else:
            print(f"Unsupported file format: {file_extension}")
            return None
    except Exception as e:
        print(f"Error loading file: {e}")
        return None