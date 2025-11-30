from google import generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_quiz_from_summary(summary_obj, topic: str, n_questions: int = 3):
    prompt = f"""
Using this summary:
{summary_obj}

Generate {n_questions} exam-style questions for the topic: {topic}

Return ONLY JSON list where each object has:
- question_id
- type: "short" or "mcq"
- question
- options (list of 4 options if MCQ)
- answer or answer_index
- difficulty (1–3)
"""

    response = model.generate_content(prompt)
    output = response.text.strip()
    output = output.replace("```json", "").replace("```", "")

    import json
    return json.loads(output)
