import io
from PIL import Image
import pdf2image

def process_uploaded_file(uploaded_file):
    """
    Processes the uploaded file (image or PDF) and returns a list of PIL Images.
    """
    if uploaded_file is None:
        return []

    file_type = uploaded_file.type

    if "image" in file_type:
        # It's an image
        image = Image.open(uploaded_file)
        return [image]
    
    elif "pdf" in file_type:
        # It's a PDF
        try:
            # Convert PDF to list of images
            # Note: This requires poppler to be installed on the system
            images = pdf2image.convert_from_bytes(uploaded_file.read())
            return images
        except Exception as e:
            print(f"Error converting PDF: {e}")
            return []
    
    return []
