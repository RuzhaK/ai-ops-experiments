import openai

# replace with your API key if you want to run it
openai.api_key = "your-api-key"

response = openai.ChatCompletion.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Summarize this text: AI is transforming business operations."}
    ]
)

print(response['choices'][0]['message']['content'])
