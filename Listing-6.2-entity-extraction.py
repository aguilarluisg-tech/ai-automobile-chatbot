from openai import OpenAI
import os
import json

client = OpenAI(api_key= ("Key-here"))

text = "Elon Musk spoke at Tesla headquarters in California on Monday."

prompt = f"""
Extract the entities from the following text.
Return the result in valid JSON format only.
Use keys such as person, organization, location, date, email, and phone when applicable.

Text:
{text}
"""

response = client.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

result = response.choices[0].message.content
data = json.loads(result)

with open("listing-6.2-responses.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("Entities extracted and saved to listing-6.2-responses.json")
    