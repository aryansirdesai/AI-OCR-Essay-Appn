import streamlit as st
import os
from dotenv import load_dotenv
from utils import process_uploaded_file
from processor import analyze_documents

# Load environment variables
load_dotenv()

st.set_page_config(page_title="AI-OCR Essay Extractor", layout="wide")

def main():
    st.title("📄 AI-OCR Essay Extractor")
    st.markdown("""
    Upload a document (Image or PDF) containing essays. 
    The AI will extract the **Author**, **Topic**, **Content**, and **Date** for each essay found.
    """)

    # Sidebar for Configuration
    with st.sidebar:
        st.header("Configuration")
        # Try to get key from environment, otherwise empty
        default_key = os.getenv("GEMINI_API_KEY", "")
        api_key = st.text_input("Google Gemini API Key", value=default_key, type="password", help="Get your key from AI Studio")
        st.info("This app uses Google Gemini 2.0 Flash for fast and accurate multimodal analysis.")

    # Main Content
    uploaded_file = st.file_uploader("Upload Document", type=["png", "jpg", "jpeg", "pdf"])

    if uploaded_file:
        # Preview
        st.subheader("Preview")
        images = process_uploaded_file(uploaded_file)
        
        if images:
            # Show first page/image preview
            st.image(images[0], caption="Document Preview (First Page)", use_container_width=True)
            st.caption(f"Total pages/images processed: {len(images)}")
            
            process_btn = st.button("Extract Essays", type="primary")
            
            if process_btn:
                if not api_key:
                    st.error("Please enter your Google Gemini API Key in the sidebar.")
                else:
                    with st.spinner("Analyzing document... this may take a moment..."):
                        result = analyze_documents(api_key, images)
                        
                        if isinstance(result, dict) and "error" in result:
                            st.error(f"An error occurred: {result['error']}")
                        else:
                            st.success("Extraction Complete!")
                            
                            # Display Results
                            for idx, item in enumerate(result):
                                with st.expander(f"Essay #{idx+1}: {item.get('essay_topic', 'Untitled')}", expanded=True):
                                    col1, col2 = st.columns(2)
                                    with col1:
                                        st.markdown(f"**Author:** {item.get('author', 'Unknown')}")
                                    with col2:
                                        st.markdown(f"**Date:** {item.get('date', 'Unknown')}")
                                    
                                    st.markdown("---")
                                    st.markdown("**Content:**")
                                    st.write(item.get('content', ''))
                            
                            # Raw JSON Tab
                            with st.expander("View Raw JSON"):
                                st.json(result)

        else:
            st.warning("Could not process the file. If it's a PDF, ensure 'poppler' is installed on the server.")

if __name__ == "__main__":
    main()
