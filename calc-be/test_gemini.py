import google.generativeai as genai
from constants import GEMINI_API_KEY

# Configure your API key
genai.configure(api_key=GEMINI_API_KEY)

# Checking Gemini Models and listing them
# models = genai.list_models()
# for m in models:
#     print(m.name)

# Use the correct model name for your installed library version
model = genai.GenerativeModel("gemini-2.5-flash")

response = model.generate_content("Who is blackbear?")
print(response.text)
