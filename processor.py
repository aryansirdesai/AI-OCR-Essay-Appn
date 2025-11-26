import google.generativeai as genai
import json
import typing_extensions as typing

class Essay(typing.TypedDict):
    author: str
    essay_topic: str
    content: str
    date: str

def analyze_documents(api_key, images):
    """
    Sends images to Gemini for analysis and returns structured data.
    """
    if not api_key:
        return {"error": "API Key is missing."}
    
    if not images:
        return {"error": "No images to process."}

    try:
        genai.configure(api_key=api_key)
        
        # Use a model that supports vision, like gemini-2.0-flash
        model = genai.GenerativeModel('gemini-2.0-flash')

        prompt = """
        You are an expert AI-OCR assistant. 
        Analyze the provided document images. The document may contain one or more essays.
        Your task is to identify each distinct essay and extract the following information for each:
        - Author Name
        - Essay Topic
        - Full Content of the essay
        - Date (if available, otherwise return "Unknown")

        STRICT OUTPUT RULES:
        1. Return ONLY a valid JSON list of objects.
        2. Do NOT include markdown formatting.
        3. CRITICAL: Do NOT generate multiple consecutive newlines (\n\n). Replace all multiple newlines with a single space or a single newline.
        4. The 'content' field should be a single continuous string with minimal whitespace.
        5. If a field is missing, use "Unknown".
        """

        content = [prompt]
        content.extend(images)

        response = model.generate_content(
            content,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
                response_schema=list[Essay]
            )
        )
        
        response_text = response.text
        
        # Clean up markdown code blocks if present
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.startswith("```"):
            response_text = response_text[3:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
            
        response_text = response_text.strip()
        
        return json.loads(response_text)

    except json.JSONDecodeError as e:
        return {"error": f"Failed to parse JSON response: {e}. Raw response: {response.text}"}
    except Exception as e:
        return {"error": str(e)}