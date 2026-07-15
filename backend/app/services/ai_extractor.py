import json

from app.services.groq_service import ask_groq


def extract_interaction(user_input: str):
    prompt = f"""
You are an AI CRM Assistant.

Extract the following information from the user's message.

Return ONLY valid JSON.

JSON format:

{{
    "hcp_name":"",
    "interaction_type":"",
    "discussion":"",
    "sentiment":"",
    "follow_up":""
}}

User Message:

{user_input}
"""

    response = ask_groq(prompt)

    try:
        return json.loads(response)
    except Exception:
        return {
            "hcp_name": "",
            "interaction_type": "",
            "discussion": "",
            "sentiment": "",
            "follow_up": ""
        }