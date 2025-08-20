# 🖼️ Chat With Your Images - A Visual Q\&A Bot

Hey there\! This is a little project I built to let you have a conversation with your images. Ever looked at a dense chart or a scanned document and wished you could just *ask* it a question? Well, now you can.

You upload an image, and this tool, powered by Google's Gemini AI, will answer any natural language question you have about it.

## \#\# What's Inside? ✨

  * **Upload Anything:** Accepts `.jpg`, `.png`, and even `.pdf` files. It'll just grab the first page of a PDF and treat it like an image.
  * **Sees and Reads:** It uses OCR (Optical Character Recognition) to read any text in the image, giving the AI extra context to answer your questions accurately.
  * **Simple Chat:** A clean, straightforward chat interface to ask questions and get answers.
  * **Session History:** Remembers your conversation for the current image, so you can ask follow-up questions.

-----

## \#\# Tech I Used 🛠️

  * **Python** – The brains of the operation.
  * **Streamlit** – For building this simple and clean web UI without tearing my hair out.
  * **Google Gemini 1.5 Flash** – The powerful multimodal AI model that understands both the image and my questions.
  * **Pillow, PyTesseract, & Poppler** – The trio that handles all the image processing and text extraction.

-----

## \#\# How to Get It Running 🚀

Got the code? Cool. Here’s how to get it running on your machine in 5 steps.

### **Step 1: Install the Python Stuff**

First, make sure you have all the necessary Python packages. I've listed them in the `requirements.txt` file. Just run this in your terminal from the main project folder:

```bash
pip install -r requirements.txt
```

### **Step 2: Install Tesseract (Super Important\!)**

This app uses Tesseract to read text from images. You need to install it on your system (it's not a Python package).

  * **macOS**: `brew install tesseract`
  * **Ubuntu/Debian**: `sudo apt update && sudo apt install tesseract-ocr`
  * **Windows**: Download the installer from [this page](https://www.google.com/search?q=https://github.com/UB-Mannheim/tesseract/wiki). Make sure to add it to your system's PATH during installation.

### **Step 3: Set Up Your API Key**

The app needs a Google AI API key to work.

1.  Get your key from [Google AI Studio](https://aistudio.google.com/app/apikey).
2.  In the project folder, create a new file named `.env`.
3.  Add your key to that file like this:

<!-- end list -->

```
GOOGLE_API_KEY="YOUR_API_KEY_HERE"
```

### **Step 4: Fire It Up\!**

Now for the fun part. Open your terminal and make sure you are in the **root project folder** (`genai_vqa_assistant/`). Run the following command:

```bash
python -m streamlit run ui/app.py
```

> **Note:** Running it this way (`python -m`) from the root folder is important so Python can find all the project files correctly.

Your browser should pop open with the app ready to go\!

-----

## \#\# How to Use It 🤔

It's pretty straightforward:

1.  **Upload:** Use the sidebar to upload an image, chart, or PDF.
2.  **Wait:** Let the app process it. You'll see a preview and some extracted info.
3.  **Ask:** Type any question into the chat box at the bottom and hit Enter.
4.  **Enjoy\!** Get your answer and ask as many follow-ups as you want.

Hope you have fun playing with it\!