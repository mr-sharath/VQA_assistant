import os
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv
from utils.prompt_builder import build_vqa_prompt, build_caption_prompt

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")
genai.configure(api_key=api_key)

def get_gemini_response(image: Image.Image, prompt: str):
    """
    Gets a response from the Gemini Pro Vision model for a given image and prompt.
    """
    if image is None or not prompt:
        return "Please upload an image and provide a prompt."
    
    model = genai.GenerativeModel('gemini-2.0-flash-exp')
    try:
        response = model.generate_content([prompt, image])
        return response.text
    except Exception as e:
        return f"An error occurred: {e}"

def generate_answer(image: Image.Image, question: str, ocr_text: str = "") -> str:
    """Generates an answer to a question about an image."""
    prompt = build_vqa_prompt(question, ocr_text)
    return get_gemini_response(image, prompt)

def generate_caption(image: Image.Image) -> str:
    """Generates a caption for an image."""
    prompt = build_caption_prompt()
    return get_gemini_response(image, prompt)