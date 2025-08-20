# ui/app.py
import streamlit as st
from vision.image_loader import load_image
from vision.ORC_extractor import extract_text_from_image
from vision.vision_llm import generate_answer, generate_caption
from utils.prompt_builder import build_vqa_prompt, build_caption_prompt

# --- Page Configuration ---
st.set_page_config(
    page_title="GenAI Visual Question Answering 🤖",
    page_icon="🖼️",
    layout="wide"
)

# --- Session State Initialization ---
if "image" not in st.session_state:
    st.session_state.image = None
    st.session_state.caption = ""
    st.session_state.ocr_text = ""
    st.session_state.messages = []

# --- UI Components ---
st.title("🖼️ GenAI-Powered Visual Question Answering (VQA)")
st.write("Upload an image, chart, or document and ask any question about its content!")

# --- Sidebar for Image Upload and Details ---
with st.sidebar:
    st.header("1. Upload Your Image")
    uploaded_file = st.file_uploader(
        "Choose a .jpg, .png, or .pdf file",
        type=["jpg", "png", "pdf"]
    )

    if uploaded_file is not None:
        # Process the file only if it's a new file
        if st.session_state.image is None or uploaded_file.getvalue() != st.session_state.get('uploaded_file_bytes', b''):
            with st.spinner("Processing image..."):
                st.session_state.uploaded_file_bytes = uploaded_file.getvalue()
                st.session_state.image = load_image(uploaded_file)
                if st.session_state.image:
                    st.session_state.ocr_text = extract_text_from_image(st.session_state.image)
                    st.session_state.caption = generate_caption(st.session_state.image)
                    # Clear previous chat history on new image upload
                    st.session_state.messages = []
                else:
                    st.error("Failed to load the image. Please try another file.")
    
    if st.session_state.image:
        st.subheader("Image Preview")
        st.image(st.session_state.image, use_column_width=True)
        
        with st.expander("📝 Image Details"):
            st.success("Image Caption:")
            st.write(st.session_state.caption)
            st.info("Extracted Text (OCR):")
            st.text_area("OCR Output", st.session_state.ocr_text, height=200, disabled=True)

# --- Main Chat Interface ---
st.header("2. Ask Questions")

if st.session_state.image is None:
    st.info("Please upload an image in the sidebar to begin.")
else:
    # Display existing chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input
    if prompt := st.chat_input("What would you like to know about the image?"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate and display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = generate_answer(
                    image=st.session_state.image,
                    question=prompt,
                    ocr_text=st.session_state.ocr_text
                )
                st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})