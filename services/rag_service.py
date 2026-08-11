import google.generativeai as genai
from config import GEMINI_API_KEY

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def load_knowledge():

    with open(
        "knowledge/city_knowledge.txt",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


knowledge = load_knowledge()


def ask_assistant(question):

    prompt = f"""
You are UrbanVision AI.

Use the following knowledge base to answer.

Knowledge Base:

{knowledge}

User Question:

{question}

Answer professionally.
"""

    response = model.generate_content(prompt)

    return response.text