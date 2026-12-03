import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant. Answer only from the provided context."
        },
        {
            "role": "user",
            "content": "Context: Returns are accepted within 14 days with a receipt.\n\nQuestion: Can I get a refund on my original credit card?"
        },
    ],
)

print(response["message"]["content"])