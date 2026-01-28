import requests
import json


OPENAI_API_KEY = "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"


def ats_extractor(resume_data):
    prompt = """
    You are a resume parsing engine.

    Extract the following fields:
    - full_name
    - email
    - github
    - linkedin
    - employment_details
    - technical_skills
    - soft_skills

    Return ONLY valid JSON.
    Do NOT include explanations, markdown, comments, or extra text.
    If a field is missing, return null.
    The response MUST start with '{' and end with '}'.
    """

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "openai/chatgpt-4o-latest",
        "messages": [
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": resume_data
            }
        ],
        "temperature": 0.0,
        "max_tokens": 1500
    }

    response = requests.post(
        url=url,
        headers=headers,
        data=json.dumps(payload)
    )

    response.raise_for_status()

    result = response.json()
    return result["choices"][0]["message"]["content"]
