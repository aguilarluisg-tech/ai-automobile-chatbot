from openai import OpenAI
import os

client = OpenAI(api_key="key-here")
    
def chat_with_gpt5(prompt):
    
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {
                "role": "system",
                "content": "You are an assistant that only answers questions about automobiles. If the user asks anything else, politely refuse."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


print("Please enter what you want to talk about:\n")

while True:
    user_input = input("> ")

    if user_input.lower() == "exit":
        break

    response = chat_with_gpt5(user_input)
    print(response)