# utils/prompt_builder.py

def build_vqa_prompt(question: str, ocr_text: str = None) -> str:
    """Builds a comprehensive prompt for the VQA task."""
    
    prompt = f"Based on the image provided, please answer the following question: '{question}'"
    
    if ocr_text:
        prompt += (
            "\n\nFor additional context, here is the text extracted from the image via OCR:\n"
            "--- OCR Text ---\n"
            f"{ocr_text}\n"
            "--- End OCR Text ---\n"
            "Please use the visual information in the image as the primary source, "
            "and this OCR text to supplement your understanding if needed."
        )
    
    return prompt

def build_caption_prompt() -> str:
    """Builds a prompt to generate a concise caption for the image."""
    return "Provide a concise, one-sentence caption describing this image."