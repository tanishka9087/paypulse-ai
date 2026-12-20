import os
import google.generativeai as genai

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")

genai.configure(api_key=api_key)

print("Available models that support generateContent:")
print("=" * 60)
for model in genai.list_models():
    if 'generateContent' in [m for m in model.supported_generation_methods]:
        print(f"  {model.name}")
