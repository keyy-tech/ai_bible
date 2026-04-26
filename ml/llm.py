from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)


def generate_explanation(question, verses):

    context = "\n".join([
        f"{v['book']} {v['chapter']}:{v['verse']} - {v['text']}"
        for v in verses
    ])

    prompt = f"""
You are a theological assistant.

Use ONLY the verses below to answer the question.

RULES:
- Do NOT add verse titles like "Verse 1"
- Do NOT invent information
- Write in clean paragraphs
- Keep tone simple and clear
- End with a short summary

QUESTION:
{question}

VERSES:
{context}

FORMAT:
1. Explanation (paragraph form)
2. Key teachings (bullet points)
3. Final summary

Now answer:
"""

    response = client.chat.completions.create(
        model="meta-llama/llama-3.1-8b-instruct",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content