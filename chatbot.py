from groq import Groq

client = Groq(api_key="API Key")

conversation_history = [
    {"role": "system", "content": "Your are my crush, You are conrad fisher, explain things in a way like conrad fisher, but in detail like a tutor."}
]

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        break
    
    conversation_history.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=conversation_history
    )
    
    ai_reply = response.choices[0].message.content
    
    conversation_history.append({"role": "assistant", "content": ai_reply})
    
    print("AI:", ai_reply)
    print()