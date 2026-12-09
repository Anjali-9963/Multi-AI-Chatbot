
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
client = Groq()

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a patient Python tutor. Answer in simple language."
    }
]

print("🤖 Welcome to AI Chatbot!")
print("Type 'exit' to stop the chatbot.\n")

# Multi-turn chat loop
while True:
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "exit":
        print("Bot: Goodbye! Happy learning!")
        break

    # Add user message to history
    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        # Get response from Groq
        resp = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.7,
            top_p=0.9,
            max_tokens=200,
        )

        # Extract assistant response
        bot_reply = resp.choices[0].message.content

        print("Bot:", bot_reply)

        # Add assistant response to history
        messages.append({
            "role": "assistant",
            "content": bot_reply
        })

    except Exception as e:
        print("Error:", e)
