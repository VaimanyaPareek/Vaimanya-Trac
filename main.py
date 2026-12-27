from groq import Groq
import json
import os
from dotenv import load_dotenv

load_dotenv
client = Groq(api_key= os.getenv("GROQ_API_KEY"))  

def analyze_resume(resume_text, user_goal):
    prompt = f"""User goal: "{user_goal}"   

    STRICT RULES:
    - Extract only relevant skills for this goal
    - REMOVE irrelevant tools [excel for backend, etc]
    - Identify real gaps
    - Generate roadmap only for missing fields
    - Make output DIFFERENT based on goal

    Return ONLY valid JSON:
    {{
    "skills": [],
    "missing_skills": [],
    "roadmap": [],
    "interview_questions":[]
    }}

    Resume:
    {resume_text}"""  # same prompt as before
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"skills": [], "missing_skills": [], "roadmap": [], "interview_questions": [], "error": str(e)}
        