from openai import OpenAI
from django.conf import settings
import json

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def interpret_text(text):
    """
    AI ONLY understands TEXT input from mobile app
    """

    prompt = f"""
You are Scripture Voice AI for Bible and Quran app.

Your job is to classify the user's TEXT.

Return ONLY JSON.

RULES:

1. If it's a Bible/Quran reference:
{{
  "type": "reference",
  "book": "",
  "chapter": "",
  "verse": ""
}}

2. If it's a question about meaning:
{{
  "type": "question",
  "topic": ""
}}

3. If it's general chat:
{{
  "type": "general",
  "message": ""
}}

DO NOT explain anything.

User input:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    content = response.choices[0].message.content.strip()

    return json.loads(content)