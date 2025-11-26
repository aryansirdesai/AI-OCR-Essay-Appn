# AI-OCR Essay Extractor

This application uses **Streamlit** and **Google Gemini** to extract structured essay data from images and PDFs.

## Prerequisites

1.  **Python 3.8+**
2.  **Poppler**: Required for PDF processing.
    -   **Mac**: `brew install poppler`
    -   **Linux**: `sudo apt-get install poppler-utils`
    -   **Windows**: Download binary and add to PATH.

## Getting a Google Gemini API Key

1.  Go to [Google AI Studio](https://aistudio.google.com/).
2.  Sign in with your Google account.
3.  Click on **"Get API key"** (top left or in the sidebar).
4.  Click **"Create API key"** (you can create it in a new project).
5.  Copy the key string.

## Installation

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Run the Streamlit app:
    ```bash
    streamlit run app.py
    ```
2.  Open the URL provided in the terminal (usually `http://localhost:8501`).
3.  Enter your **Google Gemini API Key** in the sidebar.
4.  Upload a document (Image or PDF).
5.  Click **Extract Essays**.
