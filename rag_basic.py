from groq import Groq

client = Groq(api_key="API Key")

# Step 1: Read the document
with open("company_info.txt", "r") as file:
    document_content = file.read()

# Step 2: Ask a question
question = input("Ask something about NovaTech: ")

# Step 3: Send document + question together to the LLM
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "system", 
            "content": f"Answer questions using ONLY the following information. If the answer isn't in this information, say you don't know.\n\nInformation:\n{document_content}"
        },
        {"role": "user", "content": question}
    ]
)

print("\nAI:", response.choices[0].message.content)