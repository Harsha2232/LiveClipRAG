from dotenv import load_dotenv
import os
import google.generativeai as genai
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("models/gemini-3.5-flash")

def ask_gemini(context, question):
    prompt = f"""
Use ONLY the context below to answer.

Context:
{context}

Question:
{question}
"""

    response = model.generate_content(prompt)
    return response.textexit