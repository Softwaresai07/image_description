from openai import OpenAI

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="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",
)

chat = client.chat.completions.create(
    model="deepseek/deepseek-r1:free",
    messages=[
        {
            "role":"user",
            "content": "who are you??"
        }
    ]
)

print(chat.choices[0].message.content)