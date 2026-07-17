import os                                                                                                                                                                                       import google.generativeai as genai


genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_answer(question, context):

    prompt = f"""
    You are a helpful AI assistant.

    Context:
    {context}

    Question:
    {question}

    Answer only using the given context.
    """

    response = model.generate_content(prompt)

    return response.text