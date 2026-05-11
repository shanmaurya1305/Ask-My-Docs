import requests
from prompts import SYSTEM_PROMPT

def generate_answer(query, context):

    prompt = f"""
{SYSTEM_PROMPT}

Context:
{context}

Question:
{query}
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()

        # DEBUG PRINT (important for now)
        print("Ollama raw response:", data)

        if "response" in data:
            return data["response"]
        else:
            return f"⚠️ Ollama error: {data}"

    except Exception as e:
        return f"❌ Request failed: {str(e)}"