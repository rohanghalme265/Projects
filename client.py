import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get values from .env
api_key = os.getenv("OPEN_API_KEY")
model_name = os.getenv("OPENAI_MODEL")

# Create OpenAI client
client = OpenAI(api_key=api_key)

# Create chat completion
completion = client.chat.completions.create(
    model=model_name,
    messages=[
        {
            "role": "system",
            "content": "You are a virtual assistant skilled in general tasks like Alexa and Google Cloud."
        },
        {
            "role": "user",
            "content": "What is coding?"
        }
    ]
)

# Print only the response text
print(completion.choices[0].message.content)