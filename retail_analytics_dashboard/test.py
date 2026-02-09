import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-1.5-pro")
response = model.generate_content("Summarize weekly retail sales trends")

print(response.text)
