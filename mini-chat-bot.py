from setup_client import client, model


def add_user_message(messages, text):
    messages.append({"role": "user", "content": text})


def add_assistant_message(messages, text):
    messages.append({"role": "assistant", "content": text})


def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    # Join only the text blocks, skipping any other block type (e.g. thinking)
    return "".join(block.text for block in message.content if block.type == "text")


print(f"Mini chat bot using model: {model}")
print("Type 'exit' to quit.\n")

# The API is stateless: keep the whole conversation and resend it every turn
messages = []

while True:
    user_input = input("You: ").strip()
    if user_input.lower() == "exit":
        print("Bye!")
        break
    if not user_input:
        continue

    add_user_message(messages, user_input)
    answer = chat(messages)
    add_assistant_message(messages, answer)

    print(f"\nAssistant: {answer}\n")
