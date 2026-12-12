from setup_client import client, model

RUNS = 3  # how many times the same question is sent, so you can compare answers


def ask(question, temperature):
    """One independent request (no history) at the given temperature."""
    message = client.messages.create(
        model=model,
        max_tokens=300,
        messages=[{"role": "user", "content": question}],
        # SDK 2.x no longer has a `temperature` argument, so send it in the raw
        # request body. Ollama's Anthropic-compatible API reads it from there.
        extra_body={"temperature": temperature},
    )
    # Join only the text blocks, skipping any other block type (e.g. thinking)
    return "".join(block.text for block in message.content if block.type == "text")


def ask_temperature():
    """Ask for a temperature between 0.0 and 1.0. Returns None to exit."""
    while True:
        raw = input("Temperature (0.0 - 1.0, e.g. 0 or 1): ").strip().lower()
        if raw == "exit":
            return None
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a number like 0, 0.5 or 1.")
            continue
        if 0.0 <= value <= 1.0:
            return value
        print("Temperature must be between 0.0 and 1.0.")


print(f"Temperature demo (model: {model})")
print("Temperature controls how random the answers are:")
print("  0.0 -> focused and predictable, the same question gives (almost) the same answer")
print("  1.0 -> creative and varied, the same question gives different answers")
print(f"Each question is sent {RUNS} times so you can compare. Type 'exit' to quit.\n")

while True:
    question = input("Question: ").strip()
    if question.lower() == "exit":
        print("Bye!")
        break
    if not question:
        continue

    temperature = ask_temperature()
    if temperature is None:
        print("Bye!")
        break

    print(f"\nAsking {RUNS} times at temperature {temperature}...\n")
    for i in range(1, RUNS + 1):
        answer = ask(question, temperature)
        print(f"--- Answer {i} (temperature {temperature}) ---")
        print(answer.strip())
        print()
