
from setup_client import client, model

print(f"Using model: {model}")
print("Sending request to Ollama...\n")


def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=500,
        messages=messages,
    )
    return message.content[0].text


# Initialise conversation history
messages = []

# First request
add_user_message(
    messages,
    "What is Quantum computing? Answer in one sentence."
)

response = chat(messages)
print(f"Assistant: {response}\n")

# Store the assistant's first response
add_assistant_message(messages, response)


# Second request
add_user_message(
    messages,
    "Can you give me a practical example?"
)

response = chat(messages)
print(f"Assistant: {response}\n")

# Store the assistant's second response
add_assistant_message(messages, response)
