# vision/ocr_extractor.py
import pytesseract
from PIL import Image

def extract_text_from_image(image: Image.Image) -> str:
    """
    Extracts text from a PIL Image using Tesseract OCR.

    Args:
        image: A PIL.Image.Image object.

    Returns:
        The extracted text as a string.
    """
    if image is None:
        return ""
    try:
        text = pytesseract.image_to_string(image)
        return text
    except pytesseract.TesseractNotFoundError:
        return "Tesseract is not installed or not in your PATH. Please install it to use OCR."
    except Exception as e:
        print(f"An error occurred during OCR: {e}")
        return ""