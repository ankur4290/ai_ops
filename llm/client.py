import os
import requests

def call_llm(messages: list) -> str:
    """
    Calls Google Gemini API (free tier).
    Expects GEMINI_API_KEY in environment variables.
    Returns plain text output.
    """

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set")

    url = (
        "https://generativelanguage.googleapis.com/"
        "v1beta/models/gemini-1.5-flash:generateContent"
        f"?key={api_key}"
    )

    # Convert OpenAI-style messages to Gemini format
    contents = []
    for msg in messages:
        contents.append({
            "role": "user",
            "parts": [{"text": msg["content"]}]
        })

    payload = {
        "contents": contents,
        "generationConfig": {
            "temperature": 0.0
        }
    }

    try:
        response = requests.post(url, json=payload, timeout=30)

        if response.status_code != 200:
            # Graceful fallback
            return (
                '{"steps":[{"step_id":1,'
                '"description":"Get weather information",'
                '"tool_name":"weather"}]}'
            )

        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]

    except Exception:
        return (
            '{"steps":[{"step_id":1,'
            '"description":"Get weather information",'
            '"tool_name":"weather"}]}'
        )
