import requests
from config import API_KEY, MODEL, BASE_URL, TEMPERATURE


def call_llm(messages, memory_context=None, temperature=TEMPERATURE):
    """
    Sends messages to NVIDIA LLM API and returns only the assistant text.
    Optionally injects memory context.
    """

    # Inject memory if available
    if memory_context:
        messages = [
            {"role": "system", "content": "You are NOVA, a personal AI assistant with memory."},
            {"role": "system", "content": f"Relevant memory:\n{memory_context}"}
        ] + messages

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": temperature
    }

    try:
        response = requests.post(BASE_URL, headers=headers, json=payload, timeout=60)
    except requests.exceptions.RequestException as e:
        return f"Network error: {str(e)}"

    if response.status_code != 200:
        try:
            error_data = response.json()
            error_message = error_data.get("detail", response.text)
        except Exception:
            error_message = response.text
        return f"HTTP ERROR {response.status_code}: {error_message}"

    try:
        result = response.json()
        return result["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, ValueError):
        return "Unexpected response format from model."