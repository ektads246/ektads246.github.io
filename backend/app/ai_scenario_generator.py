import anthropic

INSTRUCTIONS = """You are a senior QA engineer.
Write up to 10 test scenarios for the requirement, including negative and edge cases.
Return one scenario per line, with no numbering, headings or other text."""


def generate_scenarios(requirement):
    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=INSTRUCTIONS,
        messages=[{"role": "user", "content": requirement}],
    )
    text = "".join(block.text for block in message.content if block.type == "text")
    return [line.strip() for line in text.splitlines() if line.strip()]