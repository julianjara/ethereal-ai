
from setup_client import client, model

print(f"Using model: {model}")
print("Sending request to Ollama...\n")

message = client.messages.create(
    model=model,
    max_tokens=500,
    messages=[
        {
            "role": "user",
            "content": "What is Quantum computing? answer in one sentence."
        }
    ],
)

print("Response:")

for block in message.content:
    if block.type == "text":
        print(block.text)

