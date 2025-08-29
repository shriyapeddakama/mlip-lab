import google.generativeai as genai
from PIL import Image
import io
import os

api_key = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=api_key)


def get_llm_response(image_data: bytes) -> str:
    image = Image.open(io.BytesIO(image_data))
    image = image.convert("RGB")
    model = genai.GenerativeModel("models/gemini-2.5-pro")
    response = model.generate_content([
        "Analyze this image and provide a detailed description.",
        image
    ])
    return response.text