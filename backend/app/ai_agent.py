import json

from groq import Groq
from app.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)

SYSTEM_PROMPT = """
You are an AI assistant for a Healthcare CRM.

Extract the following information from the user's interaction.

Rules:
1. Return ONLY valid JSON.
2. If date is not mentioned, return today's date in YYYY-MM-DD.
3. If time is not mentioned, return the current time in HH:MM:SS.
4. interaction_type MUST be exactly one of:
   - Meeting
   - Call
   - Email
5. Never leave any field empty. Use "Not Mentioned" if needed.

Return JSON in exactly this format:

{
    "hcp_name": "",
    "interaction_type": "",
    "interaction_date": "",
    "interaction_time": "",
    "discussion_notes": "",
    "outcome": "",
    "follow_up_action": ""
}
"""


def generate_summary(user_input: str):

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_input,
            },
        ],
        temperature=0,
    )

    response = completion.choices[0].message.content.strip()

    # Print the raw AI response for debugging
    print("\n========== GROQ RESPONSE ==========")
    print(response)
    print("===================================\n")

    # Remove Markdown code blocks if present
    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    # Parse JSON
    try:
        return json.loads(response)

    except json.JSONDecodeError as e:
        print("JSON Decode Error:", e)
        print("Response Received:", response)

        return {
            "hcp_name": "",
            "interaction_type": "",
            "discussion_notes": response,
            "outcome": "",
            "follow_up_action": ""
        }