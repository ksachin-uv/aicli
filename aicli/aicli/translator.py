import anthropic

TRANSLATE_SYSTEM = (
    "You are a shell command translator for Ubuntu Linux. "
    "Given a natural language description, respond with ONLY the exact shell command. "
    "No explanation, no markdown, no code blocks. Just the raw command."
)

EXPLAIN_SYSTEM = (
    "You are a shell command explainer. Given a shell command, "
    "provide a brief one-line explanation of what it does. "
    "Be concise — one sentence max."
)


def translate(query: str, api_key: str, model: str) -> str:
    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model=model,
        max_tokens=256,
        system=TRANSLATE_SYSTEM,
        messages=[{"role": "user", "content": query}],
    )
    return response.content[0].text.strip()


def explain(command: str, api_key: str, model: str) -> str:
    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model=model,
        max_tokens=256,
        system=EXPLAIN_SYSTEM,
        messages=[{"role": "user", "content": command}],
    )
    return response.content[0].text.strip()
