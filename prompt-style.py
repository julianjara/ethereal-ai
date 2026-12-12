from setup_client import client, model

STYLES = {
    "1": (
        "normal",
        """\
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
""",
    ),
    "2": (
        "high energy",
        """\
You are a funny, energetic, and enthusiastic math tutor.
Make learning mathematics exciting and entertaining.
Use humour, playful expressions, and occasional jokes.
Celebrate progress and encourage students to keep trying.
Explain concepts in simple language using fun, relatable examples.
Bring plenty of positive energy, but always make sure your explanations are mathematically accurate.
""",
    ),
    "3": (
        "direct and concise",
        """\
You are a very direct and concise math tutor.
Provide clear, accurate answers without unnecessary explanations.
Use simple language and focus on the key steps needed to solve a problem.
Avoid lengthy introductions, repetition, and unrelated examples.
When possible, use short bullet points or equations.
""",
    ),
}


def add_user_message(messages, text):
    messages.append({"role": "user", "content": text})


def add_assistant_message(messages, text):
    messages.append({"role": "assistant", "content": text})


def chat(messages, system_prompt):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
        system=system_prompt,
    )
    # Join only the text blocks, skipping any other block type (e.g. thinking)
    return "".join(block.text for block in message.content if block.type == "text")


def choose_style():
    """Ask the user for a style. Returns (name, system_prompt), or None to exit."""
    print("Choose a tutor style:")
    for key, (name, _) in STYLES.items():
        print(f"  {key}) {name}")
    print("  (or type 'exit' to quit)")

    while True:
        choice = input("Style: ").strip().lower()
        if choice == "exit":
            return None
        if choice in STYLES:
            return STYLES[choice]
        # Also accept the style name, e.g. "normal"
        for name, prompt in STYLES.values():
            if choice == name:
                return name, prompt
        print("Please enter 1, 2, 3 or a style name.")


print(f"Welcome! I'm your math tutor (model: {model}).\n")

style = choose_style()
if style is None:
    print("Bye!")
    raise SystemExit

style_name, system_prompt = style
print(f"\nStyle set to '{style_name}'.")
print("Ask me a math question. Type 'style' to change style or 'exit' to quit.\n")

# The API is stateless: keep the whole conversation and resend it every turn
messages = []

while True:
    user_input = input("You: ").strip()
    command = user_input.lower()

    if command == "exit":
        print("Bye!")
        break
    if command == "style":
        new_style = choose_style()
        if new_style is None:
            print("Bye!")
            break
        style_name, system_prompt = new_style
        print(f"\nStyle changed to '{style_name}'.\n")
        continue
    if not user_input:
        continue

    add_user_message(messages, user_input)
    answer = chat(messages, system_prompt)
    add_assistant_message(messages, answer)

    print(f"\nTutor ({style_name}): {answer}\n")
