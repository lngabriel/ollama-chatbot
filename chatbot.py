from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

conversation_history = []

while True:
    user_input = input("User: ")

    if user_input == "quit":
        break

    conversation_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="qwen2.5:3b",
        max_tokens=500,
        messages=conversation_history,
    )

    assistant_response = response.choices[0].message.content

    print(f"AI: {assistant_response}")

    conversation_history.append({"role": "assistant", "content": assistant_response})