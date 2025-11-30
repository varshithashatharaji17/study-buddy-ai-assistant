
from google import generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-1.5-flash")

def summarize_text(text: str, topic: str) -> dict:
    prompt = f"""
You are an expert study assistant.

Create a structured summary for the topic: {topic}

Text to summarize:
{text}

Return JSON with:
- summary: 3–5 sentences
- bullets: 5–7 important bullet points
- example_questions: list of 2 practice questions (mcq or short)
"""

    response = model.generate_content(prompt)
    output = response.text.strip()
    output = output.replace("```json", "").replace("```", "")

    import json
    return json.loads(output)
